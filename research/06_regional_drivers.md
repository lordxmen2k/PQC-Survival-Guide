# 06 — Regional drivers

Working notes. The full argument is in `RESEARCH_BASE.md` section 7. The consolidated table is in `references/deadline-table.md`.

Cryptographic policy is national. The dates, the algorithms and sometimes the suppliers differ by jurisdiction. A book with a single global chapter is a book nobody in half the world can use.

## European Union — from guidance to law

- **April 2024** — Commission **Recommendation on Post-Quantum Cryptography**, encouraging Member States to develop comprehensive strategies for a coordinated, synchronised transition.
- **June 2025** — **NIS Cooperation Group**, *Coordinated Implementation Roadmap for the Transition to PQC*, Part 1 v1.1, 11 June 2025, hosted by ENISA. **First Steps** required to initiate; **Next Steps** that follow. Many are explicitly **no-regret** moves supporting NIS2 compliance.
  - **31 December 2026** — PQC roadmaps defined in each Member State; planning for high- and medium-risk use cases under way.
  - **21 December 2030** — high-risk use cases migrated, including critical infrastructure (water, energy, health care, **finance**, transportation); and quantum-vulnerable public-key cryptography shall not be used on its own after 2030 for high-risk use cases.
  - **2035** — finish as much as feasible.
- **January 2026** — cybersecurity simplification package **COM(2026) 13** proposes a directive **amending NIS2** with the **first explicit PQC requirement written directly into the directive text**. Article 7(2)(k) would require Member States to adopt national policies for the transition to PQC.
- **DORA** and the Delegated Regulation apply to financial entities; the Commission has issued related technical guidance.

Sources: enisa.europa.eu; digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography; ssh.com academy; kavachq.in.

## United Kingdom

**NCSC, *Timelines for migration to post-quantum cryptography*** (March 2025; current PDF hosted August 2026).

- **Phase 1** — a full discovery exercise.
- **2028** — initial migration plan covering the entirety of the estate.
- **2031** — critical infrastructure and sensitive-data handlers upgraded.
- **2035** — transition complete.

The NCSC calls it "a mass technology change that will take a number of years" and says to begin preparing now "to allow for a smoother, more controlled migration that will reduce the risk of rushed implementations". Its position, on 3 December 2026: Anthropic's AI research **poses no practical threat**.

Sources: ncsc.gov.uk/guidance/pqc-migration-timelines; ncsc.gov.uk/news/pqc-migration-roadmap-unveiled; adsadvance.co.uk.

## The rest of the world

| Region | Instrument | Dates | Note |
|---|---|---|---|
| Canada | **ITSM.40.001**, Roadmap for PQC migration for the Government of Canada | Departmental plans due **April 2026** | Also the **CFDIR QRWG *Framework for Estimating the Costs of Migrating to PQC*, v01, 29 June 2026** — the most practically useful cost document found |
| Australia | **ACSC Information Security Manual** with PQC transition requirements | Published **September 2026**; refined plan end of 2026; national target **2030** | The ISM is the enforceable instrument. **Q-CTRL** (Sydney) is the most prominent local specialist |
| Singapore | **CSA Quantum-Safe Migration Handbook v1** and **Quantum Readiness Index v1.0** | Published **16 July 2026**; three milestones for Critical Information Infrastructure | **S$400 million** through 2030, of which **S$100 million from MAS** for the financial sector — the most concretely funded programme found |
| Japan | National cryptographic modernisation; semiconductor-led | — | **Fujitsu, NEC, NTT, Toshiba, AIST**. Toshiba Europe named BT and Colt under an Innovate UK contract, 6 November 2026 |
| South Korea | **KISA**-led | — | Samsung SDS active in PQ software |
| India | Critical infrastructure target **2029**; National Quantum Mission; C-DAC | 2029 | TCS, Infosys, Wipro, Tech Mahindra; eMudhra; JISA Softech, pQCee, QNu Labs, Quantum XChange |
| China | National quantum mandate, **2033** horizon; SM2/SM3/SM4 as national algorithms | 2033 | Venustech, CFCA, ZTE, Ant Group, China Telecom Quantum Security Lab (SQAS) |
| Gulf | **UAE Cyber Security Council and ATRC** agreement for a national PQ transition | **11 May 2026** | EQKD with VentureOne; **QuantumGate's Crypto Discovery Tool** in "one of the world's first coordinated national post-quantum migration programmes"; **TII-developed national cryptographic libraries**. **Saudi Vision 2030** and the UAE national cloud programme drive it |
| Africa | **SITG-Consulting *Africa's Post-Quantum Readiness 2026*** assessed 54 states | — | For **46 of 54 (85.2%)** there is no publicly verifiable PQC-specific activity above even the lowest evidence threshold. **Egypt at Tier 4**. **Cassava Technologies / Liquid C2 with Graphiant** from H1 2027. Practical route is hyperscaler regions: AWS Cape Town, Azure South Africa (Johannesburg), Google Cloud Johannesburg |
| Global payments | **PCI DSS v4.0.1, requirements 12.3.3 and 4.2.1.1** — binding (contractual) | **Required since 31 March 2025** | Cipher suite and protocol inventory, viability monitoring and a response plan reviewed at least every 12 months, plus a trusted key and certificate inventory. The only binding, already-live cryptographic obligation found |

Sources: quantumgateway.foundation/navigator/pqc-efforts.html (updated Nov 2026); ccapac.asia Quantum Readiness in Asia 2026; sitg-consulting.com; cipherstance.com; ssh.com academy; quantumbrief.ca.
