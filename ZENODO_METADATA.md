---
title: "The PQC Survival Guide"
subtitle: "A practical, provider-specific, region-aware guide to migrating an enterprise from classical to post-quantum cryptography"
creators:
  - name: "Mc Kenzie, Gerald Enrique Nelson"
    affiliation: "Tico Internet LLC"
    orcid: ""
keywords:
  - "post-quantum cryptography"
  - "quantum computing"
  - "cryptography"
  - "cybersecurity"
  - "network security"
  - "enterprise security"
  - "encryption"
  - "digital signatures"
  - "information security"
  - "risk management"
  - "ML-KEM"
  - "ML-DSA"
  - "SLH-DSA"
  - "FIPS 203"
  - "FIPS 204"
  - "hybrid TLS 1.3"
  - "cryptographic bill of materials"
  - "NIST IR 8547"
  - "CNSA 2.0"
  - "Executive Order 14412"
subjects:
  - "Computer and Information Science"
  - "Mathematics and Applications"
  - "Security and Privacy"
description: |-
  **A practical, provider-specific, region-aware guide to migrating an
  enterprise from classical to post-quantum cryptography.**

  On 30 November 2026, four theoretical papers describing a
  quasi-polynomial quantum algorithm for Module-LWE, the problem
  underneath ML-KEM and ML-DSA, changed the urgency of the transition for
  every organisation holding long-lived sensitive data. On 2 December,
  three United States government bodies published three different
  positions on the same subject in forty-eight hours, and eight large
  technology companies asked everyone else to migrate as soon as
  possible.

  **Nothing you run is broken. Nothing you run is safe to leave for the
  end of the decade.** The deadlines are published, and they are the ones
  to plan against. This book is the working answer: twenty-eight
  chapters in four parts, covering what changed and the arithmetic that
  sets the deadline; the standards and the four major cloud providers,
  the edge, the network appliances, the certificate authorities and the
  hardware tier, platform by platform and field by field; five estate
  scenarios run end to end; and the programme itself, from discovery and
  the cryptographic bill of materials through sequencing, crypto agility,
  the vendor map by job, the five organisation shapes, the board brief,
  and the next thirty, ninety and three hundred and sixty-five days.

  Every procedure is determinate. Every command shows what success looks
  like and what failure looks like. Every step carries its blast radius
  and its reversal. Every complex term is explained in plain words at
  first use, and every claim carries a source and a date, with
  vendor-reported, forecast and second-hand figures marked as such.

  Published under the Apache License, Version 2.0. The research behind
  the book, with every source classified by its evidential weight, is
  carried in the accompanying repository at
  https://github.com/lordxmen2k/PQC-Survival-Guide under the same licence.
license: "Apache-2.0"
doi: "10.5281/zenodo.24787405"
publication_date: "2026-12-03"
version: "1.0"
resource_type: "book"
---

# The PQC Survival Guide

**A practical, provider-specific, region-aware guide to migrating an
enterprise from classical to post-quantum cryptography.**

Gerald Enrique Nelson Mc Kenzie
Tico Internet LLC
2026 First Edition
Apache License 2.0
DOI **10.5281/zenodo.24787405**

---

## What is in the release

| File | What it is |
|---|---|
| `PQC-Survival-Guide.pdf` | The complete book, typeset from the LaTeX source |
| `PQC-Survival-Guide-source.tar.gz` | The full source: manuscript, figures, build scripts and verification gates |

## Subject headings

- Computer and Information Science
- Mathematics and Applications
- Security and Privacy

## Keywords

**Generic**

post-quantum cryptography, quantum computing, cryptography, cybersecurity,
network security, enterprise security, encryption, digital signatures,
information security, risk management

**Specific**

ML-KEM, ML-DSA, SLH-DSA, FIPS 203, FIPS 204, hybrid TLS 1.3, cryptographic
bill of materials, NIST IR 8547, CNSA 2.0, Executive Order 14412

## Where the DOI appears

The DOI is carried in exactly seven places in this work, and nowhere else:

| # | Placement | File |
|---|---|---|
| 1 | The single LaTeX definition | `book/source/preamble.tex` |
| 2 | The copyright page | `book/source/frontmatter.tex` |
| 3 | The colophon | `book/source/backmatter.tex` |
| 4 | The cover artwork | `book/source/cover_front.tex` and `book/source/cover_back.tex` |
| 5 | This file | `ZENODO_METADATA.md` |
| 6 | The repository README | `README.md` |
| 7 | The source ledger | `research/source_ledger.md` |

## Licence

Apache License, Version 2.0. The complete licence text is available at
<https://www.apache.org/licenses/LICENSE-2.0>.

The content of this book is public and non-classified. Every fact, figure,
measurement and quotation presented in it is drawn from published and
openly available sources, each identified in the source ledger and, where
the claim is load-bearing, cited in the text with its primary reference
and its date.