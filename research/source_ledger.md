# Source ledger

**The PQC Survival Guide** — Gerald Enrique Nelson Mc Kenzie, Tico Internet LLC, 2026 First Edition.
DOI **10.5281/zenodo.24787405**. Apache License 2.0.

Every source the book relies on, with its evidential class and the claim it supports. The classes:

| Class | Meaning |
|---|---|
| **PRIMARY** | The original peer-reviewed paper, agency report, official document or regulatory filing, read as issued |
| **SECONDARY** | A compilation, review, technical report or secondary analysis standing on top of primary sources |
| **DERIVED** | A number this book computes from primary inputs; the inputs and the computation are stated |
| **ESTIMATE** | A published figure that is itself an extrapolation |
| **VENDOR** | A company claim or commercial figure; never load-bearing without a second source |
| **UNVERIFIED** | Could not be confirmed against a primary source from the environment used for this research |

## The December 2026 trigger

| Source | Class | Supports |
|---|---|---|
| Executive Order 14412, *Securing the Nation Against Advanced Cryptographic Attacks*, 22 June 2026. Federal Register Vol. 91 No. 121, pp. 38483–38486. govinfo DCPD202600417 | PRIMARY | The definition of PQC, high impact system and PQC migration lead; the 30, 90, 180 and 270-day deadlines; the 31 December 2030 and 2031 transition dates; the 31 December 2027 NIST pilot; Sec. 5 international engagement; Sec. 6 procurement |
| ONCD, NSA and CISA, *Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities*, 2 December 2026 | PRIMARY | The assessment that recent advances do not present an immediate and widespread threat; the call for expeditious upgrade |
| NSA, *NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems*, 2 December 2026 | PRIMARY | The significant-threat characterisation; the already-collecting-encrypted-information warning; the requirement to prioritise the transition |
| Anthropic, *Joint statement on transition to post-quantum cryptography*, 2 December 2026 | PRIMARY | The eight-company statement and its signatories: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle |
| Anthropic, *Discovering cryptographic weaknesses with Claude*, 28 July 2026 | PRIMARY | The HAWK key-size doubling; the reduced-round AES attack; the 13-round LEA attack; CryptanalysisBench |
| Anthropic, *Galactic Quasi-Polynomial Quantum Algorithms for Integral and Module Lattices*, 30 November 2026, with Lean 4 formalisation in the anthropics/formal-math repository | PRIMARY | The asymptotic result on Module-LWE and its stated inapplicability at real key sizes |
| AP, CBS News, Nature (d41586-026-03913-3), Reuters, ABC News (3 December 2026) | SECONDARY | Corroboration of the sequence and the three-government divergence |
| arXiv:2612.02416, *Thermodynamic limits of a quasi-polynomial quantum algorithm for module lattices*, 1 December 2026 | PRIMARY | Independent analysis of the practical limits of the new result |

## Standards and instruments

| Source | Class | Supports |
|---|---|---|
| NIST IR 8547, *Transition to Post-Quantum Cryptography Standards*, final 27 October 2026, DOI 10.6028/NIST.IR.8547 | PRIMARY | Deprecation after 2030, disallowance after 2035; the vulnerable and post-quantum algorithm lists; HQC in standardisation |
| NSA, *CNSA 2.0 and Quantum Computing FAQ*, v2.2, October 2026 | PRIMARY | The required algorithm set and parameters; the 1 January 2027, 31 December 2030 and 31 December 2031 dates; the staged system-type dates |
| NIST FIPS 203, 204, 205 | PRIMARY | ML-KEM, ML-DSA and SLH-DSA |
| RFC 10024, August 2026 | UNVERIFIED | Hybrid post-quantum TLS 1.3 key exchange. **The RFC Editor copy was not opened in this research**; corroborated by Cloudflare, OpenSSL-derived and vendor sources. Confirm before citing as load-bearing |
| RFC 9370 | PRIMARY | Multiple key exchanges in IKEv2 |
| draft-ietf-ipsecme-ikev2-mlkem | PRIMARY | Not yet an RFC, therefore pre-RFC algorithm identifiers in current vendor implementations |
| draft-li-sidrops-pqrpki and draft-yoshikawa-sidrops-pqc-rpki | PRIMARY | The additive PQ authentication layer for RPKI and the migration analysis; both individual Internet-Drafts with no IETF standing |
| draft-ietf-uta-pqc-app | PRIMARY | Quantum-ready usage profiles for TLS and DNS; the size constraints in constrained environments |
| CISA, NSA and NIST, *Quantum-Readiness: Migration to Post-Quantum Cryptography*, 21 August 2023 | PRIMARY | The original quantum-readiness roadmap |
| NIST NCCoE, *Migration to Post-Quantum Cryptography* project and FAQ | PRIMARY | The reference approach to discovery and inventory |
| OMB, *Report on Post-Quantum Cryptography*, July 2024, required by the Quantum Computing Cybersecurity Preparedness Act, PL 117-260, 6 U.S.C. 1526 | PRIMARY | The federal migration strategy and rough funding estimates |

