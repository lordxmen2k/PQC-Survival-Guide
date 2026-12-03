# The PQC Survival Guide — Research Base and Book Blueprint

**Working research for a provider-specific, region-aware enterprise migration handbook.**
Prepared 3 December 2026. Every factual claim below carries a source and a date. Where the public record is silent, this document says so rather than filling the gap. Nothing here is inferred where a source could have been opened.

---

## 1. What changed, and why this book exists now

### 1.1 The sequence, in order

**30 November 2026 — Anthropic releases four theoretical papers on lattice cryptography.** Found by an unreleased internal Claude model and formalised with Lean 4 proofs in Anthropic's public formal-math repository (commit 44431b0, "Add lattices: four papers and their Lean formalization"). The main paper is *Galactic Quasi-Polynomial Quantum Algorithms for Integral and Module Lattices* (283 pages; alphaXiv id 2611.quantum-algorithms-module-lattices).

The result: quasi-polynomial-time quantum algorithms for several lattice problems, including **search Module-LWE with short secret and error** — the problem family underneath **ML-KEM (FIPS 203)** and **ML-DSA (FIPS 204)**. The qualifier, in Anthropic's own summary: the method works "only for very large key sizes (much larger than are used in reality)"; for real-world key sizes it remains "dramatically slower than the methods that already exist." Anthropic tested whether it could be extended into a practical threat and concluded it could not. Their conclusion is the useful part: "These results do, however, lower our long-term confidence in structured lattices... we see the results as a limited signal that weaknesses in structured lattices could be found in the future. Notably, though, the other three papers we're releasing today raise our overall confidence in unstructured lattices."

Sources: anthropic.com/news; the anthropics/formal-math repository; AP (apnews.com/article/88c9148acb39fb23fc344f0f53cd1596); CBS News (30 November 2026); Nature (d41586-026-03913-3, "Anthropic releases quantum code-breaking algorithm — but the Internet is safe for now"); Tenable's FAQ on the lattice papers; and the independent analysis arXiv:2612.02416, "Thermodynamic limits of a quasi-polynomial quantum algorithm for module lattices" (1 December 2026). Quantum Brief notes the work is a preprint, not peer-reviewed, and is not on arXiv as of their scan.

**2 December 2026 — ONCD, NSA and CISA issue a joint statement**, *Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities* (cisa.gov; also whitehouse.gov/briefings-statements/2026/12/). Released by the Office of the National Cyber Director, the NSA and CISA. The framing: "Recent advancements in Super Intelligence (SI) are ushering in the most significant and rapid technological transformation since the Industrial Revolution." Frontier models "have demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics." The assessment: "Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use. Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography." It calls on industry and government to "work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities."

**2 December 2026 — The NSA issues a second, sharper statement the same day**: *NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems*. It advises National Security Systems owners, operators and vendors to "immediately accelerate" the transition: "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information... Adversaries are already collecting encrypted information to decrypt once the capabilities become available." Organisations "must prioritize" the transition "before outdated systems can be exploited."

**2 December 2026 — Eight companies issue a joint statement**, published by Anthropic. The signatories are **Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle**. Full text: "We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet." Some versions of the statement listed SpaceX; Elon Musk said on X he had been busy and "missed the request to include SpaceX."

**Three government positions in one week, and they do not agree.** This is the most useful single fact an enterprise can be told about the risk.

| Government | Date | Position |
|---|---|---|
| NSA | 2 Dec 2026 | Disclosures pose a **significant threat**; accelerate **immediately** |
| ONCD + NSA + CISA (joint statement) | 2 Dec 2026 | Current assessment: **do not present an immediate and widespread threat** |
| UK NCSC | 3 Dec 2026 | Anthropic's AI research **poses no practical threat**; urges 2031 upgrades |

> **Note — read this table before you read anything else in the book.** Three governments published three different public positions on the same subject inside forty-eight hours. If your organisation is about to ask whether this is an emergency, the answer that survives all three statements is the one in section 10.3: the migration takes years, and the deadlines are published. Everything else in this book is an implementation detail underneath that.**

Reuters could not reconcile the two NSA statements: both referred to "recent discoveries that impact the security of some cryptographic systems currently in use," but neither identified the systems, named who made the discoveries, nor explained the impact. Cloudflare CEO Matthew Prince on X: "Do not ignore this. Do not underestimate it... it's urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards." Asked what was vulnerable, he said to assume "anything that uses RSA or Elliptic Curve cryptography." Reuters also reported crypto prices fell on the news.

### 1.2 The three consequences the book must be built around

**First, the deadline is a data-lifetime deadline.** The binding constraint is Mosca's inequality: if **x + y > z**, where x is the years the data must stay secret, y is the years migration takes, and z is the years until a capable quantum computer exists, there is a problem. z is unknown and disputed. x is knowable — it is a property of your data, and for a bank it is often ten to thirty years on regulatory grounds. y is the variable the enterprise controls. This is why "quick" is the correct instinct and why the December 2026 disclosure is an *accelerant* rather than the cause.

**Second, the two threats are different and need different answers.** A Shor-capable quantum computer breaks RSA and ECC outright — a *replacement* problem. AI-assisted cryptanalysis found *weaknesses* — a *tuning* problem. An enterprise that treats the second as the first will over-buy and under-sequence.

**Third, the near-term work is not cryptography.** It is inventory, agility and sequencing. Which is what every authority now says, including the ones disagreeing about severity.

### 1.3 The July precedent that made this possible

On **28 July 2026** Anthropic published *Discovering cryptographic weaknesses with Claude*, using **Claude Mythos Preview**. Two results: an **improved key recovery attack on HAWK**, a post-quantum digital signature scheme, by finding a previously unexploited nontrivial automorphism in the lattice HAWK uses. The consequence: **HAWK keys must double in size** to retain the same security level. Anthropic states the result "is specific to HAWK and does not impact other NIST post-quantum signature candidates or lattice-based cryptography in general." Second result: an **improved attack on reduced-round AES** (6 and 7 rounds). Also reported: a practical attack recovering a **13-round LEA key in under 2^30 chosen plaintexts, running in under an hour on a modern desktop**. Anthropic partnered with **ETH Zurich, Tel Aviv University and TU Berlin** to build **CryptanalysisBench**, a benchmark for evaluating LLM cryptanalytic capability.

This is the operational precedent: an AI model found a real, specific, actionable weakness in a *production post-quantum* signature scheme, and the response was a key-size increase for one algorithm while the rest of the industry was told to check itself.

---

## 2. Standards, dates and instruments

### 2.1 NIST IR 8547 — the global reference point

**NIST IR 8547, *Transition to Post-Quantum Cryptography Standards*, final, published 27 October 2026** (NIST Editorial Review Board approval 2026-10-21). DOI 10.6028/NIST.IR.8547. The November 2024 initial public draft was withdrawn the same day.

- Quantum-vulnerable public-key algorithms are **deprecated after 2030 and disallowed after 2035**. Vulnerable: RSA, (EC) Diffie-Hellman, MQV, ECDSA, EdDSA. Post-quantum: ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS. The 112-bit security threshold applies.
- NIST's stated goal: "mitigating as much of the quantum risk as is feasible by 2035."
- **HQC selected for standardization in 2025; the draft is underway** — the backup KEM.
- NIST's own framing of symmetric crypto: the symmetric standards are "significantly less vulnerable to known quantum attacks." AES-256 and SHA-384/512 need no replacement; only hash-length review where collision resistance matters.
- NIST's own PQC project slides note that opinions on Q-day vary and "the answer is unclear," citing the Mosca and Piani Quantum Threat Timeline Report (2024), and that cyber systems will need to migrate before a capable quantum computer exists.

### 2.2 CNSA 2.0 — the US national-security instrument

**NSA *Commercial National Security Algorithm Suite 2.0 and Quantum Computing Frequently Asked Questions*, Version 2.2, October 2026.**

| Algorithm | Function | Standard | Required parameter |
|---|---|---|---|
| AES | Symmetric block cipher | FIPS 197 | 256-bit, all classification levels |
| ML-KEM | Key establishment | FIPS 203 | **ML-KEM-1024**, all classification levels |
| ML-DSA | Digital signature, including firmware and software signing | FIPS 204 | **ML-DSA-87**, all classification levels |
| LMS / XMSS | Stateful hash-based signature for firmware and software | SP 800-208 | as required |
| SHA | Hashing | FIPS 180-4 | SHA-384 or SHA-512 |

Timelines: **1 January 2027** — CNSA 2.0 required in all new acquisitions for NSS. **31 December 2030** — equipment and services that cannot support CNSA 2.0 phased out unless an exception is granted. **31 December 2031** — CNSA 2.0 mandated for use, per CNSSP 15. Staged by system type: software and firmware signing and traditional networking gear go exclusively CNSA 2.0 by 2030; web, cloud and operating systems by 2033; full transition complete by 2035.

The **2 December 2026 NSA advisory adds practical steps but no new dates and no new algorithms.** That is worth stating plainly, because it means the advisory's force is moral and procurement-directed, not a new schedule.

### 2.3 Executive Order 14412 — the most useful government document for an enterprise

**Executive Order 14412, *Securing the Nation Against Advanced Cryptographic Attacks*, signed 22 June 2026.** Federal Register Vol. 91, No. 121, 25 June 2026, pp. 38483–38486. Companion order EO 14413, *Ushering in the Next Frontier of Quantum Innovation*.

> **Note — the definition that decides whether this order touches you is high impact system, and it is narrower than it looks.** It means a system where confidentiality, integrity or availability carries a FIPS 199 impact value of high. It is a specific, testable threshold, not a mood. An enterprise can determine this afternoon, in an afternoon of work, whether it is in scope: list the systems, look up the impact ratings, count the ones marked high. Most enterprises have never done that lookup. It is the cheapest first week of work in the whole programme.**

This order names the *machinery* of a migration programme, which is why it should anchor the governance chapter.

**Sec. 2 — definitions.** "Post-quantum cryptography" means algorithms "designed to be resistant to attack by both a quantum computer and a classical computer" — note the *both*. **High impact system** means an information system where at least one security objective (confidentiality, integrity or availability) carries a **FIPS 199 potential impact value of "high"**. **High value asset** follows OMB M-19-03. **PQC migration lead** is the agency employee reporting to the CIO, responsible for agency-wide cryptographic inventory management, a prioritised migration plan and cross-agency coordination. **Key establishment** takes its meaning from FIPS 203.

**Sec. 3 — coordination.** The OMB Director and National Cyber Director lead strategic coordination and oversight. Commerce through NIST, in consultation with NSA and DHS through CISA, shall provide agencies "on an ongoing basis with comprehensive technical guidance on PQC implementation, including best practices in implementation and risk management strategies."

**Sec. 4 — acceleration.** Within **30 days** each agency head identifies its PQC migration lead and gives the name and contact details to OMB and the National Cyber Director. Within **90 days** the OMB Director issues guidance requiring each agency to: (1) review its inventory of HVAs and high impact systems, excluding NSS; (2) transition all HVAs and high impact systems to use PQC for **key establishment by 31 December 2030**; (3) transition all HVAs and high impact systems to use PQC for **digital signatures by 31 December 2031**; (4) develop and submit a plan. Within **180 days** Commerce through NIST must initiate a **pilot project for PQC migration** on an appropriate subset of NIST's own systems, **completed no later than 31 December 2027**.

**Sec. 5 — leading.** Sector Risk Management Agencies (per NSM-22 of 30 April 2024) must work with CISA to assist critical infrastructure owners and operators in developing their migration plans. **State**, working with NIST, DHS, War and DNI, must "identify and engage foreign governments and industry groups in key countries to encourage their transition to PQC algorithms standardized by NIST" — the international hook. NSA must report to the President every 180 days and annually thereafter. Within **270 days** DHS through CISA, with NIST, must **release public guidance describing the agencies' considered view as to the minimum elements for a cryptographic bill of materials**, enabling automated assessment of cryptographic assets in hardware and software.

