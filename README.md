# The PQC Survival Guide

**A practical, provider-specific, region-aware guide to moving an enterprise from classical to post-quantum cryptography.**

Gerald Enrique Nelson Mc Kenzie — Tico Internet LLC
Apache License 2.0
DOI 10.5281/zenodo.24787405

---

## What this repository is

This is the complete working repository for the book. It holds the research the book is built on, the scenario library, the worked examples, the platform reference sheets, and — in `book/` — the manuscript itself as it is written.

The book exists because of what happened in the last week of November 2026. Anthropic's models found a new quantum algorithm against the mathematics underneath the NIST post-quantum standards. The NSA advised National Security Systems owners to immediately accelerate the transition. The ONCD, NSA and CISA published a joint statement on the same disclosures. And Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle jointly asked the world to migrate as soon as possible.

The engineering question that follows is not *should* we migrate. It is *how*, *in what order*, *on which platform*, *under which national rule*, and *how much of it can be done this quarter without breaking anything*.

## The spine of the book

> The migration is a discovery problem wearing an algorithm costume — and the speed comes from sequencing the easy edge first to buy time for the origin and the application layer, not from a product.

Three facts drive everything:

1. **The deadline comes from data lifetime, not from a quantum computer.** If your data must stay secret for ten years, you have a ten-year problem regardless of when a quantum computer arrives.
2. **The edge is already done; the origin is not.** Browsers negotiate hybrid post-quantum TLS by default, and every major CDN does too. Only about 13% of origin servers support it. That gap is the whole remaining workload.
3. **The certificates are the wall, not the algorithms.** The largest standard ML-DSA signature is 4,627 bytes, 72 times a 64-byte ECDSA P-256 signature, and a typical web handshake carries five of them.

## How to use this repository

| Directory | What is in it |
|---|---|
| `research/` | The researched facts, sourced and dated. Start with `RESEARCH_BASE.md`. |
| `scenarios/` | Step-by-step migration procedures, by deployment shape and by organisation type. |
| `examples/` | Worked examples, taken all the way through with real commands and outputs. |
| `platform/` | Per-provider reference sheets — what is on by default, what is opt-in, what is still classical. |
| `references/` | Glossary, terminology schedule, the global deadline table, the vendor index. |
| `tools/` | A checker that enforces the book's determinacy and completeness rules on the scenario library. |
| `book/` | The manuscript. LaTeX source, build script and verification gates. |

### Start here

- New to this? Read `scenarios/README.md` — it maps your organisation to a scenario and a timeline.
- Looking for your platform? Go to `platform/`.
- Want the evidence? `research/RESEARCH_BASE.md` has every claim with a source and a date.
- Writing the book? `BUILD_NOTES.md` has the editorial rules, including the ones that make a chapter unacceptable if broken.

## The rules the book obeys

These are not aspirations. They are checked by `tools/check_scenarios.py`, which the build runs.

1. **No ambiguity.** Every instruction is determinate. One recommended path, not a menu. Every value given. Every command shown with what success and failure look like. The reader never has to choose a policy, guess a value, or consult their vendor to continue.
2. **Every complex term is explained.** Plain meaning first, formal term in brackets, at first use. Everything in `references/glossary.md`.
3. **Examples first.** Every concept is taught by a concrete artefact before the general statement. Every chapter carries at least one example.
4. **Clarity notes.** Where something needs making clearer, a note is added rather than another paragraph. Six kinds of note, defined in `BUILD_NOTES.md`.
5. **Nothing guessed.** Where the public record does not determine the answer, the book says so and gives a default, rather than inventing a procedure.

## Status

| Component | State |
|---|---|
| Research base | Complete — 17 sections, every claim sourced and dated |
| Scenario library | Three primary scenarios in full, plus deployment and organisation variants |
| Worked examples | Four, including the full nginx procedure and a root-first certificate migration |
| Platform sheets | Five hyperscaler and edge providers, plus appliances and certificate authorities |
| References | Glossary, terminology schedule, global deadline table, vendor index by region |
| Manuscript | `book/` prepared; chapters to be written against this research |
| Verification | `tools/check_scenarios.py` and `book/build/verify.py` |

## Licence

Apache License 2.0. See `LICENSE`.

Every source is cited with its URL and its date. Claims that are vendor-reported, analyst-forecast or second-hand are marked as such in the text, because the difference between what is known and what is asserted is the difference between a useful book and a dangerous one.
