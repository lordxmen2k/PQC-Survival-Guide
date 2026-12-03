# Scenario — Public sector

**Profile.** A government department or agency. Constrained procurement, published transparency obligations, a change advisory board that must approve anything, and a need to show a written answer to a question that may come from a legislature, an audit office, or a newspaper.


## 1. What this is, in ordinary words

The encryption your departments rely on was designed to be unbreakable by the computers of the 1980s. It still is. A post-quantum change means using encryption that would also survive a computer built for the 2040s, before one exists — and for a public body it also means producing the paperwork that shows you did it.

## 2. Why it matters to you

- **You are the audience the machinery was written for.** Executive Order 14412 describes how a migration programme is run, in terms you can copy: a named lead, a testable scope test, an inventory reviewed before the plan, and shared procurement and training.
- **Your deadline is probably the earliest of any organisation type.** Key establishment by 31 December 2030 and digital signatures by 31 December 2031, for US federal agencies. Most other jurisdictions are later or softer.
- **You will be asked for evidence, not assurance.** A legislative committee, an audit office and a newspaper will each ask the same question, and the answer has to be a document.
## The honest scoping

You are the audience the United States federal government wrote EO 14412 for, which means the machinery is documented, tested and free to copy. That is an advantage, and it is unusual.

**Your deadline is probably the earliest of any organisation type.** The US federal dates are the sharpest published anywhere: key establishment by 31 December 2030, digital signatures by 31 December 2031, and a NIST pilot completed by 31 December 2027. Most other jurisdictions are later or softer. If you are a US federal agency, you have a working plan to copy.

## 4. The steps

### Step 1 — Copy the EO 14412 machinery, not just its dates

Four elements transfer directly: a **named PQC migration lead** per agency reporting to the CIO; a **scope test** based on a FIPS 199 impact value of high; an **inventory reviewed before the plan**; and **shared procurement and joint training** so a small body buys what a large one buys. See `research/02_standards_and_deadlines.md`.

### Step 2 — Classify your systems against the scope test

A high impact system is one where at least one security objective — confidentiality, integrity or availability — carries a FIPS 199 potential impact value of high. That is a testable threshold, not a mood. If you have never assigned impact values, that is week one.

### Step 3 — Follow the published federal guidance rather than writing your own

NIST IR 8547 (final 27 October 2026) for the algorithm schedule; CNSA 2.0 FAQ v2.2 (October 2026) for the required algorithm set; the CISA, NSA and NIST Quantum-Readiness factsheet of 21 August 2023 for the original roadmap; and the NIST NCCoE Migration to Post-Quantum Cryptography project and its FAQ for the reference discovery approach.

### Step 4 — Follow the sequencing, because it is sequenced for a reason

The order separates **key establishment** (31 December 2030) from **digital signatures** (31 December 2031), which is the same order the technical evidence supports: hybrid key exchange is deployable now on every major platform, and signatures are not, because no public CA issues browser-trusted post-quantum certificates and an ML-DSA chain breaks handshake assumptions.

### Step 5 — Put the requirement into procurement now

You write the contracts. Require post-quantum key agreement support in new acquisitions, so the systems you buy in the next three years arrive with hybrid support rather than requiring a migration you then pay for twice.

### Step 6 — Use the international dimension if you need it

EO 14412 Sec. 5 requires the Secretary of State, with NIST, DHS, War and DNI, to engage foreign governments and industry groups in key countries to encourage their transition to NIST-standardised algorithms. If your country has no national instrument, this is the channel to start the conversation through.

## 5. What this does not cover

- **A bespoke crypto-agility framework.** NIST, CISA and NSA have all published guidance. Use it.
- **Procuring a bespoke discovery tool** before you have tried the published ones. The NCCoE project has a reference approach and the commercial tools differ less than their marketing suggests.
- **Waiting for a national instrument if you are not the regulated party.** If you are a public body outside the United States, the EU Roadmap, NCSC timelines, and the Canadian framework are all usable as-is.

## 6. The trap and what to watch

> **Note — the published inventory is a document that will be read by people who are not on your side.** A legislative committee, an audit office and a newspaper will each ask the same question about the same table. Build it to be accurate rather than complete, record a confidence column so that the gaps are visible, and regenerate it from a pipeline rather than maintaining it by hand. An inventory that is stale is worse than no inventory, because it is cited.

- **The CISA CBOM guidance**, due around 19 March 2027. Every public body that publishes a CBOM schema will be watched by every other.
- **Procurement cycles.** Public procurement is slow in both directions. A requirement written today affects systems you buy in two to four years.
- **Audit and transparency scrutiny.** A published inventory is a document that will be read by people who are not on your side. Make it accurate and make it boring.

## 7. The measurement

- **Inventory coverage**, as a percentage of high impact systems with an owner and a data lifetime.
- **Hybrid key adoption**, from platform telemetry, per service.
- **Procurement coverage**, as a percentage of new acquisitions requiring post-quantum support. This is the number that determines whether your position in 2030 is better or worse than your position today.