**Sec. 6 — procurement.** OMB, War, NASA and GSA must coordinate cost-saving opportunities: migration of cloud-based technologies, **shared procurement of PQC tools**, joint training programmes, and centralised technical support. Within 180 days Commerce through NIST must revise Cryptographic Module Validation Program processes so PQC algorithms can be validated.

**Two dates to diarise from this order:** the NIST PQC migration pilot completes **31 December 2027**; and CISA's public CBOM minimum-elements guidance lands around **19 March 2027** (270 days after 22 June 2026). The second is a hard date for anyone building a CBOM tool — the specification will exist, and the book should say so before the market does.

### 2.4 The protocol layer

- **RFC 10024 (August 2026)** standardises hybrid post-quantum TLS 1.3 key exchange. X25519MLKEM768 is the deployed group; SecP256r1MLKEM768, SecP384r1MLKEM1024 and X448MLKEM1024 also exist. Corroborated by Cloudflare, OpenSSL-derived and multiple vendor sources; the RFC Editor copy was not opened directly in this research, so the RFC number should be confirmed against the RFC itself before the manuscript cites it as load-bearing.
- **RFC 9370** — multiple key exchanges in IKEv2 (IPsec). The companion algorithm-specific draft **draft-ietf-ipsecme-ikev2-mlkem has not yet been published as an RFC**, so current vendor IPsec implementations use **pre-RFC algorithm identifiers**. This is a genuine interoperability hazard and belongs in the book.
- **OpenSSH 10.0** (October 2024) shipped sntrup761x25519-sha512 for hybrid SSH key exchange; modern SSH stacks also support ML-KEM and NTRU Prime hybrids.
- **RPKI and BGP** — the PQ authentication layer is still at Internet-Draft stage. *pqRPKI* (draft-li-sidrops-pqrpki, July 2026) proposes an **additive** PQ authentication layer so every object need not be re-signed. *draft-yoshikawa-sidrops-pqc-rpki* (revised 2 November 2026) reports experiments with PQ signature algorithms and analyses RPKI migration approaches. Both are individual Internet-Drafts with no IETF standing. Routing is the longest-lead protocol in the book.
- **DNS** — the IETF's draft-ietf-uta-pqc-app, *Post-Quantum Cryptography Recommendations for TLS-based Applications*, gives best practice for "quantum ready usage profiles" in TLS and DNS, and is the right citation for resolver-side posture and DNSSEC.
- **PQ certificates in X.509 have no native hybrid-signature support.** This is the structural problem the whole web-PKI story turns on, and it is why Merkle Tree Certificates exist (section 5).

### 2.5 The instruments an enterprise actually has to reconcile

CNSA 2.0 is a US national-security procurement instrument. NIST IR 8547 is federal technical guidance. EO 14412 is an executive order binding federal agencies and reaching contractors. NIS2 amendment is a proposed directive. The EU Roadmap is guidance, not law. PCI DSS is contractual. NCSC timelines are indicative, not binding. Conflating them is the most common error in practitioner writing, and the book should give each one a status column.

---

## 3. The three-layer model: systems, application, network

The framing "systems, application and network pipeline" is the right spine because migration difficulty is **not uniform across layers**, and the vendor map only makes sense once the layer is named. Every provider in section 4 touches all three layers, with wildly different depth.

| Layer | What lives here | PQ state, December 2026 | Hardest part |
|---|---|---|---|
| **Network and edge** | TLS terminators, VPNs, IPsec, load balancers, CDNs, WAFs, firewalls | **Largely done** where you buy a managed edge; **stalled** where you run the appliance | Appliance firmware cadence; pre-RFC IKEv2 identifiers |
| **Systems and platform** | Kubernetes control plane, service mesh, CI/CD, image signing, KMS and HSM, databases | **Mixed** — control planes often already hybrid; meshes and signing usually not | Orchestrators with embedded crypto assumptions; certificate issuance pipelines |
| **Application and code** | Your libraries, hand-rolled crypto, JWTs, signing, bulk data encryption, proprietary protocols | **Largely untouched** | Hardcoded algorithm identifiers; long-lived data; no agility |

Two findings from the research that make this model concrete rather than rhetorical:

1. **The network layer is nearly solved at the managed edge and unsolved in the appliance.** Cloudflare, AWS CloudFront, Google GFE, Azure Front Door and Akamai all negotiate X25519MLKEM768 at the edge today. Fortinet, Palo Alto, Check Point and Cisco all shipped production PQC across 2025 and 2026. But the origin behind the edge typically does not.
2. **The application layer is where a century of accumulated assumptions live**, and it is the layer no vendor can fix for you. That is why the scenario ladder earns its keep.

---

## 4. Provider architectures: the hop-by-hop truth

### 4.1 Amazon Web Services

**Foundations.** AWS-LC is the open-source library at the base — the first with **FIPS 140-3-validated ML-KEM support**. AWS's own framing: "We are delivering ML-KEM for PQ confidentiality and ML-DSA for digital signatures."

| Service | PQ support | Since | Default or opt-in |
|---|---|---|---|
| AWS KMS | Hybrid ML-KEM TLS (ECDH + ML-KEM) on non-FIPS API endpoints | Apr 2025 | Transparent; **the client SDK must also support it** |
| AWS Certificate Manager | Same | Apr 2025 | Transparent; customers update clients |
| AWS Secrets Manager | Same | Apr 2025 | Transparent |
| AWS Payment Cryptography | Same | — | GA |
| Amazon CloudFront | Hybrid ML-KEM, viewer side | Sep 2025 | **On by default across existing security policies, no configuration** |
| Application Load Balancer | PQ TLS listener policies | Nov 2025 | **Opt-in** |
| Network Load Balancer | PQ TLS listener policies | Nov 2025 | **Opt-in** |
| Amazon S3 (regional, S3 Tables, Express One Zone, S3 Vectors, PrivateLink) | Hybrid ML-KEM | Nov 2026 | If the client offers it |
| Amazon IAM | Hybrid ML-KEM | — | — |
| AWS KMS | ML-DSA signing keys | Jun 2025 | GA |
| AWS Private CA | ML-DSA roots and issuance | Nov 2025 | GA |
| AWS CloudHSM | ML-DSA operations | — | **Preview** |
| Secrets Manager Agent (Workload Credentials Provider) 2.0.0+, Lambda Extension v19+, CSI Driver 2.0.0+ | Hybrid ML-KEM from the client side | Apr 2026 | Yes |

**Step-by-step, AWS:**

1. Enable CloudFront PQ — nothing to do, it is on by default across all existing security policies.
2. Apply a PQ TLS policy to every ALB and NLB listener — this is opt-in and must be applied to new and existing resources. ELB, Transfer Family and API Gateway are customer-configurable, so "customers are responsible for applying PQ-confidential policies."
3. Decide the client side. KMS, ACM and Secrets Manager are transparent on the server side, but **your SDK and your client must also offer the hybrid group**, or you get a classical handshake.
4. Upgrade the client-side workloads: Secrets Manager Agent 2.0.0+, Lambda Extension v19+, CSI Driver 2.0.0+.
5. Turn on S3, IAM and Payment Cryptography hybrid key exchange.
6. Move to ML-DSA signatures: KMS first (GA since June 2025), then Private CA roots and issuance (GA since November 2025). CloudHSM ML-DSA is still Preview, so do not build on it.
7. **Measure it.** CloudTrail records the negotiated key exchange in tlsDetails.keyExchange.

**The hop table — this is the money slide:**

| Hop | PQ status |
|---|---|
| Client to CloudFront | Supported (TLS 1.3 only) |
| CloudFront to origin | **No ML-KEM listed** |
| Client to ALB or NLB | Supported with a PQ policy |
| ALB to target | Uses the PQ policy when the listener has one |
| Client to API Gateway | REST APIs only, with a PQ policy |
| API Gateway to backend | **Egress is TLS 1.2 only, so no PQ key exchange** |

> **Note — read this table as a sequence, not a list.** Every row is a separate connection with a separate configuration. Turning on PQ at the CloudFront row protects the first hop and does nothing for the second. The row that says egress is TLS 1.2 only will surprise people, because the client believes its traffic is protected by the hybrid group it negotiated with the edge. It was not.**



AWS's own PQ Confidentiality Readiness page classifies each service as **Transparent** or **Opt-in**. That classification is the template the book should apply to every provider in section 4 — it is the format an enterprise actually needs for a risk register.

### 4.2 Microsoft and Azure

**Foundations.** **SymCrypt** is the platform layer: ML-KEM-512/768/1024 (FIPS 203) GA; ML-DSA-44/65/87 (FIPS 204) GA; XMSS (SP 800-208) GA. ML-DSA support was added to SymCrypt in May 2025.

**Timeline — the most aggressive of any vendor:**

- **Nov 2025** — ML-KEM and ML-DSA GA in the Windows cryptography APIs (**CNG** and SymCrypt) on Windows 11 24H2/25H2 and Windows Server 2025, and in **.NET 10**.
- **May 2026** (KB5087539) — **AD CS on Windows Server 2025 gains support for issuing ML-DSA certificates.** This is the enterprise CA story: the Windows PKI can issue PQ certificates.
- **30 June 2026** — Microsoft **accelerated its Quantum Safe Program timeline from 2033 to 2029**.
- **July 2026** (KB5089573 for Windows 11 24H2/25H2; KB5099536 for Windows Server 2025) — **hybrid post-quantum key exchange in the Windows TLS stack (Schannel) goes GA**. Critically, the three hybrid key exchange groups **ship disabled by default** and must be enabled via Group Policy, MDM, or the TLS PowerShell cmdlets.

| Service | Status | Caveat |
|---|---|---|
| ASP.NET and Kestrel | Hybrid TLS 1.3 GA on Windows Server 2025 | — |
| .NET 10 HttpClient | Supports hybrid on WS2025, or Linux with SymCrypt-OpenSSL 1.9.0 or later | — |
| Azure Application Gateway | X25519MLKEM768 since 2025 | TlsPolicy-PQC-Preview |
| Azure Front Door | Hybrid TLS 1.3, documented Nov 2026 | Global edge: TLS termination, WAF, DSA, acceleration |
| Azure Key Vault | PQC rolling out through 2026–2027 via SymCrypt | **ML-KEM and ML-DSA key types only in some tier and region combinations**; **Managed HSM does not natively support PQC key types — PQC operations require external HSMs via the BYOK path**; AES-KW PQ-resistant key wrapping in Public Preview for Premium |
| Azure SQL and SQL Server | **No PQC at the endpoint.** SymCrypt has PQC; Schannel does not | — |

**Step-by-step, Microsoft:**

1. Enable the Schannel hybrid groups on every Windows Server and Windows 11 estate — and remember they are **off by default**. Use Group Policy or MDM, or the TLS PowerShell cmdlets.
2. Upgrade to Windows Server 2025 or Windows 11 24H2/25H2 and .NET 10, because Kestrel and HttpClient hybrid support depends on them.
3. Apply TlsPolicy-PQC-Preview on Application Gateway; configure hybrid TLS on Front Door.
4. Plan the Key Vault tier and region: ML-KEM and ML-DSA key types are not available everywhere, and Managed HSM cannot do PQC natively — **the BYOK path to an external HSM is the only route for managed-HSM estates**.
5. Issue ML-DSA certificates from AD CS (KB5087539 on Windows Server 2025).
6. Note that Azure SQL endpoints are still classical; anything terminating inside Azure SQL needs a gateway or an application-layer fix.

