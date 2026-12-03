# Certificate authorities and registrars

## The position as of 30 September 2026

**No certificate authority is generally issuing post-quantum certificates that are trusted by default in a major browser's ordinary public root programme.** Capability is split between private PKI, experiments, and announced future public issuance.

This is the single most important fact in the certificate layer, and it means the two halves of the problem must be separated: **key agreement can be done now; signatures cannot be done for the public web until the ecosystem changes.**

## Who is where

| Organisation | Position | Class |
|---|---|---|
| **Let's Encrypt** | Committed to Merkle Tree Certificates. Announced 3 June 2026. Staging environment issuing MTCs in late 2026; production readiness 2027. In the IETF PLANTS and ACME working groups. More than EUR 1 million from the Sovereign Tech Agency for a Merkle Tree Certificate Authority through the end of 2027 | PRIMARY |
| **DigiCert** | The most advanced. ML-DSA via Trust Lifecycle Manager. Private CA supports ML-DSA (44, 65, 87) and SLH-DSA, with documented HSM requirements. **PQC is explicitly not supported through the public CAs.** Device Trust, Software Trust, batch issuance | PRIMARY |
| **Sectigo** | Certificate Manager documents ACME, SCEP and EST automation, and **experimental** private PQC | SECONDARY |
| **Keyfactor** | Command documents discovery and specific ML-DSA enrollment paths | SECONDARY |
| **GlobalSign** | No public post-quantum certificates | SECONDARY |
| **GoDaddy** | Publishes explainer content on post-quantum certificates (2 September 2026). Bound by the CA/Browser Forum lifetime schedule. **No post-quantum certificate product confirmed** | SECONDARY |
| **Network Solutions** | **Post-quantum product status not confirmed** | UNVERIFIED |
| **Cloudflare** | Building a CA issuing both conventional certificates and MTCs, using ACME, a fork of Boulder, Azul and the C2SP tlog-mirror protocol | PRIMARY |
| **AWS Private CA** | ML-DSA roots and issuance, generally available since November 2025 | PRIMARY |
| **Google CAS** | Private CA post-quantum support slated for 2027; CAs moving to ML-DSA | PRIMARY |
| **AD CS on Windows Server 2025** | ML-DSA certificate issuance, May 2026 (KB5087539) | PRIMARY |

## Merkle Tree Certificates, briefly

An MTC authority signs certificates **in batches, one signature per batch**. Each individual certificate stays small, and the batch signature is published in a Merkle tree. Because every certificate must belong to a published tree to exist, **Certificate Transparency becomes part of issuance rather than something bolted on afterwards**.

This is the mechanism that lets the public web adopt post-quantum signatures without the chain-size problem that currently stops it.

## The certificate lifetime schedule, which is also a migration schedule

| From | Maximum validity | Reissue frequency |
|---|---|---|
| now | 398 days | Once a year |
| **15 March 2026** | **200 days** | Twice a year |
| **15 March 2027** | **100 days** | Five times a year |
| **15 March 2029** | **47 days** | Twelve times a year |

Most enterprise certificate management is not built for five reissues a year. Building for it now is half the work of a post-quantum certificate programme, and it is on the critical path for both.
