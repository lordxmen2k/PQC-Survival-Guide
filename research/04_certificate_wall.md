# 04 — The certificate wall

Working notes. The full argument is in `RESEARCH_BASE.md` section 5.

## Why this is the hard constraint

Everything else in PQC migration is a purchasing decision or a configuration change. This is physics.

### Sizes

| Algorithm | Public key (bytes) | Signature (bytes) |
|---|---|---|
| RSA-2048 | 272 | 256 |
| RSA-3072 | 422 | 384 |
| ECDSA P-256 | 65 | 72 |
| ECDSA P-384 | 97 | 104 |
| **ML-DSA-44** | 1,312 | 2,420 |
| **ML-DSA-65** | 1,952 | 3,309 |
| **ML-DSA-87** | 2,592 | 4,627 |

Key exchange is the smaller problem. ML-KEM-768 hybrid adds **1,184 bytes to the ClientHello** and **1,088 bytes to the ServerHello** — DigiCert assesses this as "minimal impact on handshake latency".

The signature problem is not smaller. A typical Web PKI handshake carries **five signatures and two public keys**. Let's Encrypt's calculation: replacing those with ML-DSA equivalents pushes a single handshake past the limit. PQ signature sizes are **up to 34 times larger than ECDSA**, and a chain of ML-DSA certificates **blows past the 14.5 KB TCP initial congestion window**.

### Measured consequences

- Handshake sizes increase **5 to over 20 times**.
- arXiv:2604.24869, *Network Impact of Post-Quantum Certificate Chain Sizes on Time to First Byte* — **discrete increases in TTFB as certificate chain sizes exceed transport-layer data flight limits**.
- Chrome saw a **4% increase in TLS handshake latency** when it deployed ML-KEM.

### Root-first, not leaf-first

Every certificate in a chain carries a signature, and a root's key cannot be rotated without touching everything beneath it. **PQ chains must be migrated root-first** — the opposite of normal leaf-first rotation. An enterprise that reissues leaf certificates with ML-DSA while its root stays ECDSA gets **no** PQ authentication, because the chain still terminates in a classical signature.

## Merkle Tree Certificates

MTCs change **how certificates are signed**, not what is inside them. An MTC authority signs certificates **in batches, one signature per batch**; each leaf certificate is small and the batch signature is published in a Merkle tree. Because every MTC certificate must belong to a published Merkle tree to exist, **Certificate Transparency stops being bolted on afterwards and becomes part of issuance itself**.

## The state of the web PKI

**As of 30 September 2026, no certificate authority is generally issuing post-quantum certificates that are trusted by default in a major browser's ordinary public root programme.** Capability is split between private PKI, experiments, and announced future public issuance.

- **Let's Encrypt** (ISRG, more than 700 million websites) — committed to MTCs, announced **3 June 2026**. Staging environment issuing MTCs **late 2026**; production readiness **2027**. In the IETF **PLANTS** (PKI, Logs, And Tree Signatures) and **ACME** working groups. Go 1.27 adding ML-DSA to the standard library is the enabling signal. **Sovereign Tech Agency (EU) funding more than EUR 1 million** in a Merkle Tree Certificate Authority at Let's Encrypt through the end of 2027 (5 November 2026).
- **DigiCert** — the most advanced. ML-DSA via Trust Lifecycle Manager. **Private CA supports ML-DSA (44/65/87) and SLH-DSA with HSM requirements. PQC is explicitly NOT supported through DigiCert public CAs.** Device Trust, Software Trust (sign software and verify hashes with PQC), batch issuance.
- **GlobalSign** — no public PQ certificates.
- **Sectigo** — Certificate Manager documents ACME, SCEP and EST automation and **experimental** private PQC.
- **GoDaddy** — explainer content on PQ certificates (2 September 2026); bound by the CA/Browser Forum lifetime schedule; **no PQ certificate product confirmed**.
- **Network Solutions** — **PQ product status not confirmed.** Flagged unverified.
- **Keyfactor** — Command documents discovery and specific ML-DSA enrollment paths.
- **Cloudflare** — building an MTC CA (ACME, Boulder fork, Azul, C2SP tlog-mirror); Origin CA.
- **AWS Private CA** — ML-DSA roots and issuance, GA November 2025.
- **Google CAS** — private CA PQC support slated 2027; CAs moving to ML-DSA.
- **AD CS on Windows Server 2025** — ML-DSA certificate issuance, May 2026 (KB5087539).

## The certificate-lifetime squeeze

| From | Maximum validity |
|---|---|
| now | 398 days |
| **15 March 2026** | **200 days** — reissue twice a year |
| **15 March 2027** | **100 days** — five times a year |
| **15 March 2029** | **47 days** — twelve times a year |

**You are about to reissue every certificate five times a year.** The migration is not a separate project from certificate lifecycle management — it is a forcing function. Organisations that treat the 2027 squeeze as the vehicle for PQ signatures will finish PQ migration faster than organisations that treat PQ as a separate programme.

Sources: letsencrypt.org/2026/06/03/pq-certs; postquantumfield.com CA comparison; postquantumfield.com CLM comparison; docs.digicert.com; arXiv:2604.24869; redsift.com signature sizes; godaddy.com certificate validity schedule; quantumbrief.ca.
