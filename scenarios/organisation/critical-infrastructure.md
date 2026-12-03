# Scenario — Critical infrastructure operator

**Profile.** Energy, water, health care, transport, or digital infrastructure. Often state-owned or heavily regulated. Long asset lifetimes, operational technology mixed with information technology, and physical consequences of a failed system.


## 1. What this is, in ordinary words

Your plant, your grid, your water network and your hospital systems all run on control equipment that was certified when it was built and will still be running when the encryption it uses stops being acceptable. The post-quantum change means replacing the encryption on the systems you can replace, and dealing with the ones you cannot by a different route.

## 2. Why it matters to you

- **The EU names you explicitly.** The NIS Cooperation Group Roadmap lists water, energy, health care and transportation as high-risk use cases, with 21 December 2030 as the date after which quantum-vulnerable public-key cryptography shall not be used on its own.
- **Your operational technology has a twenty-year life and a one-year patching window.** The cryptographic decision on a device installed today has to be correct for twenty years. That is a different calculation from an enterprise one.
- **A failure in your estate is physical, not financial.** The consequence ordering that decides your priorities comes from your safety case, not from the algorithm list.
## The honest scoping

Two facts shape everything. First, the EU Roadmap names critical infrastructure — water, energy, health care, finance, transportation — as high-risk use cases with a **21 December 2030** date. Second, operational technology has an operational lifetime measured in decades and a patching cadence measured in years.

**Your scope is not the same as an enterprise scope.** The IT estate migrates like everyone else. The OT estate is a gate exercise, and it should be treated as one from the start rather than discovered in year two.

> **Note — the OT estate is the part of your organisation that cannot be upgraded.** Where IT can be rebuilt, OT frequently cannot: the device is certified, the vendor has moved on, and replacing it means a physical site visit and a maintenance window that may be once a year. Classify every OT device by whether it can be updated at all, before you classify it by whether it should be.

## 4. The steps

### Step 1 — Separate IT from OT by who can change the software

Not by the network diagram. An OT device whose firmware was signed at manufacturing and cannot be re-signed without the vendor is a different class from a device whose firmware you rebuild. Follow `scenarios/deployment/iot-and-embedded.md` for how to classify.

### Step 2 — Get your national sector position in writing

The UK, Canada, Australia, Singapore, India, the Gulf and the EU have all published national positions, and the sector regulator is the one who will hold you to it. Ask for the position that applies to your organisation, not the general one.

### Step 3 — Fix the IT estate on the standard three-phase programme

Follow `scenarios/deployment/multi-vpc-multicloud.md` Phase 1 for the edge, and measure it the same way. In critical infrastructure the IT estate is usually the smaller half of the problem, and it is the half where you can show progress.

### Step 4 — Work out the data lifetime for each operational system

A telemetry feed that must be confidential for two years does not need a migration programme. A control instruction that must remain unforgeable for twenty years does. Sort by this, not by the algorithm.

### Step 5 — Classify the OT estate and choose a gate for each class

From `scenarios/deployment/iot-and-embedded.md` Step 2: four device classes, and a gate for each. Firmware signing is usually the tractable part, because the signing key is yours even when the device is not.

### Step 6 — Use the government machinery that already exists

EO 14412 Sec. 5 requires Sector Risk Management Agencies to work with CISA to help critical infrastructure owners and operators build migration plans, and Sec. 6 requires shared procurement and joint training. If you are a UK or EU operator the same machinery exists locally in a different form. Use it: the plan template is already written.

## 5. What this does not cover

- **Quantum key distribution.** For a critical infrastructure operator it looks attractive and is the wrong first move: it solves a link problem, not the software and device problem that is actually the bulk of the work.
- **Migrating control systems that cannot be updated.** Gate them, with a review date, and spend the effort on the supervisory network and the data centres instead.

## 6. The trap and what to watch

- **National sector guidance.** It is arriving faster than the EU dates, and it is the document your regulator will hold you to.
- **Your equipment vendors.** Long-lifecycle vendors publish PQ roadmaps slowly and quietly. Ask directly, in writing, and get the answer in the contract.
- **Your interoperability obligations.** If you are required to interoperate with other operators in your sector, their timeline is your timeline, and it may be faster than yours.

## 7. The measurement

- **Edge hybrid adoption**, from platform telemetry, per property.
- **OT estate classified**, as a percentage of devices with a class, a gate, and a review date. Target 100%.
- **Systems whose confidentiality requirement outlives their crypto-agility.** This is the real exposure number and it is usually much smaller than the device count.
