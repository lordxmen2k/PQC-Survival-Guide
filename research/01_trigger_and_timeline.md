# 01 — The trigger and the timeline

Working notes. Sources and dates inline. The full argument is in `RESEARCH_BASE.md` section 1.

## Why this book is being written now

The trigger is a sequence, not an announcement. Four things happened inside four days.

### 30 November 2026 — Anthropic releases four lattice papers

Found by an unreleased internal Claude model, formalised with Lean 4 in the public `anthropics/formal-math` repository (commit 44431b0).

- Main paper: *Galactic Quasi-Polynomial Quantum Algorithms for Integral and Module Lattices*, 283 pages, alphaXiv id `2611.quantum-algorithms-module-lattices`.
- Result: quasi-polynomial-time quantum algorithms for several lattice problems, including **search Module-LWE with short secret and error** — the family under ML-KEM (FIPS 203) and ML-DSA (FIPS 204).
- Qualifier, from Anthropic: works "only for very large key sizes (much larger than are used in reality)". At real key sizes it remains "dramatically slower than the methods that already exist". Anthropic tested whether it could become a practical threat and concluded it could not.
- Anthropic's own conclusion: results "lower our long-term confidence in structured lattices"; the other three papers "raise our overall confidence in unstructured lattices".
- Not peer reviewed at time of release. Independent analysis: arXiv:2612.02416, *Thermodynamic limits of a quasi-polynomial quantum algorithm for module lattices*, 1 December 2026.

Sources: anthropic.com/news; github.com/anthropics/formal-math; AP apnews.com/article/88c9148acb39fb23fc344f0f53cd1596; CBS News 30 Nov 2026; Nature d41586-026-03913-3; Tenable FAQ; Quantum Brief.

### 2 December 2026 — ONCD, NSA and CISA joint statement

*Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities*. Released by the Office of the National Cyber Director, the NSA and CISA.

- "Recent advancements in Super Intelligence (SI) are ushering in the most significant and rapid technological transformation since the Industrial Revolution."
- Frontier models "have demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics."
- "Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use. Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography."
- Calls on industry and government to "work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities."

Sources: cisa.gov; whitehouse.gov/briefings-statements/2026/12/.

### 2 December 2026 — NSA advisory, same day, sharper

*NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems*. The NSA advises National Security Systems owners, operators and vendors to immediately accelerate the transition.

- "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use."
- "This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information... Adversaries are already collecting encrypted information to decrypt once the capabilities become available."
- Organisations "must prioritize" the transition "before outdated systems can be exploited."
- The advisory adds practical steps but no new dates and no new algorithms.

Sources: nsa.gov press release; Breaking Defense, 2 December 2026; CNBC, 2 December 2026; Reuters, 2 December 2026.

### 2 December 2026 — eight companies

Joint statement published by Anthropic. Signatories: **Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle**.

- "We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet."
- Some versions of the statement listed SpaceX. Elon Musk said on X he had been busy and "missed the request to include SpaceX".

Source: anthropic.com/news/joint-statement-post-quantum-cryptography, published 2 December 2026.

## Three governments, three positions

| Government | Date | Position |
|---|---|---|
| NSA | 2 Dec 2026 | Disclosures pose a significant threat; accelerate immediately |
| ONCD + NSA + CISA | 2 Dec 2026 | Current assessment: no immediate and widespread threat |
| UK NCSC | 3 Dec 2026 | Anthropic's AI research poses no practical threat; urges 2031 upgrades |

Reuters could not reconcile the two NSA statements. Neither identifies the algorithms, the discoverers, or the impact.

Cloudflare CEO Matthew Prince on X: "Do not ignore this. Do not underestimate it... it's urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards." Asked what was vulnerable, he said to assume "anything that uses RSA or Elliptic Curve cryptography." Reuters reported crypto prices fell.

## The July precedent

On **28 July 2026** Anthropic published *Discovering cryptographic weaknesses with Claude*, using Claude Mythos Preview.

- **Improved key recovery attack on HAWK**, a post-quantum digital signature scheme, via a previously unexploited nontrivial automorphism in the lattice HAWK uses. Consequence: **HAWK keys must double in size**. Anthropic: "specific to HAWK and does not impact other NIST post-quantum signature candidates or lattice-based cryptography in general".
- **Improved attack on reduced-round AES** (6 and 7 rounds).
- A practical attack recovering a **13-round LEA key in under 2^30 chosen plaintexts, under an hour on a modern desktop**.
- Partnered with **ETH Zurich, Tel Aviv University and TU Berlin** to build **CryptanalysisBench**.

Source: anthropic.com/research/discovering-cryptographic-weaknesses.

## What the record does not say

The content of the undisclosed discoveries is not public. Neither NSA statement identifies the algorithms, the discoverers, or the impact. The book must not speculate.
