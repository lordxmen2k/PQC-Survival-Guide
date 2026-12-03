# Scenario 3 — A multi-VPC, multi-cloud estate

> **Note — no public case study of a completed bank post-quantum migration exists.** This scenario is an analytical construction from the provider architectures and the instruments documented in `research/`. Every provider-specific step below is sourced. The sequencing logic is the author's judgement, and the book must say so in the same way.

## 1. What this is, in ordinary words

A large organisation's estate is a set of networks — virtual private clouds inside one provider, and connections between providers. Every one of those networks has places where a connection is encrypted and a place where a certificate proves who is on the other end. Turning on the new encryption is straightforward at each point. What is hard is knowing how many of those points there are, which are the ones protecting data that has to stay secret for thirty years, and which are owned by a team that does not know the question is being asked.

## 2. Why it matters to you

At this scale you have three things a small estate does not have: a regulator, a contractual obligation that is already live, and dependencies on systems you do not control.

- **PCI DSS v4.0.1, requirements 12.3.3 and 4.2.1.1** have required a cipher suite and protocol inventory, viability monitoring and a response plan reviewed at least every twelve months, plus a trusted key and certificate inventory, **since 31 March 2025**. That is already your obligation whether or not you have started.
- **DORA** applies to financial entities and to their critical ICT third parties, which is why your cloud provider and your largest outsourcer have their own migration obligations that will reach you as contractual change.
- **The EU PQC Roadmap** names finance explicitly among high-risk use cases, with 21 December 2030 as the date after which quantum-vulnerable public-key cryptography shall not be used on its own.

## 3. Where the state of play is

The measured facts that shape the plan:

- The three largest clouds all negotiate hybrid ML-KEM on their public endpoints and at their edges.
- Only about 13% of origin servers support post-quantum key exchange. The edge being done and the origin not is the normal case.
- Every regulator, in every jurisdiction researched, has published dates. None of them is later than 2035.
- No public CA issues browser-trusted post-quantum certificates as of 30 September 2026.
- Windows Server 2025 can issue ML-DSA certificates from AD CS. AWS Private CA can issue ML-DSA. DigiCert Private CA can issue ML-DSA.

Sources: `research/01` to `research/07`; `platform/` sheets.

## 4. The steps

### Phase 0 — Weeks. Find out where you are.

**Step 0.1 — Name the accountable owner.** One person, accountable for the programme, reporting to the CIO or equivalent. EO 14412 requires exactly this of US federal agencies and the mechanism transfers directly to a private enterprise. Record the name and the deputy in a single document.

**Step 0.2 — Write down the data lifetimes.** For each category of data you hold, how long must it stay secret? Get the answer from the business, not from the security team. Typical answers: customer identity and payment records ten to thirty years; regulatory reporting seven to ten; internal communications two to five. This number is the deadline, and no other number is.

**Step 0.3 — Identify the high impact systems.** Using your own impact assessment. Under EO 14412 the definition is specific: a system where at least one security objective — confidentiality, integrity or availability — carries a FIPS 199 potential impact value of high. If you have not assigned impact values, that is the first week's work, and it is a prerequisite for everything else because it defines scope.

**Step 0.4 — Build the cryptographic inventory.** This is the phase that nearly every organisation skips, and it is the phase that determines whether the rest works. The machine-readable form is a cryptographic bill of materials, and the minimum elements for one are due from CISA around **19 March 2027** under EO 14412 Sec. 5(b)(3). Build to that shape now rather than retrofitting. See `examples/cbom-inventory-build.md`.

**Step 0.5 — Get the two numbers that are already binding.** The PCI DSS cipher suite and protocol inventory, and the trusted key and certificate inventory. These are required today. They are also a head start on the full inventory, because the certificate inventory is a subset of it.

> **Note — the cheapest useful thing you will do this quarter is Step 0.4.** The Entrust and Ponemon 2026 study of 4,149 practitioners found only **38% of organisations preparing** for the post-quantum threat, *down* from 41% the year before; **43%** report full visibility into their cryptographic estate; and **41%** name the inability to improve that visibility as their single greatest concern. Visibility is not a soft measure. It is the thing that determines whether every other step you take is aimed at the right system.

### Phase 1 — One quarter. Turn on the free wins.

**Step 1.1 — Enumerate the edge terminations.** Every place where an inbound TLS connection ends: CDN, WAF, edge load balancer, API gateway, application load balancer, service mesh ingress. Write each one down with its owner. This list is short — usually tens, not thousands — and it is where the free win is.

**Step 1.2 — Turn on hybrid key agreement at each one.** The specific policy or setting is in the platform sheet for your provider:

- AWS — CloudFront is on by default across existing security policies. ALB and NLB need a PQ TLS listener policy applied to the listener, which is opt-in.
- Azure — Application Gateway needs `TlsPolicy-PQC-Preview`; Front Door needs its hybrid TLS configuration.
- Google Cloud — application and proxy load balancers need the SSL policy to name the group explicitly, then the three-stage rollout from opt-in to default.
- Oracle Cloud — OCI load balancers use the same shape as the other clouds.
- Cloudflare — already on for all proxied domains; nothing to do at the edge.

**Step 1.3 — Measure it, immediately.** Do not proceed on the basis of the configuration being applied. Each major platform records the negotiated group in its own telemetry: AWS in CloudTrail under `tlsDetails.keyExchange`; Google Cloud in load balancer logs; Azure in Application Gateway and Front Door access logs; Cloudflare in the `ClientTLSKeyExchangeGroup` field of the `http_requests` Logpush dataset. Produce the number. It is the first thing your board will ask for and it takes an afternoon.

