# Scenario 5 — IoT and embedded estates

## 1. What this is, in ordinary words

Devices that were designed, certified and shipped years ago, are deployed in places you cannot easily reach, and will be deployed for years yet. They cannot be upgraded, and they use the cryptography they were built with.

## 2. Why it matters to you

These devices are the hard case, and they are also the case where the deadline is longest, because a device with a ten-year design life will be in service for ten years after the algorithms it uses are unusable.

## 3. Where the state of play is

- The IETF's draft-ietf-uta-pqc-app is explicit that SLH-DSA and ML-DSA signatures are considerably larger than Ed25519 or ECDSA-P256, "posing challenges for constrained environments (e.g. IoT)".
- The status-based hash-based schemes exist for exactly this reason: LMS and XMSS are in the CNSA 2.0 suite precisely for firmware signing, where a signature must be fast and the key small.
- CNSA 2.0 stages this explicitly: software and firmware signing go exclusively CNSA 2.0 by 2030, before web and cloud, which run to 2033.

Sources: draft-ietf-uta-pqc-app; NSA CNSA 2.0 FAQ v2.2.

## 4. The steps

### Step 1 — Find the estate

Devices are not usually in the cryptographic inventory, which is why they are missed. Two places to look: the firmware signing pipeline that produced their images, and the network segment they sit on.

### Step 2 — Establish the constraint for each device class

| Device class | Realistic limit | What is possible |
|---|---|---|
| General-purpose Linux appliance you can update | None | Full migration, in the order of the other scenarios |
| MCU with flash and a bootloader you control | Often | Firmware signing can move to LMS or XMSS; the protocol may not |
| Constrained sensor, fixed firmware | Severe | Often nothing. Compensating control only |
| Device whose vendor will never ship PQ | None | Compensating control only, and a contractual conversation with your customers |

### Step 3 — Fix the firmware signing first

This is the one part that is often tractable, because the signing key is usually yours even when the device is not. CNSA 2.0 requires ML-DSA-87 for firmware and software signing, with LMS and XMSS as the stateful alternatives.

### Step 4 — Work out what each device's data lifetime actually is

A temperature sensor's data may need to stay confidential for two years. A meter reading that determines a customer's bill may need to survive a dispute for seven. A device that reports a state change to a safety system may need no confidentiality at all, only integrity. Sorting devices by data lifetime is what tells you which ones actually matter.

### Step 5 — Apply the gates

For everything that cannot move:

1. **A PQ gateway** if the device talks to a network you control.
2. **Re-encryption** for the data at rest, if you hold it.
3. **Data-access governance** for the data in transit that you cannot protect cryptographically.
4. **A signed risk acceptance** with a review date, for anything else.

### Step 6 — Use the procurement lever

If you buy devices, write the requirement now: post-quantum key agreement support, or a stated end-of-life date for the classical implementation. EO 14412 Sec. 6 requires federal procurement to coordinate shared procurement of PQC tools, and the same pressure reaches commercial suppliers through the federal acquisition rules and through EU and UK procurement.

## 5. What this does not cover

- Post-quantum secure elements in hardware, beyond naming the vendors in `references/vendor-index.md`. This is a hardware design question and belongs elsewhere.
- **Quantum key distribution**, which is a separate technology with a separate cost and a separate trust model. It is not a substitute for PQC in this context.
- Specific device families. The answer is in the vendor's roadmap, and the vendor's roadmap is the source.

## 6. The trap

> **Note — before you classify anything, check what the device can actually do.** A device that cannot be updated cannot be migrated, and a programme that discovers this in year two has lost two years. Ask the vendor, in writing, three questions: does the device support post-quantum key agreement, can the firmware signing key be replaced, and what is the end-of-life date. A vendor answer without a date is not an answer, and the date goes in the inventory.

**Assuming the device will be replaced anyway.** It might be replaced in five years, or in fifteen, or never. Do the data-lifetime calculation for each class. If the device outlives the confidentiality requirement, it is a gate, not a project.

## 7. The measurement

Count devices by class, and for each class record: the algorithm used, the data lifetime, the gate applied, and the review date. The number that matters is the count of devices whose confidentiality requirement outlives their crypto-agility — that is the real exposure and it is usually smaller than the estate.