## Providers

| Source | Class | Supports |
|---|---|---|
| AWS post-quantum cryptography pages and the PQ Confidentiality Readiness table | PRIMARY | The service-by-service status, the Transparent and Opt-in classification, and the documented hop gaps |
| builder.aws.com harvest-now-decrypt-later piece | SECONDARY | The hop table, including the API Gateway TLS 1.2 egress |
| Microsoft techcommunity Post Quantum Crypto blog and learn.microsoft.com | PRIMARY | Schannel, CNG, SymCrypt, Key Vault, Application Gateway and Front Door status and dates |
| pqprobe.com Q2 and Q3 2026 vendor scorecards | SECONDARY | The claim-versus-deployed comparison and the appliance timelines |
| Google Cloud, *PQC in Plaintext*, 11 August 2026 | PRIMARY | The dated three-domain roadmap and the 2029 commitment |
| Google Cloud load balancing documentation | PRIMARY | Frontend-only post-quantum key exchange, and the default-on behaviour |
| Oracle, *Certificate Best Practices for 2026 and Beyond*, 18 June 2026, and the OCI KMS, OCI Vault and Key Vault product pages | PRIMARY | The PQC preparation window statement, the public versus private certificate distinction, and the multi-cloud KMIP deployment |
| Thales CipherTrust Manager v2.20 documentation, 23 November 2026 | PRIMARY | The OCI KMS external-vault integration |
| Cloudflare developer documentation and Cloudflare Radar | PRIMARY | The edge default, the origin-side readiness figures, the Logpush measurement field, the retry-latency finding, and the MTC CA |
| MITRE PQC capability development report | SECONDARY | Key establishment in general release in five of six categories; signatures in two |

## Certificates and the web PKI

| Source | Class | Supports |
|---|---|---|
| Let's Encrypt, *A Post-Quantum Future for Let's Encrypt*, 3 June 2026 | PRIMARY | The MTC path, the late 2026 staging target, the 2027 production readiness, and the PLANTS and ACME working group participation |
| Let's Encrypt blog, 5 November 2026 | PRIMARY | More than EUR 1 million from the Sovereign Tech Agency for a Merkle Tree Certificate Authority through the end of 2027 |
| postquantumfield.com, certificate authority comparison, 30 September 2026 | SECONDARY | That no CA generally issues browser-trusted post-quantum certificates as of that date; DigiCert, Keyfactor and Sectigo positions |
| DigiCert documentation | PRIMARY | ML-DSA in Private CA and Trust Lifecycle Manager; ML-DSA and SLH-DSA with HSM requirements; PQC not supported through public CAs |
| Cloudflare on the MTC CA | PRIMARY | ACME, a Boulder fork, Azul and the C2SP tlog-mirror protocol |
| arXiv:2604.24869, *Network Impact of Post-Quantum Certificate Chain Sizes on Time to First Byte* | PRIMARY | The fivefold to twentyfold handshake size increase and the discrete TTFB increases as chain sizes exceed transport-layer flight limits |
| CA/Browser Forum lifetime schedule | PRIMARY | 200 days from 15 March 2026, 100 days from 15 March 2027, 47 days from 15 March 2029 |
| Red Sift signature size analysis | SECONDARY | The size table, and the 14.5 KB initial congestion window |

