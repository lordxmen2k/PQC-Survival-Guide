# 02 — Standards, dates and instruments

Working notes. The full argument is in `RESEARCH_BASE.md` section 2.

## NIST IR 8547 — the global reference

*Transition to Post-Quantum Cryptography Standards*, **final, published 27 October 2026**. NIST Editorial Review Board approval 2026-10-21. DOI 10.6028/NIST.IR.8547. The November 2024 initial public draft was withdrawn the same day.

- Quantum-vulnerable public-key algorithms **deprecated after 2030, disallowed after 2035**.
- Vulnerable: RSA, (EC) Diffie-Hellman, MQV, ECDSA, EdDSA. Post-quantum: ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS. 112-bit security threshold.
- NIST's goal: "mitigating as much of the quantum risk as is feasible by 2035".
- **HQC selected for standardization in 2025**, draft underway. The backup KEM.
- NIST's own framing of symmetric crypto: the symmetric standards are "significantly less vulnerable to known quantum attacks".
- NIST's PQC project slides cite the Mosca and Piani Quantum Threat Timeline Report (2024) and state that opinions on Q-day vary and "the answer is unclear", and that systems will need to migrate before a capable quantum computer exists.

Sources: nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf; csrc.nist.gov PQC project slides for MPTS 2026.

## CNSA 2.0 — the US national-security instrument

NSA *Commercial National Security Algorithm Suite 2.0 and Quantum Computing Frequently Asked Questions*, **Version 2.2, October 2026**.

| Algorithm | Function | Standard | Parameter |
|---|---|---|---|
| AES | Symmetric block cipher | FIPS 197 | 256-bit, all classification levels |
| ML-KEM | Key establishment | FIPS 203 | ML-KEM-1024, all classification levels |
| ML-DSA | Digital signature, incl. firmware and software signing | FIPS 204 | ML-DSA-87, all classification levels |
| LMS / XMSS | Stateful hash-based signature | SP 800-208 | as required |
| SHA | Hashing | FIPS 180-4 | SHA-384 or SHA-512 |

Dates:

- **1 January 2027** — CNSA 2.0 required in all new acquisitions for NSS.
- **31 December 2030** — equipment and services that cannot support CNSA 2.0 phased out unless an exception is granted.
- **31 December 2031** — CNSA 2.0 mandated for use, per CNSSP 15.
- By system type: software and firmware signing and traditional networking gear exclusively CNSA 2.0 by 2030; web, cloud and operating systems by 2033; full transition complete by 2035.
- The 2 December 2026 advisory adds practical steps but no new dates and no new algorithms.

Sources: nsa.gov CNSA 2.0 FAQ v2.2 PDF; quantumstate.news; pqchandbook.com; qdaycountdown.com.

## Executive Order 14412 — the machinery of a programme

*Securing the Nation Against Advanced Cryptographic Attacks*, signed **22 June 2026**. Federal Register Vol. 91 No. 121, 25 June 2026, pp. 38483–38486. Companion: EO 14413.

**Definitions (Sec. 2).** PQC means algorithms "designed to be resistant to attack by both a quantum computer and a classical computer". **High impact system** means an information system where at least one security objective carries a FIPS 199 potential impact value of "high". **HVA** follows OMB M-19-03. **PQC migration lead** is the employee reporting to the CIO, responsible for agency-wide cryptographic inventory management, a prioritised migration plan and cross-agency coordination. **Key establishment** takes its meaning from FIPS 203.

**Coordination (Sec. 3).** OMB Director and National Cyber Director lead strategic coordination. Commerce through NIST, consulting NSA and DHS through CISA, provides agencies ongoing technical guidance on PQC implementation, best practice and risk management.

**Acceleration (Sec. 4).**

- Within 30 days each agency head identifies its PQC migration lead and gives the name and contact details to OMB and the National Cyber Director.
- Within 90 days OMB issues guidance requiring each agency to: review its inventory of HVAs and high impact systems excluding NSS; transition all HVAs and high impact systems to PQC for **key establishment by 31 December 2030**; transition them to PQC for **digital signatures by 31 December 2031**; and develop and submit a plan.
- Within 180 days Commerce through NIST initiates a **PQC migration pilot** on a subset of NIST's own systems, **completed no later than 31 December 2027**.

**Leading (Sec. 5).**

- Sector Risk Management Agencies (per NSM-22, 30 April 2024) work with CISA to help critical infrastructure owners and operators build migration plans.
- **State**, with NIST, DHS, War and DNI, identifies and engages foreign governments and industry groups in key countries to encourage transition to NIST-standardised PQC algorithms.
- NSA reports to the President every 180 days and annually thereafter on NSS migration status.
- Within **270 days** DHS through CISA, with NIST, releases **public guidance on the minimum elements for a cryptographic bill of materials**, enabling automated assessment of cryptographic assets in hardware and software.

**Procurement (Sec. 6).** OMB, War, NASA and GSA coordinate cost-saving opportunities: migration of cloud-based technologies, **shared procurement of PQC tools**, joint training programmes, centralised technical support. Within 180 days Commerce through NIST revises CMVP processes so PQC algorithms can be validated.

**Two diarable dates:** NIST pilot completes 31 December 2027. CISA CBOM minimum-elements guidance lands around **19 March 2027** (270 days after 22 June 2026).

Sources: govinfo DCPD202600417; federalregister.gov; whitehouse.gov EO 14412; csrc.nist.gov EO 14412 topic page.

## Protocol layer

- **RFC 10024** (August 2026) — hybrid post-quantum TLS 1.3 key exchange. Groups: X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, X448MLKEM1024. Corroborated by Cloudflare, OpenSSL-derived and vendor sources. **The RFC Editor copy was not opened in this research** — confirm before citing as load-bearing.
- **RFC 9370** — multiple key exchanges in IKEv2 (IPsec). **draft-ietf-ipsecme-ikev2-mlkem has not yet been published as an RFC**, so vendor IPsec implementations use pre-RFC algorithm identifiers. Real interoperability hazard.
- **OpenSSH 10.0** (October 2024) — sntrup761x25519-sha512 hybrid SSH key exchange. Modern stacks also support ML-KEM and NTRU Prime hybrids.
- **RPKI and BGP** — still Internet-Draft. draft-li-sidrops-pqrpki (July 2026) proposes an **additive** PQ authentication layer so every object need not be re-signed. draft-yoshikawa-sidrops-pqc-rpki (revised 2 November 2026) reports experiments and analyses RPKI migration. Both have no IETF standing.
- **DNS** — draft-ietf-uta-pqc-app, *Post-Quantum Cryptography Recommendations for TLS-based Applications*, gives best practice for quantum-ready usage profiles in TLS and DNS.
- **PQ certificates in X.509 have no native hybrid-signature support.** The structural reason Merkle Tree Certificates exist.

## The status column that matters

CNSA 2.0 is a US procurement instrument. NIST IR 8547 is federal technical guidance. EO 14412 is an executive order binding federal agencies and reaching contractors. The NIS2 amendment is a proposed directive. The EU Roadmap is guidance. PCI DSS is contractual. NCSC timelines are indicative. Conflating them is the most common error in practitioner writing, and every chapter that cites an instrument must say which kind it is.