**Step 1.4 — Confirm the client side.** A server that supports hybrid and a client that does not still negotiate classical. Confirm from outside your network, because from inside you may be talking to something else. Check the client inventory: browsers, mobile applications, command line tools, libraries, other people's software calling your APIs.

### Phase 2 — Two to four quarters. The certificates.

**Step 2.1 — Plan root-first.** Every certificate in a chain carries a signature, and the root cannot be rotated without touching everything beneath it. Migrating leaves while the root stays classical gives you no post-quantum authentication at all. Plan the order now, even if you execute it later.

**Step 2.2 — Choose the private CA path.** Three are documented and available:

- **AD CS on Windows Server 2025**, which gained ML-DSA certificate issuance in May 2026 (KB5087539). Default if you already run Windows for your issuing infrastructure.
- **AWS Private CA**, which supports ML-DSA roots and issuance, generally available since November 2025. Default if you are AWS-native.
- **DigiCert Private CA and Trust Lifecycle Manager**, which supports ML-DSA (44, 65, 87) and SLH-DSA with documented HSM requirements. Default if your PKI is already outsourced to DigiCert.

Pick one. Do not run two private CAs in parallel across the estate during a migration; you will not be able to tell which chain a certificate belongs to.

**Step 2.3 — Issue your public-facing certificates the way you can today, and do not wait.** For public web properties, no CA issues browser-trusted post-quantum certificates as of 30 September 2026. The correct behaviour is to keep your public certificates classical, and to rely on hybrid key agreement to protect the channel. The signature problem is solved when the CA can solve it, not before.

**Step 2.4 — Use the certificate lifetime squeeze.** Publicly trusted certificates are already being reissued on a schedule you do not choose: 200 days from 15 March 2026, 100 days from 15 March 2027, 47 days from 15 March 2029. You are about to reissue every certificate five times a year. Make the reissue pipeline the thing that also issues post-quantum certificates when the CA supports it.

**Step 2.5 — Check the sizes before you commit.** An ML-DSA certificate chain will exceed the 14.5 KB TCP initial congestion window and cause extra round trips. Test it on your real path, with your real intermediate devices, before you roll it out. See `research/04_certificate_wall.md`.

### Phase 3 — Four quarters onward. The application layer.

**Step 3.1 — Work backwards from the data lifetimes.** Take the inventory from Step 0.4, join it to the data lifetime from Step 0.2, and sort by the product of the two. The systems protecting data that must stay secret longest come first, regardless of how old they are.

**Step 3.2 — Replace hardcoded algorithm identifiers in your own code.** This is the work no vendor can do for you. Find them with a source-code scan: grep for the algorithm names and the key-size literals — `RSA`, `ECDSA`, `ECDH`, `sha1WithRSAEncryption`, `1024`, `2048`, `P-256` — in your own repositories and in the libraries you build against. Every hit is a place where the algorithm is decided at compile time.

**Step 3.3 — Separate the key agreement from the signature.** Most applications use the same library call for both. Splitting them means the key agreement can be migrated on a Tuesday and the signature can wait for the CA.

**Step 3.4 — Design the agility in, do not retrofit it.** Make the algorithm a configuration value at every layer you touch, with at least two implementations available and a way to switch without a deployment. This is the single change that determines whether your second migration is a quarter or a year.

### Phase 4 — The gates.

**Step 4.1 — Identify what cannot move.** Embedded devices, third-party appliances with a vendor that has not shipped PQ, long-lived protocols you do not own, and archival data you cannot re-encrypt. Name each one.

**Step 4.2 — Choose the gate for each.** In order of preference:

1. **A PQ gateway** in front of the legacy system, so the new cryptography is added outside it and the application is untouched.
2. **Re-encryption.** For data at rest, re-encrypt under a post-quantum key now, so the long-lived secret is protected by the new algorithm even though the application has not changed.
3. **Data-access governance** — tighter controls on the data while the cryptographic gap remains open.
4. **A signed risk acceptance** with a named owner and a review date, which is what the last resort looks like when it is done properly.

**Step 4.3 — Write down the review date.** A gate without a review date is a gate without an end.

## 5. What this does not cover

- **Quantum-safe hardware procurement** in detail, beyond where it appears in the platform sheets.
- **The specific cryptographic operations you perform** on long-lived data, because those are application-specific and belong in your own design review.
- **Third-party and partner integrations you do not control.** These need a contractual conversation, and the book covers the shape of that conversation rather than the content.
- **The regulator's view.** A book can tell you what has been published; it cannot tell you what your supervisor will accept. Ask.

## 6. The trap, in the order you meet it

1. **Reporting the edge as the migration.** The edge is done by default. Reporting it inflates your progress and hides the work that remains.
2. **Migrating leaves before the root.** No post-quantum authentication results.
3. **Waiting for the CA.** Public post-quantum certificates are not available. Waiting for them delays everything, including the key agreement you can do now.
4. **The employee who leaves in month four.** A migration programme with one champion is a programme with a single point of failure. The accountable owner is not the only person who must understand it.

## 7. The measurement

| What | How | Target |
|---|---|---|
| Cryptographic inventory coverage | Percentage of inventoried systems with an owner and a data lifetime | 100% of high impact systems before Phase 1 ends |
| Edge hybrid adoption | Negotiated group in platform telemetry, per property | 100% of edge terminations within Phase 1 |
| Origin hybrid adoption | Negotiated group at each origin | Rising through Phase 2 |
| PQ signature coverage | Percentage of certificates signed with a post-quantum algorithm | Zero for public web until MTCs arrive; rising for private PKI in Phase 2 |
| Data lifetime coverage | Percentage of long-lived data sets with a re-encryption date | 100% of data with a lifetime over ten years by Phase 3 |
| Gates | Number of systems on a gate, each with a review date | Falling every quarter |