**Front Door versus Application Gateway matters for the bank scenario.** Front Door is the global edge — CDN, global load balancing, TLS termination, acceleration, WAF. Application Gateway is regional, balancing across VMs, containers and other resources within a single scale unit. A regulated multi-region bank has both, configured independently, and the book must show both.

### 4.3 Google Cloud

**The only major provider with a published, dated, domain-structured roadmap.** First announced 25 March 2026; the dated roadmap published 11 August 2026.

**Full readiness by 2029**, with work continuing into the 2030s to track CNSA 2.0 and NIST IR 8547.

| Domain | Target | Status |
|---|---|---|
| 1. Confidentiality and store-now-decrypt-later protection | **end of 2027** | ALTS (Google's internal application-layer transport) completed 2025; API endpoints and load balancers completed 2026 |
| 2. Integrity and non-repudiation — signatures, certificates, identity | **end of 2028** | CA transition to ML-DSA (SLH-DSA where meaningful); private CA PQC support 2027; Cloud IAM 2028; broad product certificate rollout 2027 |
| 3. Cryptographic foundations — key management, hardware, agility | **end of 2028** | — |

**Service detail:**

- **Cloud KMS is GA for ML-KEM, ML-DSA and SLH-DSA.** Google Cloud KMS documents ML-KEM-768 directly — the only one of the three majors documented to expose a KEM operation natively in its managed KMS.
- google.com and *.googleapis.com implement NIST-standardised ML-KEM in hybrid mode.
- **Application and proxy load balancers support X25519MLKEM768 for TLS 1.3** — opt-in, enabled only when an SSL policy sets it explicitly, with a documented three-stage rollout: disabled by default now, then enabled, then default.
- **Post-quantum key exchange is enabled by default for client-to-load-balancer (frontend) connections, and is supported only for frontend TLS.** Backend traffic is classical. This is stated in Google's own load balancing documentation.
- **Google Front End (GFE)** terminates incoming HTTP(S), TCP and TLS, applies DDoS countermeasures and routes to Cloud services. GFE is the outermost hop and is not customer-configurable.
- Google depends on **Merkle Tree Certificates** for its CA transition and contributes to the IETF standardisation.

**Step-by-step, Google Cloud:**

1. Nothing at the API endpoint — already hybrid.
2. Set the SSL policy on every application and proxy load balancer to enable X25519MLKEM768; work through the three-stage rollout so you validate before defaulting.
3. Use Cloud KMS for ML-KEM-768, ML-DSA and SLH-DSA key material — all GA.
4. Plan the certificate work against the 2027 private-CA and 2028 IAM dates, and track the ML-DSA migration of Google's internal and external CAs.
5. For anything talking to the backend, you are on your own — Google will not do it for you.

### 4.4 Oracle Cloud Infrastructure

- **OCI Key Management Service** provides customer-managed encryption. **OCI Vault** is Oracle's dedicated vault service, with keys stored in a **FIPS 140-2 Level 3-certified HSM**.
- **Oracle Key Vault** stores encryption keys, secrets, SSH key pairs and digital certificates in a scalable cluster speaking **OASIS KMIP**, and **deploys into OCI, Microsoft Azure, Amazon AWS, Google Cloud, or on-premises** on dedicated hardware or virtual machines. This is the one enterprise key-management product in the survey with genuine multi-cloud placement — directly relevant to a bank running a hybrid estate.
- **External-vault capability:** OCI KMS with external vault lets a third-party on-premises key manager (Thales CipherTrust Manager) perform cryptographic operations while the enterprise retains control; CipherTrust Manager exposes a network endpoint that OCI KMS forwards to. Documented in Thales CipherTrust Manager v2.20, last updated 23 November 2026.
- Oracle's certification guidance, *Certificate Best Practices for 2026 and Beyond* (18 June 2026): **"Post-quantum cryptography (PQC) preparation window is now."** It distinguishes **public certificates** (external trust, CA/Browser Forum constraints, chain-length limits) from **private certificates** (own PKI governance, custom EKUs, own validity periods and CA hierarchy; used for client authentication, device identity, service mesh and VPN — but the organisation must stand the hierarchy up itself). That distinction is the correct frame for a bank's internal PKI.
- Oracle Database@Azure and Autonomous Container Database support **cross-tenancy OCI Vault and Master Encryption Key**; Autonomous Database on Exadata added customer-managed SSL certificate rotation with buffer time in the 15 September 2026 release notes.

**Step-by-step, Oracle:**

1. Decide the key topology: OCI KMS for cloud-native keys; OCI Vault where you need HSM-backed custody; Oracle Key Vault where the key estate spans OCI, Azure, AWS, GCP and on-premises over KMIP.
2. Where custody must stay on-premises, use the external-vault (CipherTrust Manager) integration rather than moving keys into OCI.
3. Split the certificate programme in two: public certificates for edge and partner trust; private certificates for internal identity, service mesh and VPN, on your own hierarchy.
4. Plan the certificate rotation cadence — Oracle added rotation with buffer time for customer-managed database certificates in September 2026, and the shortened CA/Browser lifetimes make rotation the control point.

### 4.5 Cloudflare

**Cloudflare is the closest thing to a natural experiment in this migration, and its numbers are the best evidence in the public record.**

- **Cloudflare enables hybrid post-quantum key agreement on all domains served through its network**, including the one you are reading this on.
- **Targets 2029 to be fully post-quantum secure across its entire product suite.** Conflict to flag: an earlier Cloudflare post, *Project Quantum Leap*, announced full post-quantum status **in 2027**. The two commitments are not reconciled in the public record, and the Quantum Leap post predates the December 2026 events.
- **Measured, from Cloudflare Radar:**
  - About **70% of browser-generated traffic** reaching Cloudflare's network is protected with hybrid ML-KEM (FIPS 203). Cloudflare's own posts cite 73% of human connections.
  - **Only about 12.8% to 15% of origins support post-quantum key exchange.** Cloudflare tracks origin-server PQ readiness by daily scanning: the share of origins supporting PQ key exchange grew from **0.5% to 12.8%**.
- **The gap is the finding.** The edge is done; the origin is not. This is the single most important number in the subject, and the difference between "we enabled PQ on our website" and "our data is protected".
- **Measurement is available to every customer.** Per-zone PQ key-agreement adoption is measurable using the **ClientTLSKeyExchangeGroup** field in the http_requests Logpush dataset, queryable in Log Explorer.
- **A latency trap worth naming:** Cloudflare has documented that defaulting PQ only via *retry* "added unnecessary latency," because modern OpenSSL, BoringSSL and rustls support X25519MLKEM768 but send the classical X25519 key share first. The order of the hybrid share matters, and a retry-based upgrade costs a round trip.
- **Cloudflare is building a post-quantum CA** issuing both conventional certificates and MTCs, using **ACME and a fork of Boulder** for validation and issuance, plus **Azul** and the **C2SP tlog-mirror protocol** for log mirroring. It combines an established root, an ACME-first approach and Merkle Tree Certificates.
- Zero Trust: over 35% of non-bot HTTPS traffic touching Cloudflare is post-quantum secure.

**Step-by-step, Cloudflare:**

1. Nothing at the edge — PQ is already on for all proxied domains.
2. **Turn on the measurement**, because here you can: Logpush the ClientTLSKeyExchangeGroup field and query it per zone. This is the only place in the industry where an enterprise can see its own PQ adoption rate per property.
3. Fix the origin. If you already have your own CA for internal names, keep it — but issue it from a CA that supports ML-DSA, or plan to, because a classical certificate on the origin means the edge-to-origin hop is classically authenticated. If you have no internal CA, use Cloudflare Origin CA, which is included with your plan and removes the public-CA wait. Either way the origin must accept hybrid key exchange: OpenSSL 3.5 or later, and the same group list check as Scenario 1. The edge cannot do this for you.
4. Expect the edge-to-origin hop to stay classical until origin stacks catch up; the 0.5% to 12.8% curve is the schedule.
5. If you terminate at Cloudflare Tunnel, PQ was added to Tunnel support several years ago and is available to all customers free.

### 4.6 The hop-by-hop pattern, generalised

The same shape appears in all five providers:

    Internet -> [CDN / WAF / edge] -> [L4-L7 load balancer] -> [ingress / mesh] -> [application] -> [data store]
       PQ by default                 PQ opt-in                mixed            classical       classical

The edge is where the cryptography is already modern. The application is where it is not. **A migration that stops at the edge has moved the risk, not removed it** — the edge protects the first hop; the origin still receives classical traffic, and the data at rest is still classical.

---

## 5. The certificate wall — the real engineering constraint

If one technical chapter must be right, it is this one. Everything else in PQC migration is either a purchasing decision or a configuration change. This is physics.

### 5.1 The numbers

| Algorithm | Public key (bytes) | Signature (bytes) |
|---|---|---|
| RSA-2048 | 272 | 256 |
| RSA-3072 | 422 | 384 |
| ECDSA P-256 | 65 | 72 |
| ECDSA P-384 | 97 | 104 |
| **ML-DSA-44** | 1,312 | 2,420 |
| **ML-DSA-65** | 1,952 | 3,309 |
| **ML-DSA-87** | 2,592 | 4,627 |

Key exchange is the smaller problem: ML-KEM-768 hybrid adds **1,184 bytes to the ClientHello** and **1,088 bytes to the ServerHello**, which DigiCert assesses as "minimal impact on handshake latency."

The signature problem is not smaller. A typical Web PKI handshake carries **five signatures and two public keys**. Replacing those with ML-DSA equivalents — Let's Encrypt's own calculation — pushes a single handshake past the limit. Post-quantum signature sizes are **up to 34 times larger than ECDSA**, and a chain of ML-DSA certificates **blows past the 14.5 KB TCP initial congestion window**.

Measured consequences: handshake sizes increase **5 to over 20 times**; arXiv:2604.24869, *Network Impact of Post-Quantum Certificate Chain Sizes on Time to First Byte*, finds **discrete increases in TTFB as certificate chain sizes exceed transport-layer data flight limits**; and Chrome saw a **4% increase in TLS handshake latency** when it deployed ML-KEM.

### 5.2 Why the chain must migrate root-first

Every certificate in the chain carries a signature, and a root's key cannot be rotated without touching everything beneath it. **PQ chains must be migrated root-first** — the opposite of normal leaf-first rotation. An enterprise that reissues leaf certificates with ML-DSA while its root remains ECDSA gets **no** PQ authentication, because the chain still terminates in a classical signature.

### 5.3 Merkle Tree Certificates, and why the web cannot simply use ML-DSA

**MTCs** change *how certificates are signed* rather than *what is inside them*. An MTC authority signs certificates **in batches, one signature per batch**; each leaf certificate is small and the batch signature is published in a Merkle tree. Because every MTC certificate must belong to a published Merkle tree to exist, **Certificate Transparency stops being bolted on afterwards and becomes part of issuance itself**.

The state of the web's PKI on PQ certificates is stark and should be stated plainly: **as of 30 September 2026, no certificate authority is generally issuing post-quantum certificates that are trusted by default in a major browser's ordinary public root programme.** Capability is split between private PKI, experiments, and announced future public issuance.

**Let's Encrypt** — which secures more than 700 million websites — has committed to MTCs. Announced **3 June 2026**. Targets: **a staging environment issuing MTCs in late 2026, production readiness in 2027.** Participating in the IETF **PLANTS** (PKI, Logs, And Tree Signatures) and **ACME** working groups. Go 1.27 adding ML-DSA to the standard library is the enabling signal. **The Sovereign Tech Agency (EU) is investing more than EUR 1 million** in a Merkle Tree Certificate Authority at Let's Encrypt through the end of 2027 (blog, 5 November 2026) — a European sovereignty play inside the web's largest CA.

### 5.4 The certificate-lifetime squeeze — a forcing function nobody planned

The CA/Browser Forum lifetime schedule means most enterprise certificates are being replaced every few months anyway:

| From | Maximum validity |
|---|---|
| now | 398 days |
| **15 March 2026** | **200 days** — reissue twice a year |
| **15 March 2027** | **100 days** — five times a year |
| **15 March 2029** | **47 days** — twelve times a year |

> **Note — this is the single most useful calendar fact in the book, and almost nobody is planning around it.** The certificate lifetime squeeze was decided years ago for reasons that have nothing to do with quantum computing. It now does the work of a migration schedule for free. An organisation that treats the March 2027 squeeze as the vehicle for PQ signatures will finish its PQ migration faster than an organisation that treats PQ as a separate programme with its own budget and its own schedule.**

This is strategically important. **You are about to reissue every certificate five times a year.** The migration is not a separate project from certificate lifecycle management — it is a natural forcing function. Organisations that treat the 2027 squeeze as the vehicle for PQ signatures will finish PQ migration faster than organisations that treat PQ as a separate programme. It also means the PQ signature-size problem is amortised across reissue cycles rather than solved once.

### 5.5 The certificate authorities and registrars, as they actually are

| Organisation | PQ certificate position, late 2026 | Evidence class |
|---|---|---|
| **Let's Encrypt** (ISRG) | MTC path committed; staging late 2026, production 2027; PLANTS and ACME working groups; EUR 1M+ Sovereign Tech funding | PRIMARY (own announcement) |
| **DigiCert** | Most advanced. **ML-DSA via Trust Lifecycle Manager; Private CA supports ML-DSA (44/65/87) and SLH-DSA with HSM requirements. PQC is explicitly NOT supported through DigiCert public CAs.** Device Trust, Software Trust (sign software and verify hashes with PQC), batch issuance | PRIMARY (docs.digicert.com) |
| **GlobalSign** | No public PQ certificates | SECONDARY |
| **Sectigo** | Certificate Manager documents ACME, SCEP and EST automation and **experimental** private PQC | SECONDARY |
| **GoDaddy** | Publishes explainer content on PQ certificates (2 September 2026) and is bound by the CA/Browser Forum lifetime schedule; **no PQ certificate product confirmed** | SECONDARY |
| **Network Solutions** | **PQ product status not confirmed — flagged unverified** | UNVERIFIED |
| **Keyfactor** | Command documents discovery and specific ML-DSA enrollment paths | SECONDARY |
| **Cloudflare** | Building an MTC CA (ACME, Boulder fork, Azul, C2SP tlog-mirror); Origin CA | PRIMARY |
| **AWS Private CA** | ML-DSA roots and issuance, GA November 2025 | PRIMARY |
| **Google CAS** | Private CA PQC support slated 2027; CAs moving to ML-DSA | PRIMARY |
| **AD CS on Windows Server 2025** | ML-DSA certificate issuance, May 2026 (KB5087539) | PRIMARY |

---

## 6. The vendor map, filed by the job the enterprise needs done

### 6.1 The taxonomy

A published seven-part taxonomy by **job done** rather than by vendor size (Elisity, 1 November 2026) is the right frame, because that is how an enterprise buys:

1. **Cryptographic discovery and inventory (CBOM)** — finds where quantum-vulnerable algorithms, keys and certificates are used, and records them as a CBOM. *Does not change any cryptography.* Stage: discover, prioritise, verify.
2. **PQC libraries, IP and HSMs** — implements ML-KEM, ML-DSA and SLH-DSA in software, silicon and key-protection hardware. *Does not find where old cryptography lives, and does not deploy itself into your applications.* Stage: migrate.
3. **PKI and certificates** — private CA, public CA, certificate lifecycle management, signature migration.
4. **Quantum-safe network and VPN** — TLS terminators, IPsec, SD-WAN, VPN concentrators, load balancers, CDNs.
5. **PQC gateways for legacy systems** — shims and proxies that insert PQ without touching the application.
6. **Compensating controls for systems that cannot migrate** — re-encryption, data-access governance, physical and procedural controls.
7. **Quantum key distribution** — the physical layer; adjacent, not a substitute for PQC.

### 6.2 The big tier

**Cloud and managed platforms.** AWS (AWS-LC, KMS, ACM, Private CA, CloudHSM, Secrets Manager, Payment Cryptography, CloudFront); Microsoft (SymCrypt, CNG, AD CS, Key Vault, Managed HSM); Google Cloud (Cloud KMS, Certificate Authority Service, Cloud Load Balancing, GFE, TPC, Confidential VMs, Istio and ASM); Oracle (OCI KMS, OCI Vault, Key Vault with KMIP); Cloudflare (edge, Tunnel, Magic WAN and Transit, Origin CA, Zero Trust); Akamai (**hybrid PQC X25519MLKEM768 GA end to end since August 2026, on by default client-to-edge and Akamai-to-Akamai**); Fastly; NetScaler; IBM; Alibaba Cloud; Tencent; Huawei.

**Certificate authorities and registrars.** Let's Encrypt, DigiCert, GlobalSign, Sectigo, GoDaddy, Network Solutions, Entrust, Certum, Buypass, Actalis, SSL.com, ZeroSSL, SwissSign, Gandi and OVHcloud (France), Infomaniak (Switzerland), dogado (Germany), SpaceTec (Germany), Namecheap.

**Hardware security and secure elements.** Thales (CipherTrust Manager, HSMs; also the vendor behind OCI's external-vault integration), Entrust nShield, IBM, SafeNet and Luna, Utimaco (Germany), Crypto4A (France and Ottawa, QxHSM), Crypto AG (Germany, now under Unisec), HSM.net, Asecur.io, Kloch, SafeLogic, SEALSQ (Switzerland and Spain — post-quantum secure microcontrollers and Root of Trust; Quantum Highway Network expansion across the US and Europe, 24 November 2026), NXP (Netherlands — EdgeLock and PQ secure elements; named with Thales as the leading pair in the PQC market), Infineon (Germany — PQ-enabled TPMs, SLE 97), STMicroelectronics (France and Italy — PQ-enabled secure elements), Renesas (Japan).

**Network and security appliances.** Fortinet (**FortiOS 7.6.1 GA**, with FortiOS 8.0 and FortiWeb 8.0.3 extending its lead); Palo Alto Networks (**PAN-OS 11.2 and 12.1 Orion GA**, August 2025, shipping all three NIST PQC standards); Check Point (**Gaia R82 GA**); Cisco (**ASA 9.19 transitional GA**; **Secure Firewall FTD 10.5 and ASA 9.25 targeted for GA in late 2026**, with ML-DSA following in 2027; 8000 Series secure routers in 2026); NetApp; Ciena; Juniper; IBM NIM; Citrix NetScaler; Zscaler; A10; Progress; Kemp; Tufin; Venafi; F5; NetBrain; Nokia; Ericsson.

### 6.3 The medium tier

**Advisory and systems integration.** Deloitte (Quantum Cyber Readiness — explicit coverage of cryptography inventory and analysis, PQC implementation and transition, and governance), Accenture, Capgemini, IBM Consulting (Quantum Safe portfolio; Explorer discovery tooling; frequently ranked the overall market leader), TCS, PwC, KPMG, EY, the Big Four more broadly, NTT DATA, Atos through Eviden (Atos sold its quantum emulation business Qaptiva to the French State with Bull Advanced Computing in March 2026; its remaining quantum exposure is PQC sold through Eviden), Thales, ST Engineering, Fujitsu, NEC, Hitachi, Toshiba, Kyndryl, Presight, Sopra Steria, Reply.

**Discovery and CBOM tooling.** IBM (Explorer), Keyfactor (Command), SandboxAQ, ISARA (Advance for inventory, monitoring and risk scoring, integrating with CMDBs, cloud key management services and databases; Radiate for quantum-safe migration), CryptoNext, AppViewX, Entrust, Elisity, Mondoo (PQC Readiness policy and PQC Asset Inventory query pack, checking TLS on host listening ports, weak versions, static RSA key exchange, ML-KEM hybrid and certificate algorithms, SSH PQ key exchange, and nginx, Apache, HAProxy and PostgreSQL TLS settings on Linux), Panaseer, SafeGuard Cyber, Q.security (AI-native cryptographic governance and remediation platform), Venafi, Cisco, Palo Alto, Netwitness, Origo, SAFELOGIC.

### 6.4 The small-but-prominent specialist tier

Each of these solved one specific hard problem, which is why each deserves a page rather than a mention:

- **PQShield** (Oxford, UK, 2018 spin-out) — PQC libraries *and* silicon; NIST-compliant implementations in software and hardware.
- **OQTAC** (Oxford Quantum Tunneling, UK) — compact PQC implementations for constrained environments.
- **CryptoNext** (France) — PQC libraries and migration tools; **among the first to offer a PQC-ready VPN**; backed by Auriga Cyber Ventures since 2022.
- **Crypto4A** (Ottawa and France) — quantum-safe HSMs (QxHSM) on a FIPS post-quantum path.
- **SafeLogic** (France and Greece) — quantum-safe silicon; its secure elements placed inside Indian payment and transit architecture in a Swiss-led deal (August 2026).
- **Cosmian** (Paris) — post-quantum and confidential-computing cryptography, including the **Covercrypt** ETSI path; data protection, not a quantum processor.
- **Quintessence Labs** (UK) — **Photonic Quantum Safe**, a network-attached cryptographic platform for data centres; the model for crypto as a service at the edge.
- **SEALSQ** (Switzerland and Spain) — post-quantum secure microcontrollers and Root of Trust; Quantum Highway Network across the US and Europe (November 2026).
- **WISeKey** (Switzerland) — quantum-safe cryptographic components and the **exKYBER** engine.
- **ISARA** (Waterloo, Canada) — ISARA Advance and ISARA Radiate.
- **Utimaco** (Germany), **Kudelski Security** (Switzerland), **Kloch** (HSM), **IDEMIA** (France), **Entro Security**.
- **Singapore**: Netrust; Aires Applied Technology (symmetric and wave encryption with PQ integrated); Arishti CyberTech (Pune — MessageMe quantum-safe messaging); Automatski (Bengaluru).
- **India**: JISA Softech, pQCee, QNu Labs, Quantum XChange, Arishti, Automatski.
- **Middle East**: **Falqon Systems** (leading a **EUR 7.5 million European QKD project**, December 2026); VentureOne (EQKD deployment with the UAE Cyber Security Council).
- **Africa**: **Cassava Technologies** (South Africa) — its subsidiary **Liquid C2** launched quantum-safe networking on 17 November 2026 and, with US-based **Graphiant**, will deploy post-quantum cryptography across African markets beginning with South African enterprises in the **first half of 2027**. **Alumo** (South Africa, HSMs). **PayAttention** (Egypt).
- **Israel**: a **state-backed consortium spanning nine companies and six universities** was stood up to build quantum-safe network technology across the full communications stack (August 2026).

### 6.5 Certificate lifecycle management compared

A 2 December 2026 review of CLM platforms compared DigiCert Trust Lifecycle Manager (furthest along on private PQ certificates), Keyfactor Command (discovery and ML-DSA enrollment paths) and Sectigo Certificate Manager (ACME, SCEP and EST automation, experimental private PQC), with the note that **experimental support is never presented as production-ready**.

---

## 7. Regional drivers — the book must be regionalised, not appended

Cryptographic policy is national. The dates, the algorithms and sometimes the suppliers differ by jurisdiction. An enterprise in Frankfurt, Toronto, Bengaluru and Singapore is following four different instruments.

### 7.1 European Union — from guidance to law

- **April 2024** — the Commission published a **Recommendation on Post-Quantum Cryptography**, encouraging Member States to develop comprehensive strategies for a coordinated, synchronised transition across public and private sectors.
- **June 2025** — the **NIS Cooperation Group** published the **Coordinated Implementation Roadmap for the Transition to PQC** (Part 1, Version 1.1, 11 June 2025), hosted by ENISA. Structure: **First Steps** required to initiate the transition, and **Next Steps** that follow. Many are explicitly **no-regret** moves that improve cybersecurity generally and support NIS2 compliance.
  - **By 31 December 2026** — PQC roadmaps defined in each Member State; planning for high- and medium-risk use cases under way.
  - **By 21 December 2030** — high-risk use cases migrated, including critical infrastructure (water, energy, health care, **finance**, transportation); and **quantum-vulnerable public-key cryptography shall not be used on its own** after 2030 for high-risk use cases.
  - **By 2035** — finish as much as feasible.
- **January 2026** — the cybersecurity simplification package **COM(2026) 13** proposes a directive **amending NIS2** with the **first explicit PQC requirement written directly into the directive text**. Article 7(2)(k) would require Member States to adopt national policies "for the transition to post-quantum cryptography, taking into account the transition timelines and relevant..." This is the moment the EU stops being guidance and becomes law.
- **DORA** and the Delegated Regulation apply to financial entities, and the Commission has issued related technical guidance.
- EU market structure: **IDEMIA** (France), **Thales** (France), **Crypto4A**, **CryptoNext**, **Cosmian**, **Atos/Eviden**, **NXP** (Netherlands), **Infineon** (Germany), **Utimaco** (Germany), **SEALSQ** and **WISeKey** (Switzerland), **Kudelski Security** (Switzerland), **Crypto AG** (Germany), **Kloch**, **Falqon Systems** (EUR 7.5M QKD project), plus the Sovereign Tech Agency's EUR 1M funding of Let's Encrypt's MTC authority — the European sovereignty thread.

### 7.2 United Kingdom

**NCSC, *Timelines for migration to post-quantum cryptography*** (published March 2025; current PDF hosted August 2026). A three-phase timeline:

- **Phase 1** — a full discovery exercise to understand your estate and identify the services dependent on cryptography that will need upgrading.
- **2028** — target date for completing an initial migration plan covering the entirety of the estate.
- **2031** — upgrade critical infrastructure and sensitive-data handlers to quantum-resistant encryption.
- **2035** — transition complete.

The NCSC's framing is the most useful of any government: "a mass technology change that will take a number of years," with organisations to "begin preparing for the transition now to allow for a smoother, more controlled migration that will reduce the risk of rushed implementations." And — critically for a survival guide — the NCSC's position that **Anthropic's AI research poses no practical threat**, which directly contradicts the NSA's "significant threat" two days earlier.

### 7.3 The rest of the world

| Region | Instrument and dates | Notes |
|---|---|---|
| **Canada** | **ITSM.40.001**, *Roadmap for PQC migration for the Government of Canada*; departmental migration plans due **April 2026** | The **CFDIR Quantum-Readiness Working Group** published ***Framework for Estimating the Costs of Migrating to PQC*, v01, 29 June 2026** — the most practically useful cost document found in this research |
| **Australia** | **ACSC published the Information Security Manual with PQC transition requirements**, September 2026; refined migration plan by end of 2026; national target **2030** | The ACSC ISM is the enforceable instrument under the national security framework. Market: **Q-CTRL** (Sydney) is the most prominent Australian specialist |
| **Singapore** | **CSA published two documents on 16 July 2026: the *Quantum-Safe Migration Handbook v1* and the *Quantum Readiness Index v1.0*** — formal migration dates for **Critical Information Infrastructure**, with three milestones | **S$400 million** committed through 2030 for quantum technology, of which **S$100 million from the Monetary Authority for the financial sector**. The most concretely funded national programme found |
| **Japan** | Advanced readiness; national cryptographic modernisation; semiconductor-led | **Fujitsu, NEC, NTT, Toshiba, AIST** are the national programme actors; Toshiba Europe named BT and Colt as UK network operators validating prototype quantum-networking subsystems under an Innovate UK contract announced 6 November 2026 |
| **South Korea** | **KISA**-led | Samsung SDS active in PQ software |
| **India** | Critical infrastructure targeted at **2029**; National Quantum Mission; C-DAC | TCS, Infosys, Wipro, Tech Mahindra; eMudhra for certificates; JISA Softech, pQCee, QNu Labs, Quantum XChange |
| **China** | National quantum mandate with a **2033** horizon; SM2/SM3/SM4 as national algorithms | Venustech, CFCA, ZTE, Ant Group, China Telecom Quantum Security Lab (SQAS) |
| **Gulf** | **UAE Cyber Security Council and ATRC** signed an agreement (11 May 2026) for a **national post-quantum security transition** — deploying EQKD with VentureOne, **QuantumGate's Crypto Discovery Tool** in "one of the world's first coordinated national post-quantum migration programmes", and **TII-developed national cryptographic libraries** | **Saudi Vision 2030** and the UAE national cloud programme are the drivers |
| **Africa** | The **SITG-Consulting *Africa's Post-Quantum Readiness 2026* assessment of 54 states found that for 46 of them (85.2%) there is no publicly verifiable PQC-specific activity above even the lowest evidence threshold.** Egypt sits at Tier 4 | **Cassava Technologies / Liquid C2 with Graphiant** from H1 2027. The practical route is hyperscaler regions: AWS Cape Town, Azure South Africa (Johannesburg), Google Cloud Johannesburg |
| **Global payments** | **PCI DSS v4.0.1, requirements 12.3.3 and 4.2.1.1 — binding (contractual)** for entities that store, process or transmit card data: cipher suite and protocol inventory, viability monitoring and a response plan reviewed **at least every 12 months**, plus a trusted key and certificate inventory. **Required since 31 March 2025** | The only binding, already-live cryptographic obligation found in this research |

---

## 8. The scenario ladder — step by step, in plain words

### 8.1 Scenario 1 — One web server (nginx on a Linux VM)

**The good news, and it is genuinely good news.** If nginx is built against **OpenSSL 3.5 or later**, X25519MLKEM768 is **already available and already first in the default group list**. There is often no work at all.

**The procedure, in plain steps:**

1. **Find out which OpenSSL you have.** Run `nginx -V 2>&1 | grep -i openssl`, then `openssl version`.
2. **If it says OpenSSL 3.0 or older, stop.** That version does not know the name X25519MLKEM768 at all. Putting it in your nginx config makes **the server refuse to start**. Putting it in an openssl.cnf Groups line is worse, because that setting is **silently ignored** — no error, and none of the groups you listed are applied. Upgrade OpenSSL first.
3. **Turn on TLS 1.3.** In your server block set `ssl_protocols TLSv1.3;`. nginx includes TLSv1.3 in its default ssl_protocols value alongside TLSv1.2.
4. **Look for a group list that switches the hybrid off.** Run `grep -rn ssl_ecdh_curve /etc/nginx/`. If you find an explicit list that omits the hybrid group, remove that line or set it to `auto`.
5. **Set it explicitly.** Set `ssl_ecdh_curve X25519MLKEM768:X25519;`. Keep X25519 second so clients that cannot do ML-KEM still connect. Leaving it on the OpenSSL default is acceptable only if the config contains no `ssl_ecdh_curve` line at all.
6. **Check it worked.** Run `openssl list -tls1_3 -tls-groups` — you should see X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 and X448MLKEM1024. Run `openssl list -kem-algorithms` for the ML-KEM parameters. From a client, `openssl s_client -groups X25519MLKEM768 -connect yourhost:443` should negotiate the hybrid group.

> **Note — before you run any of the above, read this.** Step 2 has two different failure modes and only one of them tells you something went wrong. With nginx, naming a group that your OpenSSL does not recognise makes the server refuse to start, and you will notice immediately. In an openssl.cnf file, the same mistake is silently ignored: no error, no warning, and none of the groups you listed are applied. You will believe you are protected and you will not be. This is why the version check comes first and the group list second.**

**The two traps, in plain words.** The first is the OpenSSL 3.0 refusal to start — a hard failure, at least visible. The second is **order of the key shares**: modern OpenSSL, BoringSSL and rustls support the hybrid group but send the ordinary X25519 share first, so if the server has to retry into the hybrid group the client pays an extra round trip. Cloudflare has documented exactly this cost and has changed the behaviour so the hybrid share goes first.

**What this scenario does not fix, and the book must say so plainly:** your **certificate** is still ordinary. Key exchange is now quantum-resistant; authentication is not. This is the most common misunderstanding in the field.

### 8.2 Scenario 2 — Containers, Kubernetes and the service mesh

**You may already be partly migrated without knowing it.**

| Layer | PQ status, late 2026 | What you do |
|---|---|---|
| Kubernetes control plane — API server, kubelet, controllers | **v1.33 and later negotiate X25519MLKEM768 by default** | Check your version. Nothing to configure |
| Your kubectl session | Negotiates hybrid if the API server is v1.33+ | Nothing |
| Tenant custom-domain ingress (Envoy or nginx) | KEM: yes with config on Envoy, or by OpenSSL 3.5 default on nginx. **Signatures: classical** | Move the ingress controller |
| Service mesh mTLS | **Typically not** | This is the hard part |
| Ingress controller | **ingress-nginx is retired** and best-effort maintenance has ended | **Move to Envoy Gateway** — a forced move, not a preference |
| cert-manager | ML-DSA design in progress: privateKey algorithm MLDSA, size 65 (44, 65 or 87); needs an API server built with **Go 1.27 or later**; behind the existing ExperimentalCertificateSigningRequestControllers gate | Plan the upgrade now |
| etcd, database encryption at rest, secrets at rest | Classical | The real work |

**Step by step, in plain words:**

1. **Check your Kubernetes version.** Version 1.33 or later and your control plane is already speaking hybrid post-quantum TLS. Version 1.32 or earlier and it is not.
2. **Replace ingress-nginx with Envoy Gateway.** The old controller is retired; staying is not an option you can schedule around.
3. **Set the group list in Envoy.** Envoy uses ecdh_curves. Set it to X25519MLKEM768 first, then X25519.
4. **If your ingress is nginx rather than Envoy**, apply the Scenario 1 steps: it needs OpenSSL 3.5 and ssl_ecdh_curve set correctly.
5. **Plan the certificate work, but do not rush it.** cert-manager's ML-DSA support needs Go 1.27 in your API server and is behind a feature gate. Do the mesh and the ingress first.
6. **Do the mesh last of the network work.** The control plane will be hybrid and the sidecars will not, which is confusing until you know why.
7. **Then the systems layer**, which is where the remaining classical crypto lives: etcd, database and secrets encryption at rest, and the certificates themselves.
8. **On RHEL and OpenShift, use crypto-policy.** OpenShift 4.22 ships ML-KEM (FIPS 203) by default — a capable client negotiating a 4.22 cluster gets X25519MLKEM768 automatically with no configuration. TLS 1.3 has been available across the full OpenShift control plane since 4.19. The DEFAULT crypto-policy profile on RHEL 10.2 and later enables it automatically; on RHEL 9.8 and later you set the profile explicitly. Remember that a misconfigured openssl.cnf Groups line is ignored without error, so you can be in the wrong state without any signal.

### 8.3 Scenario 3 — A regulated bank, multi-VPC, multi-cloud

**No public case study of a completed bank PQ migration was found in this research.** What follows is therefore a construction from the provider architectures and instruments above, and the manuscript must label it as such rather than present it as a documented case.

**The estate.** Multiple AWS accounts and an Azure landing zone, a Google Cloud presence, an internal PKI, a service mesh, a managed HSM estate, partner and market-facing APIs, and a large body of long-lived data — customer identity, payment records, capital and liquidity reporting, model training data — plus a regulator.

**Which rules actually bind, and in what order:**

1. **PCI DSS v4.0.1 requirements 12.3.3 and 4.2.1.1** — binding now, since 31 March 2025: cipher suite and protocol inventory, viability monitoring and a response plan reviewed at least every 12 months, and a trusted key and certificate inventory.
2. **DORA** (applicable since 5 January 2025) and the Delegated Regulation — ICT risk management and third-party risk. The EU Roadmap's high-risk use cases explicitly include **finance**, with 21 December 2030 as the date after which quantum-vulnerable public-key cryptography shall not be used on its own for high-risk use cases.
3. **The bank's own data lifetime**, which is usually the binding constraint: x of ten to thirty years for regulatory and reputational reasons. y is migration duration. x plus y greater than z is likely on any z you can defend.
4. **National supervisory expectations** wherever the bank operates — which is exactly why the book must be regionalised.

**The phases, and the reason for the order:**

- **Phase 0, weeks — find out where you are.** Cryptographic inventory. This is where the Entrust/Ponemon data becomes a board slide rather than a footnote: only **38% of organisations are preparing** for the post-quantum threat, a *decrease* from 41% the prior year; **43%** report full visibility into their cryptographic estate; **41%** cite the inability to improve visibility as their single greatest concern. The 2026 study covers 4,149 practitioners across the United States, Canada, the UK and Ireland, DACH, Indonesia and further regions.
- **Phase 1, one quarter — turn on the free wins.** Hybrid TLS at every edge you control. CloudFront, Front Door, GFE and Akamai are on by default or one policy away. ALB and NLB, Application Gateway, Google load balancers and Azure Front Door need a policy. Enable it, then **measure it** — CloudTrail's tlsDetails.keyExchange, Cloudflare's ClientTLSKeyExchangeGroup in Logpush, and equivalents elsewhere. This is where quick and painless is real, and it is genuinely valuable because it protects data in flight against harvest-now-decrypt-later for the assets you can see.
- **Phase 2, two to four quarters — the certificates.** This is where the bank gets hurt, and where the 200-day, 100-day and 47-day CA/Browser squeeze is an ally rather than an enemy. Root-first. ML-DSA private CA via AD CS (May 2026), DigiCert TLM, or AWS Private CA. Public-facing certificates wait for MTCs — but do not wait for them to do key exchange, because those two are independent problems.
- **Phase 3, four quarters onward — the application layer.** Long-lived data first, because that is where x bites. This is the phase with no vendor, and therefore the phase that needs a book.
- **Phase 4 — the gates.** PQC gateways and compensating controls for what cannot be migrated: re-encryption programmes, data-access governance, and explicit risk acceptance signed by a named owner. EO 14412's design — a named PQC migration lead reporting to the CIO, with a plan submitted to a central authority — is a template worth copying.

**What is genuinely hard here, and should be said plainly:** the internal mesh; the long-lived data; hand-rolled crypto in the payments path; third-party and market-facing integrations you do not control; and the fact that your own regulator will have a view.

### 8.4 What is common to all three rungs

The same three-phase programme works at every rung, with different tools and different durations: **inventory, then hybrid at the edge, then certificates and the application layer, then gates for what cannot move.** The difference between the nginx host and the bank is not the programme. It is the number of termination points, the number of certificates, the data lifetime, and who signs the risk acceptance.

---

## 9. Discovery: the actual bottleneck

> **Note — the cheapest useful thing an enterprise can do this quarter is find out where its cryptography is.** Everything else in this book — the providers, the protocols, the roadmaps — depends on that answer, and almost no enterprise has it. The Entrust and Ponemon numbers in this section are the reason to fund it, and the CBOM guidance due around 19 March 2027 is the reason not to wait.**

**Discovery, not algorithm selection, is the rate-limiting step.** The authoritative sequence — which CISA, NSA, NIST, the EU Roadmap, NCSC and the Canadian framework all converge on — is **discover, assess, prioritise, then migrate**.

Three distinctions that most writing gets wrong:

1. **A certificate inventory is not a cryptographic inventory.** An SBOM lists software. A CBOM lists cryptographic assets. A certificate inventory lists certificates. Most enterprises have only the third, and it is the least useful of the three here. EO 14412 Sec. 5(b)(3) will define the minimum elements for a CBOM by around **19 March 2027**; build to that shape.
2. **Network scanning is not inventory.** Scanning sees TLS certificates and network-visible signals. The cryptography that matters most lives inside application code, databases, third-party libraries, cloud configurations and OT and IoT firmware that a scanner never touches. The correct build is inside-out, from source code, databases, cloud APIs and key management systems.
3. **Crypto agility is the property; crypto inventory is the prerequisite.** Inverting these is the most common error in vendor pitches. You cannot replace cryptography you cannot find, and you cannot be agile about cryptography you have not inventoried.

**Supporting evidence.** Keyfactor's research: **62% of organisations do not know how many keys and certificates they manage, up from 53% in 2021**; and an average of **three certificate-caused outages every 24 months**, each taking roughly **2.6 hours to identify and 2.7 hours to remediate**. DigiCert and Ponemon's financial-services study (January 2025) found **51% of financial institutions** in the same position. Caveat: these figures appear in this research through secondary sources; the Entrust and Ponemon 2026 report is the primary for the 38%, 43% and 41% figures and the 4,149-respondent base, but the Keyfactor and DigiCert percentages should be re-verified against the original studies before the manuscript uses them as load-bearing numbers.

---

## 10. Governance, economics and the board brief

### 10.1 The board brief, in the right order

1. **Our risk is a confidentiality risk, not an availability one.** A future attacker breaks the key, not the service. The exposure is the data we hold today whose secrecy matters later.
2. **Our exposure is set by data lifetime, not by quantum timelines.** We do not need to forecast Q-day. We need to know how long our sensitive data must stay secret.
3. **The transition is a multi-year technology change with dated, published deadlines.** 2030 and 2035 (NIST IR 8547); 2027, 2030, 2031, 2033 and 2035 by system type (CNSA 2.0); 2026, 2030 and 2035 (EU Roadmap); 2028, 2031 and 2035 (UK); and a binding payment-card obligation that has been live since 31 March 2025.
4. **We cannot skip discovery.** We do not know our own exposure.
5. **The fast part is cheap and mostly already available.** Enabling hybrid TLS at edges you already run is configuration, not procurement.
6. **The slow part is ours.** Certificates and application code.
7. **We should ask our regulator and our largest partners what they expect**, because the mandate is coming from both.

### 10.2 Economics

Authoritative per-enterprise cost figures are **thin**, and the book must say so rather than quote a market forecast as if it were a budget line.

- The **White House OMB *Report on Post-Quantum Cryptography* (July 2024)**, required by the **Quantum Computing Cybersecurity Preparedness Act** (Public Law 117-260, 6 U.S.C. 1526), gives the strategy for federal systems and includes rough order-of-magnitude funding estimates.
- The **CFDIR Quantum-Readiness Working Group *Framework for Estimating the Costs of Migrating to PQC*, v01, 29 June 2026**, is the most practically useful document found for an enterprise building a budget, and should anchor a chapter.
- Market figures exist but are **analyst forecasts, not authoritative**. The PQC migration *services* market was reported at **USD 586.0 million in 2025 and USD 858.7 million in 2026**, projected to **USD 7.85 billion by 2036 at a 24.8% CAGR**; a separate report puts the wider PQC market at **USD 0.60 billion in 2026 rising to USD 3.80 billion in 2031 at a 44.5% CAGR**. These two measure different things — services against the whole market — and the discrepancy should be explained, not averaged.
- A **PQC migration services** market scope that matches the programme structure in this book: quantum readiness assessment and advisory, cryptographic discovery and inventory, migration planning, implementation and integration, PKI and certificate migration, testing and compliance, and managed crypto-agility services.

### 10.3 The three-government contradiction, and what to tell a risk committee

> **Note — if you are asked which of these three to believe, do not pick one.** They describe different things. The NSA is describing the long-run risk to sensitive data. The joint statement is describing present exploitability. The NCSC is describing what is known today. An organisation that cites the wrong one to its regulator or its board will find the argument collapse under a single follow-up question. Cite the deadline instead; nobody disputes the deadlines.**

This is a gift. Three governments issued materially different public positions within 48 hours. The honest framing:

- All three agree the direction is set and the transition must start now.
- They disagree on severity and timing.
- The NSA's "significant threat" and the joint statement's "not an immediate and widespread threat" are **both true of different things** — the former about the long-run risk to sensitive data, the latter about the absence of present broad exploitability.
- The only position safe to plan against is the one all three share: **the migration takes years, and the deadlines are published.**

And a practical warning for a risk committee: the NSA's own advisory says adversaries are **already collecting encrypted information** to decrypt later. That is the one sentence that justifies urgency without requiring anyone to forecast a quantum computer.

---

## 11. What is not verified, and what is missing

> **Note — this is the one place where the book must refuse to answer.** The most tempting chapter in any PQC book right now is the one that guesses what the undisclosed discoveries were. Do not write it. Three governments and eight companies have declined to say, the algorithms involved were not named, and a book that fills the gap with inference will be wrong in a way that damages the credibility of every other chapter.**

**Not publicly knowable:** the content of the undisclosed December 2026 discoveries. Neither NSA statement identifies the algorithms, the discoverers, or the impact. The book must say this plainly and must not speculate.

**Gaps in this research, to close before writing:**

1. **No authoritative per-enterprise migration cost figure.** Framework documents and market forecasts exist; a defensible cost model does not.
2. **RFC 10024 was not opened at the RFC Editor.** The number and content are corroborated by Cloudflare, OpenSSL-derived and vendor sources; confirm against the RFC itself before citing it as load-bearing.
3. **Network Solutions' PQ product status was not confirmed.** Treat as unverified, not as absent.
4. **No public case study of a completed regulated-bank PQ migration.** The Scenario 3 bank is an analytical construction and must be labelled as such.
5. **DNS, email (S/MIME and DKIM) and code-signing migration were not directly researched.** These are the long tail and need their own pass.
6. **Keyfactor and DigiCert percentages are second-hand** in this research and need verification against the original studies before they carry weight.
7. **African provider coverage beyond South Africa and Egypt is thin**, consistent with the SITG assessment that 46 of 54 states have no verifiable public activity. Absence of public evidence is not absence of capability, and the book should say that too.
8. **Cloudflare's 2027 versus 2029 target conflict is unresolved** in the public record.

---

## 12. Proposed book blueprint

**Title:** *The PQC Survival Guide: Migrating an Enterprise from Classical to Post-Quantum Cryptography*
**Shape:** a field manual. Triage order, short chapters, checklists, decision trees, per-platform configuration, per-region annexes.

**The writing rule that governs every page:** *a reader with no cryptography background must be able to follow a procedure and complete it without understanding the underlying mathematics, and a reader who does understand it must be able to find the reasoning.* In practice that means every procedure is written as numbered steps in plain words, each step states what to run and what success looks like, each procedure has one sentence explaining why it matters, and the deeper mathematics sits in a clearly marked box that the reader can skip. No step is left implicit. Where the book cannot tell the reader what to do because the record is silent, it says so instead of guessing.

**Part I — What changed**
1. The week that changed the urgency (30 November to 3 December 2026)
2. Quantum versus AI: two different problems with two different deadlines
3. The arithmetic that sets your deadline: x + y > z
4. What the authorities actually require, side by side — NIST 8547, CNSA 2.0, EO 14412, EU, UK, Canada, Australia, Singapore, India, China, Gulf, Africa, and PCI DSS — each with its status and whether it binds you

**Part II — The state of the art, platform by platform** *(the owner asked for maximal platform specificity)*
5. The standards in one page: FIPS 203, 204 and 205; RFC 10024; RFC 9370; and the drafts that are not yet RFCs
6. Amazon Web Services — the hop-by-hop map, step by step
7. Microsoft and Azure — SymCrypt, Schannel, Key Vault, AD CS, step by step
8. Google Cloud — the dated roadmap, domain by domain, step by step
9. Oracle Cloud Infrastructure — OCI Vault, Key Vault, the multi-cloud key case
10. Cloudflare — the only natural experiment we have, and the measurement it gives you
11. Akamai, Fastly, NetScaler and the managed-edge tier
12. The network-appliance tier — Fortinet, Palo Alto, Check Point, Cisco, and the IKEv2 pre-RFC problem
13. The certificate authorities and registrars — Let's Encrypt, DigiCert, Sectigo, GlobalSign, GoDaddy, Network Solutions
14. The HSM and secure-element tier, worldwide
15. The regional map — Europe, North America, Asia-Pacific, the Gulf, Africa: who supplies what, and which national policy forces what

**Part III — The scenarios**
16. Scenario 1 — one nginx server
17. Scenario 2 — containers, Kubernetes and the mesh
18. Scenario 3 — the regulated multi-VPC bank
19. The long tail — IPsec, BGP and RPKI, DNS, email, code signing, data at rest, IAM

**Part IV — The programme**
20. Discovery — what to inventory, and how
21. The CBOM — what CISA will require in March 2027
22. Sequencing — edge first, certificates second, applications third, and why
23. Crypto agility — designing it in rather than retrofitting it
24. The vendor map by the job, with an honest class per claim
25. Risk, cost and the board brief
26. What to do in the next 30, 90 and 365 days

**Appendices:** per-provider configuration sheets; the regional deadline table; a glossary of every algorithm, protocol and instrument; the source ledger; the vendor index by region; the plain-language quick-reference card.

**The one takeaway:** *The migration is a discovery problem wearing an algorithm costume — and the speed comes from sequencing the easy edge first to buy time for the origin and the application layer, not from a product.*

---

## 13. Source register

**Primary, first-party:**

- whitehouse.gov and govinfo — Executive Order 14412, *Securing the Nation Against Advanced Cryptographic Attacks*, 22 June 2026 (DCPD202600417; FR Vol. 91 No. 121, pp. 38483–38486)
- cisa.gov — *Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities*, 2 December 2026
- nsa.gov — *NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems*, 2 December 2026; and *CNSA 2.0 and Quantum Computing FAQ*, v2.2, October 2026
- anthropic.com — *Joint statement on transition to post-quantum cryptography*, 2 December 2026; *Discovering cryptographic weaknesses with Claude*, 28 July 2026
- github.com/anthropics/formal-math — four lattice papers, 30 November 2026, with Lean 4 formalisation
- nvlpubs.nist.gov — NIST IR 8547, final, 27 October 2026
- letsencrypt.org — *A Post-Quantum Future for Let's Encrypt*, 3 June 2026
- enisa.europa.eu and digital-strategy.ec.europa.eu — EU PQC Roadmap (NIS Cooperation Group, June 2025); COM(2026) 13
- ncsc.gov.uk — *Timelines for migration to post-quantum cryptography*
- aws.amazon.com/security/post-quantum-cryptography — AWS PQC pages and the PQ Confidentiality Readiness table
- cloud.google.com/blog — *PQC in Plaintext: Google's post-quantum cryptography roadmap*
- docs.cloud.google.com/load-balancing/docs/post-quantum-tls — PQ key exchange, frontend only
- docs.nginx.com — *Enable post-quantum cryptography*
- learn.microsoft.com and techcommunity.microsoft.com — Azure Front Door, Key Vault, Schannel PQ, and the Quantum Safe Program blog
- developers.cloudflare.com/ssl/post-quantum-cryptography — PQC in Cloudflare products
- radar.cloudflare.com/post-quantum — origin-server PQ readiness
- cert-manager/cert-manager — design document 20261007.mldsa-private-keys.md
- redhat.com — OpenShift ML-KEM by default
- docs.digicert.com — ML-DSA in Private CA and Trust Lifecycle Manager
- ponemonsullivanreport.com and Entrust — 2026 Global State of Post-Quantum and Cryptographic Security Trends
- nccoe.nist.gov/applied-cryptography/migration-to-pqc — Migration to PQC project and FAQ
- cisa.gov — *Quantum-Readiness: Migration to PQC*, 21 August 2023
- ised-isde.canada.ca — CFDIR QRWG *Framework for Estimating the Costs of Migrating to PQC*, v01, 29 June 2026
- bidenwhitehouse.archives.gov — OMB *Report on Post-Quantum Cryptography*, July 2024
- quantumgateway.foundation/navigator/pqc-efforts.html — global PQC efforts, updated November 2026
- oracle.com — *Certificate Best Practices for 2026 and Beyond*, 18 June 2026; OCI Vault and Key Vault product pages
- atrc.gov.ae — UAE Cyber Security Council and ATRC national PQ agreement, 11 May 2026
- sitg-consulting.com — *Africa's Post-Quantum Readiness 2026*, on Zenodo; and the Singapore Quantum-Safe Handbook review
- ccapac.asia — *Quantum Readiness in Asia*, Annual Report 2026
- mozilla.org and other TLS stacks — OpenSSH 10.0 hybrid key exchange

**Secondary, used for corroboration and for the vendor landscape:** Reuters; AP; CBS News; Nature; ABC News (3 December 2026); Breaking Defense; CNBC; SecurityWeek; Tenable; postquantum.com; postquantumfield.com; pqprobe.com; elisity.com; entangledfuture.com; quantumbrief.ca; quantumvantage.com; itweb.africa; europacircuit; arXiv:2604.24869 (PQ certificate chain TTFB); arXiv:2612.02416 (thermodynamic limits); draft-ietf-uta-pqc-app; draft-li-sidrops-pqrpki; draft-yoshikawa-sidrops-pqc-rpki; OWASP TLS Cheat Sheet; the NIST PQC project slides for MPTS 2026.

---

## 14. Terminology schedule — every complex term, in plain words

This is the working list for the glossary appendix and for first-use explanations in the text. Every term below must appear in the glossary, and every term must be explained in plain words **the first time it appears in the body**, before the formal term is used again. The definition column is the plain-language version the book should carry; the "where" column is where the term first needs explaining.

### 14.1 The cryptography

| Term | Plain-language meaning | First explained in |
|---|---|---|
| Post-quantum cryptography (PQC) | Encryption and signing that are designed to survive a future quantum computer | Ch. 1 |
| Quantum-resistant / quantum-safe | The same idea, in other words. Not a technical standard — marketing | Ch. 1 |
| Cryptographically relevant quantum computer (CRQC) | A quantum computer big enough to break today's encryption | Ch. 2 |
| Harvest now, decrypt later | Attackers steal encrypted data today and decrypt it years from now | Ch. 2 |
| Shor's algorithm | The quantum method that breaks RSA and elliptic-curve maths | Ch. 2 |
| Grover's algorithm | The quantum method that weakens symmetric search — not a practical break | Ch. 2 |
| Symmetric encryption | One shared key locks and unlocks | Ch. 2 |
| Asymmetric encryption / public-key cryptography | A public key locks, a private key unlocks | Ch. 2 |
| Key encapsulation mechanism (KEM) | The modern way two computers agree a shared secret, without exchanging a key | Ch. 5 |
| Digital signature | A mathematical proof that a message really came from a holder of a particular key | Ch. 5 |
| ML-KEM | The NIST standard for key agreement (FIPS 203), formerly called CRYSTALS-Kyber | Ch. 5 |
| ML-DSA | The NIST standard for signatures (FIPS 204), formerly called CRYSTALS-Dilithium | Ch. 5 |
| SLH-DSA | The NIST standard for signatures based on hashing (FIPS 205), formerly SPHINCS+ | Ch. 5 |
| LMS and XMSS | Older hash-based signature schemes, used for firmware because they can be fast with small keys | Ch. 5 |
| HQC | The backup key-agreement algorithm NIST is still standardising | Ch. 5 |
| Lattice | A grid of numbers; the hard maths underneath the new standards | Ch. 5 |
| Module-LWE | The specific hard problem that ML-KEM and ML-DSA are built on | Ch. 5 |
| Key establishment | Agreeing a shared secret — the handshake part of TLS | Ch. 5 |
| Hybrid cryptography | Running an old algorithm and a new one together, so the connection survives if either one does | Ch. 5 |
| Key agility | Being able to swap algorithms without rebuilding the system | Ch. 20 |
| Cryptographic inventory | A live list of every algorithm, key and certificate you use, and where it lives | Ch. 20 |
| CBOM | A Cryptographic Bill of Materials — the software-equivalent list, but for cryptography | Ch. 20 |
| SBOM | A Software Bill of Materials — the list of what software is inside a product | Ch. 20 |
| Algorithm agility | The same idea as key agility, applied to the algorithm choice | Ch. 20 |
| 112-bit security strength | The NIST yardstick for how hard a key is to break | Ch. 5 |

### 14.2 The protocols and plumbing

| Term | Plain-language meaning | First explained in |
|---|---|---|
| TLS | The protocol that secures web traffic. Version 1.3 is the current one | Ch. 2 |
| TLS handshake | The opening conversation where a browser and a server agree how to talk | Ch. 6 |
| Key exchange group / named group | The agreed set of algorithms for that opening conversation | Ch. 6 |
| X25519 | The ordinary fast curve currently used for key agreement | Ch. 6 |
| X25519MLKEM768 | The hybrid group: X25519 plus ML-KEM-768 together | Ch. 6 |
| Cipher suite | The agreed set of algorithms for encrypting the data itself | Ch. 6 |
| Certificate | A signed statement binding an identity to a public key | Ch. 13 |
| Public key infrastructure (PKI) | The whole system of authorities, certificates and revocation | Ch. 13 |
| Certificate authority (CA) | The organisation that signs certificates | Ch. 13 |
| Root certificate | The top of a certificate chain; every other certificate points up to it | Ch. 13 |
| Intermediate CA | A CA signed by a higher CA, used to issue end certificates | Ch. 13 |
| Root-first migration | Replacing the top of the chain before the leaves | Ch. 13 |
| Merkle Tree Certificate (MTC) | A new way to sign a batch of certificates once, so each one stays small | Ch. 13 |
| Certificate Transparency (CT) | The public log of issued certificates, so mis-issuance is detectable | Ch. 13 |
| ACME | The automated protocol that issues and renews certificates without human involvement | Ch. 13 |
| TLS termination | The point where a load balancer or CDN ends the encrypted connection | Ch. 6 |
| Origin server | The real web server behind a CDN or load balancer | Ch. 10 |
| Pass-through | Letting the encrypted traffic continue to the origin rather than ending it | Ch. 6 |
| IPsec / IKEv2 | The VPN standards; IKEv2 is the key-negotiation part | Ch. 19 |
| BGP | The protocol that moves routing information between internet providers | Ch. 19 |
| RPKI | The system that cryptographically proves who is allowed to announce which addresses | Ch. 19 |
| DNSSEC | Cryptographic signing of DNS records | Ch. 19 |
| S/MIME, DKIM | The two ways email proves who sent a message | Ch. 19 |
| HSM | Hardware Security Module — a tamper-resistant box that holds private keys | Ch. 14 |
| KMS | Key Management Service — a cloud service that holds keys for you | Ch. 14 |
| BYOK | Bring Your Own Key — you keep the key, the cloud uses it | Ch. 7 |
| Crypto-agile orchestration | A control plane that lets you change algorithms centrally | Ch. 23 |
| mTLS | Mutual TLS — both sides of a connection prove who they are | Ch. 17 |
| Service mesh | The layer that encrypts every service-to-service call in a cluster | Ch. 17 |
| Sidecar proxy | The small proxy next to each service that does the encrypting | Ch. 17 |
| etcd | Kubernetes' own store of cluster state and secrets | Ch. 17 |
| cert-manager | The Kubernetes tool that issues and renews certificates automatically | Ch. 17 |
| Ingress controller | The component that turns outside traffic into calls to your services | Ch. 17 |
| Envoy Gateway | The ingress controller Kubernetes projects now recommend | Ch. 17 |
| Side-loading the hybrid share | Sending the ordinary key share first, then the new one — which costs a round trip | Ch. 16 |
| Initial congestion window | How much data a connection may send before waiting for a reply | Ch. 13 |
| TCP flight limit | The size of one burst of data on the wire | Ch. 13 |

### 14.3 The government and commercial vocabulary

| Term | Plain-language meaning | First explained in |
|---|---|---|
| FIPS | The US publication series for cryptographic standards | Ch. 5 |
| NIST IR | A NIST Internal Report — guidance rather than a standard | Ch. 4 |
| CNSA 2.0 | The NSA's required algorithm set for US national security systems | Ch. 4 |
| NSS (National Security Systems) | The formally designated US systems the NSA protects | Ch. 4 |
| EO / Executive Order | A US presidential instruction binding federal agencies | Ch. 4 |
| OMB | The US Office of Management and Budget | Ch. 4 |
| ONCD | The White House Office of the National Cyber Director | Ch. 4 |
| CISA | The US Cybersecurity and Infrastructure Security Agency | Ch. 4 |
| ACSC | The Australian Cyber Security Centre | Ch. 7 |
| CSA | Singapore's Cyber Security Agency | Ch. 7 |
| KISA | Korea's Information Security Agency | Ch. 7 |
| NIST Cybersecurity Framework (CSF 2.0) | The US framework used to classify critical infrastructure impact | Ch. 4 |
| FIPS 199 | The document that assigns confidentiality, integrity and availability impact levels | Ch. 4 |
| HVA (high value asset) | A federal asset on the protected list | Ch. 4 |
| NIS2 | The EU cybersecurity directive | Ch. 7 |
| DORA | The EU regulation for financial entities' operational resilience | Ch. 7 |
| PCI DSS | The payment-card industry's security standard, enforced contractually | Ch. 7 |
| CA/Browser Forum | The body that sets web certificate rules and lifetimes | Ch. 5 |
| Cryptographic Bill of Materials minimum elements | The list CISA is due to publish of what a CBOM must contain | Ch. 21 |
| No-regret move | A step worth doing whether or not quantum arrives | Ch. 7 |
| Managed crypto-agility service | Someone else runs the agility control plane for you | Ch. 24 |
| PQ gateway | A box that adds new cryptography in front of an old system you cannot change | Ch. 24 |
| Compensating control | A different measure used when the preferred one is not possible | Ch. 24 |

### 14.4 The writing rules these imply

1. **First use explains, second use abbreviates.** A reader should never meet a term they have not been given a plain meaning for.
2. **Every command is shown in full, with what success looks like.** No "configure your load balancer appropriately." Show the field, the value, and the check.
3. **Every procedure states its blast radius** before the reader runs it: what breaks if it is wrong, and how to undo it. Two of the three scenarios in this research contain a step that can take a server down — the OpenSSL 3.0 refusal to start, and the ingress-nginx retirement — and both must be flagged before the step, not after.
4. **The glossary is an appendix and a promise.** Every term in the tables above appears in the glossary with the plain-language definition, so a reader who skips the body can still read the appendices.
5. **No step is guessed.** Where the record does not say what to do — the Network Solutions product status, the RPKI algorithm profile, the DNS and email migration paths — the book says the standard is not yet final and points at the working group, rather than inventing a procedure.
---

## 15. Editorial conventions the book must obey

### 15.1 No ambiguity, no guessing by the reader

**Every instruction in this book is determinate.** A reader who follows a procedure must arrive at a known outcome, and must never have to choose between options the book leaves open, work out a policy for themselves, or guess a value that was going to be decided somewhere else.

In practice this means:

- **One recommended path, not a menu.** Where two approaches exist, the book names the one to use, says why, and states the condition under which the other becomes correct. "Use the Origin CA unless you already run an internal CA with ML-DSA capability" is determinate; "consider your options for PKI" is not.
- **Every configuration value is given.** Not "configure your load balancer for post-quantum TLS" but the policy name, the field, the group list and the verification command.
- **Every command shows what success looks like** and what failure looks like.
- **Every step carries a blast radius** and a reversal. Two of the three scenarios in this research contain a step that can take a service down: the OpenSSL 3.0 refusal to start, and the ingress-nginx retirement. Both must be flagged before the step, not after.
- **Where the public record genuinely does not determine the answer, the book must not ask the reader to decide.** It says the standard is not yet final, names the working group that will settle it, and gives a default the reader can use in the meantime. The book never ends a procedure with "check with your vendor" or "apply your risk appetite".
- **No step depends on information the reader has not been given.** Any input a step needs — a group name, a policy identifier, a version number, a threshold — is supplied in the step or in a table the step points to.

### 15.2 Clarity notes

Where something needs to be made clearer, a note is added rather than another paragraph. Notes are set apart from the body, read as the reader's own thought, and are used for a specific purpose:

| Note type | What it does | Where it appears |
|---|---|---|
| **Orientation note** | Says why this part of the book exists and what the reader will be able to do afterwards | At the head of each part |
| **Trap note** | Warns about a step that can break something, before the step is given | Immediately before the step |
| **Measurement note** | Tells the reader how to prove the step worked | Immediately after the step |
| **Context note** | Explains why an apparently minor detail matters later | Beside the detail |
| **Scope note** | Says what this chapter deliberately does not cover, so the reader knows where the boundary is | At the end of each chapter |
| **Evidence note** | Marks a claim as vendor-reported, analyst-forecast or second-hand rather than established | Beside the claim |

Eight notes are already placed in this research base at the points where the material is densest, marked **Note —**. They are the model for the manuscript.

### 15.3 Examples and scenarios are the primary teaching instrument

**The book teaches by example first and by explanation second.** Every concept is introduced by something concrete before the general statement is made. Three registers of example are used, and each carries its own load:

1. **Worked examples** — a single artefact taken all the way through, with the bytes, the fields and the outputs shown. Section 16 sets the template.
2. **Scenario walk-throughs** — the three scenarios in section 8, each run end to end from a stated starting position to a stated ending position, including the things that go wrong.
3. **Comparative examples** — the same question asked of two or three platforms side by side, so the reader sees both what they share and where they diverge.

The comparative register matters most for the provider chapters, because the single most common request from the people doing this work is "what does this look like on my platform". A provider chapter that describes AWS without ever comparing it to Azure and Google Cloud answers half the question.

### 15.4 Reading level and vocabulary

- The prose is written so that a reader with no cryptography background can follow a procedure and complete it. Jargon is permitted in the body but is never left undefined at first use; the formal term is given in parentheses the first time, after the plain meaning.
- Sentences are short. Paragraphs rarely exceed five lines. Lists and tables carry the detail so the prose can stay clear.
- The reader is never asked to hold more than one new idea at a time. Each chapter has one subject.
- Where a term has a formal name and a plain description, both appear together, exactly once, in the same sentence.

---

## 16. Worked example — the template every chapter follows

This is a specimen of how the book should teach. It is complete enough to be usable, and it is the pattern for every technical chapter: *state the thing, show the thing, verify the thing, say what breaks it.*

### 16.1 What actually happens when hybrid post-quantum key exchange is enabled

**The plain version.** When your browser connects to your server, the two of them have to agree on a secret key before anything can be encrypted. That agreement used to be done with one mathematical trick. It is now done with two tricks at once — the old one and a new one — and the connection is only broken if an attacker breaks **both**. That is the entire idea, and it is why the change is safe to make on a live system: if the new half turns out to be flawed, the old half still holds.

**The mechanism.** In TLS 1.3, the client sends a *key share* for each group it supports. With a hybrid group enabled, the client sends two shares in one flight: the ordinary X25519 share and the ML-KEM-768 public key. The server responds with its own X25519 share and its ML-KEM ciphertext. The session key is derived from **both** secrets — the shared X25519 value and the shared ML-KEM value — so the session key is secure if either derivation survives.

**The cost.** The ML-KEM-768 public key is 1,184 bytes and the ciphertext is 1,088 bytes. The ClientHello therefore grows by about 1.2 kilobytes and the ServerHello by about 1.1 kilobytes. DigiCert's assessment is that this has "minimal impact on handshake latency" — and the measured evidence supports it: Chrome saw a **4% increase in TLS handshake latency** when it deployed ML-KEM.

**The three cost centres that are real, in order of size.**

1. **Signature size, not key exchange.** This is where the bytes actually hurt — and it is a separate problem with a separate answer. See section 5.
2. **The order of the key shares.** If the ordinary X25519 share goes first and the server has to reject it to retry in the hybrid group, the client pays an extra round trip. Cloudflare found that defaulting PQ only via retry "added unnecessary latency", because modern OpenSSL, BoringSSL and rustls support the hybrid group but send the classical share first. **Fix: configure the hybrid group first.**
3. **The first-byte penalty on slow links.** The larger handshake means more packets, which matters most on high-latency or lossy links. This is the reason the IETF's draft-ietf-uta-pqc-app gives DNS and TLS-specific guidance rather than a blanket recommendation.

**How to see it working — the verification step.**

    openssl s_client -groups X25519MLKEM768 -connect yourhost.example:443

A successful hybrid handshake shows the negotiated group in the output:

    Negotiated TLS1.3 group: X25519MLKEM768

Compare against a classical negotiation, which reports the group on its own:

    Negotiated TLS1.3 group: X25519

**How to measure it across a fleet, not one host.** Cloudflare is the only major provider that has published a per-property measurement, and the mechanism is worth copying elsewhere: the **ClientTLSKeyExchangeGroup** field in the http_requests Logpush dataset, queryable in Log Explorer. On AWS, the equivalent is the negotiated key exchange recorded in CloudTrail under tlsDetails.keyExchange. The point is not that the measurement exists in one vendor's console; it is that an enterprise needs to answer "what fraction of our traffic is actually hybrid" and the answer must be measured per property, per week, not assumed from a configuration setting.

**What this does not do.** It protects the key agreement on that one connection. It does not change the certificate, which is still signed with an ordinary algorithm, and it does not change the data at rest behind the origin. Section 5 covers the certificate, and section 9 covers the inventory that tells you which connections you actually have.

### 16.2 The template, stated explicitly

Every technical chapter in this book follows this order:

1. **What this is, in one sentence, in ordinary words.** No jargon, no acronyms.
2. **Why it matters to you**, and what happens if you ignore it.
3. **What the current state is**, with the date and the source.
4. **The steps**, numbered, in plain words, with the exact command or field, what success looks like, and what failure looks like.
5. **What this does not cover**, stated explicitly.
6. **The trap**, if there is one, placed before the step that causes it.
7. **A note**, if the reader needs one at this point.

---

## 17. Standing instructions for the manuscript

1. Research first, structure second. Do not write a chapter until its sources are in hand and its numbers are verified twice.
2. No claim without a source, and no number that has not been cross-checked against two independent sources — or, where only one exists, a note saying so.
3. Mark every vendor claim as vendor-reported. Mark every market forecast as a forecast. Mark every second-hand statistic as second-hand until it is verified against the original study.
4. Where the record is silent, say so. The book's authority comes from the line between what is known and what is guessed — and the line is in the reader's favour, not against them.
5. The title, the subtitle and the running example stay stable. The book's spine is that the resource is not scarce, it is diluted — and here the spine is that **the deadline comes from data lifetime, the edge is already done, the certificates are the wall, and the discovery is the work.**
6. Regional variants are separate files, not one book with appendices. The deadlines, the algorithms and the suppliers are jurisdiction-specific, and a Frankfurt bank and a Bengaluru bank are not running the same programme.
7. Every chapter must be readable on its own by someone with no cryptography background, and must contain at least one example and one note.
