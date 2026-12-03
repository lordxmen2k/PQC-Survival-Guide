# The global deadline table

Every published date, in one place. **The status column matters as much as the date.** A binding instrument and indicative guidance are not the same thing, and conflating them is the most common error in writing about this subject.

| Jurisdiction | Instrument | Status | Date | What it requires |
|---|---|---|---|---|
| United States | Executive Order 14412 | Binding on federal agencies | **30 days** from 22 June 2026 | Each agency head identifies a PQC migration lead and files the name with OMB and the National Cyber Director |
| United States | Executive Order 14412 Sec. 4 | Binding on federal agencies | **90 days** from 22 June 2026 | OMB guidance requiring review of the HVA and high impact system inventories; transition to PQC key establishment by 31 December 2030; to PQC digital signatures by 31 December 2031; and a submitted plan |
| United States | Executive Order 14412 Sec. 4 | Binding on federal agencies | **180 days**, pilot complete by **31 December 2027** | Commerce through NIST initiates a PQC migration pilot on NIST's own systems |
| United States | Executive Order 14412 Sec. 5 | Binding on federal agencies | **270 days**, so about **19 March 2027** | DHS through CISA, with NIST, publishes the minimum elements for a cryptographic bill of materials |
| United States | NIST IR 8547 (final 27 October 2026) | Guidance | **Deprecated after 2030; disallowed after 2035** | Quantum-vulnerable public-key algorithms leave use |
| United States | CNSA 2.0 FAQ v2.2 (October 2026) | Binding on US national security systems | **1 January 2027** | CNSA 2.0 required in all new acquisitions |
| United States | CNSA 2.0 | Binding on US national security systems | **31 December 2030** | Equipment and services that cannot support CNSA 2.0 phased out unless excepted |
| United States | CNSA 2.0 / CNSSP 15 | Binding on US national security systems | **31 December 2031** | CNSA 2.0 mandated for use |
| United States | CNSA 2.0 | Binding on US national security systems | **2030 / 2033 / 2035** by system type | Firmware and software signing exclusive by 2030; web, cloud and operating systems by 2033; complete by 2035 |
| United States | NSA advisory, 2 December 2026 | Advisory, adds no new dates | Immediate | NSS owners, operators and vendors immediately accelerate the transition |
| European Union | NIS Cooperation Group PQC Roadmap (June 2025) | Guidance | **31 December 2026** | Each Member State defines its PQC roadmap; planning for high- and medium-risk use cases under way |
| European Union | NIS Cooperation Group PQC Roadmap | Guidance | **21 December 2030** | High-risk use cases migrated, including critical infrastructure and finance; quantum-vulnerable public-key cryptography not to be used on its own |
| European Union | NIS Cooperation Group PQC Roadmap | Guidance | **2035** | Finish as much as feasible |
| European Union | COM(2026) 13 | **Proposed directive**, amending NIS2 | Adopted date not yet set | Article 7(2)(k) would require national policies for the transition to PQC — the first explicit PQC requirement in directive text |
| European Union | DORA and Delegated Regulation | Binding on financial entities | In force, since 5 January 2025 | ICT risk management, third-party risk |
| United Kingdom | NCSC migration timelines | Indicative | **2028** | An initial migration plan covering the entire estate |
| United Kingdom | NCSC migration timelines | Indicative | **2031** | Critical infrastructure and sensitive-data handlers upgraded |
| United Kingdom | NCSC migration timelines | Indicative | **2035** | Transition complete |
| Canada | ITSM.40.001, Roadmap for PQC migration for the Government of Canada | Binding on departments | **April 2026** | Each department develops an initial post-quantum migration plan |
| Australia | ACSC Information Security Manual | Binding under the national security framework | Published **September 2026**; refined migration plan by end of 2026 | PQC transition requirements and specific cryptographic controls |
| Australia | National target | Policy | **2030** | — |
| Singapore | CSA Quantum-Safe Migration Handbook v1 and Quantum Readiness Index v1.0 | Published **16 July 2026** | Three milestones | Migration dates for Critical Information Infrastructure |
| Singapore | National funding | Commitment | Through **2030** | S$400 million for quantum technology, of which S$100 million from the Monetary Authority for the financial sector |
| Japan | National cryptographic modernisation | Policy | — | — |
| South Korea | KISA-led | Policy | — | — |
| India | Critical infrastructure target | Policy | **2029** | — |
| China | National quantum mandate, SM2/SM3/SM4 as national algorithms | Policy | **2033** | — |
| Gulf, notably UAE | UAE Cyber Security Council and ATRC agreement | National programme, **11 May 2026** | — | EQKD with VentureOne; QuantumGate crypto discovery tool; TII national cryptographic libraries |
| Africa | SITG-Consulting readiness assessment (54 states) | Assessment | — | For **46 of 54 (85.2%)** there is no publicly verifiable PQC-specific activity above the lowest evidence threshold. Egypt at Tier 4 |
| Global payments | PCI DSS v4.0.1 requirements 12.3.3 and 4.2.1.1 | **Binding, contractual** | **Required since 31 March 2025** | Cipher suite and protocol inventory, viability monitoring and a response plan reviewed at least every twelve months, and a trusted key and certificate inventory |
| Web, globally | CA/Browser Forum certificate lifetimes | Binding on public CAs | **15 March 2026** → 200 days | Twice-yearly reissue |
| Web, globally | CA/Browser Forum certificate lifetimes | Binding on public CAs | **15 March 2027** → 100 days | Five-times-yearly reissue |
| Web, globally | CA/Browser Forum certificate lifetimes | Binding on public CAs | **15 March 2029** → 47 days | Twelve-times-yearly reissue |

## The three dates to put in a plan first

1. **19 March 2027** — the CISA cryptographic bill of materials minimum elements. Build the inventory to that shape before the specification exists.
2. **31 December 2027** — the NIST pilot completes. The results of that pilot are the first real-world data on what a working migration costs.
3. **15 March 2027** — public certificate lifetimes drop to 100 days. Your certificate renewal pipeline has to exist, and that is the natural vehicle for post-quantum issuance.

## The dates that are not yet dates

- **Public browser-trusted post-quantum certificates.** No date. Let's Encrypt targets a 2027 staging environment and 2027 production readiness for Merkle Tree Certificates; no public CA has a general availability date.
- **A quantum computer that breaks RSA.** No date, and no authority is forecasting one publicly. The December 2026 disagreements are about the strength of the evidence, not about a date.
- **The NIST algorithm-specific draft for ML-KEM in IKEv2.** Not yet an RFC, so vendor implementations use pre-RFC identifiers today.
