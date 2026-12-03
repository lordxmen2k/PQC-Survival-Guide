# 03 — Provider architectures

Working notes. The full argument is in `RESEARCH_BASE.md` section 4. The full procedure sheets are in `platform/`.

## The pattern every provider shares

    Internet -> [CDN / WAF / edge] -> [L4-L7 load balancer] -> [ingress / mesh] -> [application] -> [data store]
       PQ by default                 PQ opt-in                mixed            classical       classical

The edge is done. The application is not. A migration that stops at the edge has moved the risk, not removed it.

## Amazon Web Services

**Foundation.** AWS-LC — the first open-source library with FIPS 140-3-validated ML-KEM support. AWS: "We are delivering ML-KEM for PQ confidentiality and ML-DSA for digital signatures."

| Service | Support | Since | Default or opt-in |
|---|---|---|---|
| AWS KMS | Hybrid ML-KEM TLS, non-FIPS endpoints | Apr 2025 | Transparent; client SDK must also support it |
| AWS Certificate Manager | Same | Apr 2025 | Transparent |
| AWS Secrets Manager | Same | Apr 2025 | Transparent |
| AWS Payment Cryptography | Same | — | GA |
| Amazon CloudFront | Hybrid ML-KEM, viewer side | Sep 2025 | **On by default across existing security policies** |
| Application Load Balancer | PQ TLS listener policies | Nov 2025 | **Opt-in** |
| Network Load Balancer | PQ TLS listener policies | Nov 2025 | **Opt-in** |
| Amazon S3 (regional, S3 Tables, Express One Zone, S3 Vectors, PrivateLink) | Hybrid ML-KEM | Nov 2026 | If the client offers it |
| Amazon IAM | Hybrid ML-KEM | — | — |
| AWS KMS | ML-DSA signing keys | Jun 2025 | GA |
| AWS Private CA | ML-DSA roots and issuance | Nov 2025 | GA |
| AWS CloudHSM | ML-DSA operations | — | **Preview** |
| Secrets Manager Agent 2.0.0+, Lambda Extension v19+, CSI Driver 2.0.0+ | Hybrid ML-KEM from the client side | Apr 2026 | Yes |

**Hop table.**

| Hop | PQ status |
|---|---|
| Client to CloudFront | Supported (TLS 1.3 only) |
| CloudFront to origin | **No ML-KEM listed** |
| Client to ALB or NLB | Supported with a PQ policy |
| ALB to target | Uses the PQ policy when the listener has one |
| Client to API Gateway | REST APIs only, with a PQ policy |
| API Gateway to backend | **Egress is TLS 1.2 only, so no PQ key exchange** |

**Measurement.** CloudTrail records the negotiated key exchange in `tlsDetails.keyExchange`. AWS's own readiness page classifies each service Transparent or Opt-in — the template the book applies to every provider.

Sources: aws.amazon.com/security/post-quantum-cryptography; the AWS PQ Confidentiality Readiness page; builder.aws.com harvest-now-decrypt-later piece; postquantumfield.com.

## Microsoft and Azure

**Foundation.** SymCrypt. ML-KEM-512/768/1024 (FIPS 203) GA; ML-DSA-44/65/87 (FIPS 204) GA; XMSS (SP 800-208) GA. ML-DSA added to SymCrypt May 2025.

**Timeline.**

- **Nov 2025** — ML-KEM and ML-DSA GA in Windows crypto APIs (CNG and SymCrypt) on Windows 11 24H2/25H2 and Windows Server 2025, and in .NET 10.
- **May 2026** (KB5087539) — AD CS on Windows Server 2025 gains ML-DSA certificate issuance.
- **30 June 2026** — Quantum Safe Program timeline accelerated from 2033 to **2029**.
- **July 2026** (KB5089573 Windows 11, KB5099536 Windows Server 2025) — hybrid PQ key exchange GA in Schannel. **The three hybrid groups ship disabled by default**; enable via Group Policy, MDM or the TLS PowerShell cmdlets.

| Service | Status | Caveat |
|---|---|---|
| ASP.NET and Kestrel | Hybrid TLS 1.3 GA on Windows Server 2025 | — |
| .NET 10 HttpClient | WS2025, or Linux with SymCrypt-OpenSSL 1.9.0+ | — |
| Azure Application Gateway | X25519MLKEM768 since 2025 | `TlsPolicy-PQC-Preview` |
| Azure Front Door | Hybrid TLS 1.3, documented Nov 2026 | Global edge: TLS termination, WAF, DSA |
| Azure Key Vault | PQC rolling out 2026–2027 via SymCrypt | **ML-KEM and ML-DSA key types only in some tier and region combinations**; **Managed HSM has no native PQC key types — PQC operations need external HSMs via BYOK**; AES-KW PQ-resistant key wrapping, Public Preview for Premium |
| Azure SQL and SQL Server | **No PQC at the endpoint** | SymCrypt has PQC, Schannel does not |

Front Door is the global edge; Application Gateway is regional. A multi-region bank has both, configured independently.

Sources: techcommunity.microsoft.com PQC tech blog; learn.microsoft.com Front Door FAQ; pqprobe.com Q2 2026 scorecard; shattered.io.

## Google Cloud