## Region

| Source | Class | Supports |
|---|---|---|
| NIS Cooperation Group, *Coordinated Implementation Roadmap for the Transition to PQC*, Part 1 v1.1, 11 June 2025, hosted by ENISA | PRIMARY | The 31 December 2026, 21 December 2030 and 2035 milestones; the First Steps and Next Steps structure |
| European Commission COM(2026) 13 | PRIMARY | The proposed NIS2 amendment, Article 7(2)(k), and the first explicit PQC requirement in directive text |
| European Commission Recommendation on Post-Quantum Cryptography, April 2024 | PRIMARY | The encouragement to Member States to develop coordinated strategies |
| NCSC, *Timelines for migration to post-quantum cryptography* | PRIMARY | The three phases and the 2028, 2031 and 2035 dates |
| Canadian CFDIR Quantum-Readiness Working Group, *Framework for Estimating the Costs of Migrating to PQC*, v01, 29 June 2026 | PRIMARY | The cost-estimation framework |
| Government of Canada ITSM.40.001 | PRIMARY | The federal migration roadmap and the April 2026 departmental plan date |
| ACSC Information Security Manual, September 2026 | PRIMARY | Australian PQC transition requirements |
| Singapore CSA Quantum-Safe Migration Handbook v1 and Quantum Readiness Index v1.0, 16 July 2026 | PRIMARY | The Critical Information Infrastructure milestones |
| UAE Cyber Security Council and ATRC, 11 May 2026 | PRIMARY | The national post-quantum transition programme, QuantumGate discovery tooling and TII national libraries |
| SITG-Consulting, *Africa's Post-Quantum Readiness 2026*, on Zenodo | SECONDARY | The 54-state assessment and the 46 of 54 finding |
| CCAPAC Annual Report 2026, *Quantum Readiness in Asia* | SECONDARY | Readiness across Australia, China, India, Japan, Singapore and South Korea |
| quantumgateway.foundation PQC efforts map, updated November 2026 | SECONDARY | The cross-jurisdiction comparison, including the S$400 million Singapore commitment |
| Cipherstance regional regulation comparison | SECONDARY | The PCI DSS requirement references and the DORA references |

## Market and industry

| Source | Class | Supports |
|---|---|---|
| Entrust and Ponemon Institute, *2026 Global State of Post-Quantum and Cryptographic Security Trends*, 27 January 2026, 4,149 respondents | PRIMARY | 38% preparing, down from 41%; 43% with full visibility; 41% naming visibility as their greatest concern |
| Keyfactor research | SECONDARY | 62% not knowing their key and certificate count, up from 53% in 2021; three certificate-caused outages per 24 months |
| DigiCert and Ponemon financial services study, January 2025 | SECONDARY | 51% of financial institutions without visibility |
| Elisity vendor taxonomy, 1 November 2026 | SECONDARY | The seven-category structure used throughout this repository |
| MarketsandMarkets PQC market report, October 2026 | VENDOR | Market size and the leading-vendor list |
| PQC migration services market report, 27 October 2026 | VENDOR | The services market sizing and scope |
| pqprobe.com scorecards, Q2 and Q3 2026 | SECONDARY | The measured deployment counts |

## Claims that must carry a qualifier

| Claim | Required qualifier |
|---|---|
| The web is 70% post-quantum | Of browser-generated traffic reaching Cloudflare. Not of origins, not of authentication |
| Handshake latency is up 4% | Chrome's own measurement on its deployment; not a general figure |
| The market is worth USD 858.7 million | Analyst forecast of the migration services segment; not authoritative, and not the same market as the USD 0.60 billion figure |
| Post-quantum certificates are available | Private PKI only. No CA generally issues browser-trusted post-quantum certificates as of 30 September 2026 |
| The disclosures pose a significant threat | The NSA's characterisation. The ONCD, NSA and CISA joint statement the same day says no immediate and widespread threat, and the NCSC says no practical threat |
| The 830 m2 radiator area per kg | Per kilogram of helium-3 per lunar month, from the 1988 NASA workshop volume |
