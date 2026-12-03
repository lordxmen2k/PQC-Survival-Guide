# Scenario — Regulated financial institution

**Profile.** A bank, insurer, payment institution or asset manager under DORA, PCI DSS and national supervision. Multiple cloud accounts, private networks, an internal PKI, long-lived customer and regulatory data, and a supervisor with an opinion.


## 1. What this is, in ordinary words

A bank protects customer records, payment records and regulatory records with encryption designed in the 1980s. It still works against every computer in use today. The post-quantum change means using encryption that would also survive a computer built for the 2040s — before one exists — and being able to prove to a regulator that you did.

## 2. Why it matters to you

- **Two obligations are already live and dated.** PCI DSS v4.0.1 requirements 12.3.3 and 4.2.1.1 have applied since 31 March 2025 and require a cipher suite and protocol inventory, viability monitoring and a response plan reviewed at least every twelve months, and a trusted key and certificate inventory. The EU PQC Roadmap names finance among high-risk use cases with 21 December 2030 as the date after which quantum-vulnerable public-key cryptography shall not be used on its own.
- **Your data has the longest shelf life of any organisation type.** Customer identity and payment records: ten to thirty years. That sets the deadline, and no quantum timeline can move it.
- **Your regulator will ask for the inventory before it asks for the migration.** Produce the evidence and the conversation becomes easy. Arrive without it and it does not.
## The honest scoping

This is the hardest organisational shape in the book and the one where a wrong answer has consequences beyond your own estate. Three regulators are already involved in your cryptography without saying so: the card scheme through PCI DSS, the EU through DORA and the PQC Roadmap, and your national supervisor through whatever it has issued.

**Read the regulation as a specification, not as a risk.** The dates are published. The work is not to decide whether to migrate; it is to produce the evidence that you are.

> **Note — the binding constraint is the one nobody argues about.** Two of the three drivers are live and dated. PCI DSS v4.0.1 requirements 12.3.3 and 4.2.1.1 have applied since 31 March 2025 and require a cipher suite and protocol inventory, viability monitoring and a response plan reviewed at least every twelve months, and a trusted key and certificate inventory. The EU Roadmap names finance among high-risk use cases, with 21 December 2030 as the date after which quantum-vulnerable public-key cryptography shall not be used on its own. Your supervisor will ask for the inventory before it asks for the migration.

## What to do, in order

## 4. The steps

### Phase 0, the first month — three artefacts

1. **The cryptographic inventory**, machine-readable, built to the shape CISA is due to publish around 19 March 2027 under EO 14412 Sec. 5(b)(3). See `examples/cbom-inventory-build.md`.
2. **The data lifetime register.** How long must each category of data stay confidential? Customer identity and payment records: ten to thirty years. Regulatory and capital reporting: seven to ten, sometimes longer because of restatement windows. This register is the programme; everything else is a task in it.
3. **The high impact system list**, using your own impact assessment, with a FIPS 199 impact value of high for at least one security objective.

### Phase 1, the first quarter — the edge, and the evidence

Follow `scenarios/deployment/multi-vpc-multicloud.md` Phase 1, then produce the evidence packet your supervisor and your auditor will ask for: the hybrid key adoption percentage per property from platform telemetry; the inventory coverage against the high impact list; the cipher suite and protocol inventory PCI DSS 12.3.3 requires, refreshed on a twelve-month cycle; and the viability monitoring and response plan that the same requirement asks for. That last document is where you say what you will do when an algorithm is deprecated.

### Phase 2, two to four quarters — the chain, root-first

Private PKI is where a bank differs from everyone else, because the internal chain authenticates service-to-service traffic and every internal user. Choose one private CA path — AD CS on Windows Server 2025, AWS Private CA, or DigiCert Private CA and Trust Lifecycle Manager — and follow `examples/certificate-chain-root-first-migration.md` exactly, including the root-first order and the chain-length decision.

### Phase 3, four quarters onward — the long-lived data

Join the inventory to the data lifetime register and sort by the product. The systems protecting data that must stay secret longest come first, however old they are. This is where a bank spends most of its effort and where the return is clearest.

### Phase 4 — the gates, and the supervisory conversation

Name every system you will not migrate and the control you are applying instead, from the four options in `scenarios/deployment/multi-vpc-multicloud.md` Step 4.2. Then have the conversation with your supervisor before you have to.

## 5. What this does not cover

- **Quantum key distribution.** Different technology, different trust model, different cost. It does not solve the software migration problem and it does not help with the card scheme.
- **Replacing classical algorithms in systems whose data is short-lived.** A system with a two-year confidentiality requirement does not need a migration programme. It needs a note.
- **A PQ vendor who cannot show you the telemetry.** If you cannot measure the negotiated group, you cannot evidence the migration, and the migration becomes an assertion.

## 6. The trap and what to watch

- **Your card scheme.** PCI DSS is the one obligation that is already live and already audited.
- **Your cloud providers and your outsourcers.** DORA makes critical ICT third parties responsible in their own right; their migration reaches you as contractual change, often with a date attached.
- **The EU NIS2 amendment.** COM(2026) 13 would write post-quantum cryptography into directive text for the first time. When it is adopted, national implementation dates will follow.
- **Your national supervisor.** The UK, Canada, Australia, Singapore, India and the Gulf have all published dates. They are not aligned with each other, and a bank operating across several of them inherits several of them.

## 7. The measurement

| What | How | Target |
|---|---|---|
| Cryptographic inventory coverage | Percentage of inventoried systems with an owner and a data lifetime | 100% of high impact systems before Phase 1 ends |
| Edge hybrid adoption | Negotiated group in platform telemetry, per property | 100% of edge terminations within Phase 1 |
| Origin hybrid adoption | Negotiated group at each origin | Rising through Phase 2 |
| PQ signature coverage | Percentage of certificates signed with a post-quantum algorithm | Rising for private PKI in Phase 2; zero for public web until MTCs arrive |
| Data lifetime coverage | Percentage of long-lived data sets with a re-encryption date | 100% of data with a lifetime over ten years by Phase 3 |
| Gates | Number of systems on a gate, each with a review date | Falling every quarter |