**The only major provider with a published, dated, domain-structured roadmap.** Announced 25 March 2026; dated roadmap published 11 August 2026. Full readiness by **2029**, continuing into the 2030s to track CNSA 2.0 and NIST IR 8547.

| Domain | Target | Status |
|---|---|---|
| 1. Confidentiality and store-now-decrypt-later | **end of 2027** | ALTS (internal application-layer transport) completed 2025; API endpoints and load balancers completed 2026 |
| 2. Integrity and non-repudiation — signatures, certificates, identity | **end of 2028** | CA transition to ML-DSA (SLH-DSA where meaningful); private CA PQC support 2027; Cloud IAM 2028; broad product certificate rollout 2027 |
| 3. Cryptographic foundations — key management, hardware, agility | **end of 2028** | — |

**Service detail.**

- **Cloud KMS GA for ML-KEM, ML-DSA and SLH-DSA.** Google Cloud KMS documents ML-KEM-768 directly — the only one of the three majors documented to expose a KEM operation natively.
- `google.com` and `*.googleapis.com` implement NIST-standardised ML-KEM in hybrid mode.
- **Application and proxy load balancers support X25519MLKEM768 for TLS 1.3**, opt-in via SSL policy, with a documented three-stage rollout: disabled by default now, then enabled, then default.
- **PQ key exchange is enabled by default for client-to-load-balancer (frontend) connections, and supported only for frontend TLS.** Backend traffic is classical. Stated in Google's own load balancing documentation.
- **Google Front End (GFE)** terminates incoming HTTP(S), TCP and TLS, applies DDoS countermeasures and routes to Cloud services. Not customer-configurable.
- Depends on **Merkle Tree Certificates** for its CA transition; contributes to the IETF standardisation.

Sources: cloud.google.com/blog/products/identity-security/pqc-in-plaintext; docs.cloud.google.com/load-balancing/docs/post-quantum-tls; docs.cloud.google.com/docs/security/encryption-in-transit; postquantum.com; evertrust.io.

## Oracle Cloud Infrastructure

- **OCI Key Management Service** — customer-managed encryption. **OCI Vault** — the dedicated vault offering, keys in a **FIPS 140-2 Level 3-certified HSM**.
- **Oracle Key Vault** — stores keys, secrets, SSH key pairs and certificates in a scalable cluster speaking **OASIS KMIP**, and **deploys into OCI, Microsoft Azure, Amazon AWS, Google Cloud, or on-premises**. The only enterprise key-management product in the survey with genuine multi-cloud placement.
- **External-vault capability** — OCI KMS can forward cryptographic operations to Thales CipherTrust Manager, which exposes a network endpoint, while the enterprise retains control. CipherTrust Manager v2.20, last updated 23 November 2026.
- Oracle's certification guidance (*Certificate Best Practices for 2026 and Beyond*, 18 June 2026): **"Post-quantum cryptography (PQC) preparation window is now."** Distinguishes **public certificates** (external trust, CA/B Forum constraints, chain-length limits) from **private certificates** (own PKI governance, custom EKUs, own validity periods and CA hierarchy; client authentication, device identity, service mesh, VPN — but the organisation stands the hierarchy up itself).
- Oracle Database@Azure and Autonomous Container Database support **cross-tenancy OCI Vault and Master Encryption Key**. Autonomous Database on Exadata added customer-managed SSL certificate rotation with buffer time, 15 September 2026.

Sources: oracle.com/security/cloud-security/key-management; oracle.com/security/database-security/key-vault; blogs.oracle.com/cloud-infrastructure certificate best practices; Thales OCI external resources documentation.

## Cloudflare

**The closest thing to a natural experiment in this migration.**

- Hybrid PQ key agreement is enabled on **all domains served through Cloudflare's network**.
- **Targets 2029** to be fully post-quantum secure across the entire product suite. **Conflict:** an earlier Cloudflare post, *Project Quantum Leap*, announced full post-quantum status **in 2027**. Unreconciled in the public record; the Quantum Leap post predates the December 2026 events.
- **Measured:** about **70% of browser-generated traffic** reaching Cloudflare is protected with hybrid ML-KEM (FIPS 203). Cloudflare's own posts cite 73% of human connections.
- **Only about 12.8% to 15% of origins support post-quantum key exchange.** Origin-server PQ readiness, tracked by daily scanning, grew from **0.5% to 12.8%**.
- **Measurement available to every customer:** per-zone PQ adoption via the `ClientTLSKeyExchangeGroup` field in the `http_requests` Logpush dataset, queryable in Log Explorer.
- **A latency trap:** defaulting PQ only via *retry* "added unnecessary latency", because modern OpenSSL, BoringSSL and rustls send the classical X25519 share first.
- **Building a post-quantum CA** issuing both conventional certificates and MTCs, using ACME and a fork of Boulder for validation and issuance, plus Azul and the C2SP `tlog-mirror` protocol for log mirroring.
- Zero Trust: over 35% of non-bot HTTPS traffic touching Cloudflare is post-quantum secure.

Sources: developers.cloudflare.com/ssl/post-quantum-cryptography; radar.cloudflare.com/post-quantum; blog.cloudflare.com project-quantum-leap, post-quantum-visibility, post-quantum-zero-trust.
