# Scenario 4 — Branch and remote access

## 1. What this is, in ordinary words

The connections that let your staff and your branches reach your applications. These are the connections most often handled by a box you bought from a vendor, and the box decides the cryptography.

## 2. Why it matters to you

Remote access carries credentials. A recorded VPN session carries the session that unlocks everything else. If the box at the edge of your network still negotiates classical key exchange, everything past it is only as protected as the box.

## 3. Where the state of play is

The appliance vendors shipped first, because IPsec was the easiest place to add a hybrid key exchange and the least disruptive.

- **Fortinet** — FortiOS 7.6 (July 2025), GA. FortiOS 8.0 and FortiWeb 8.0.3 extend the lead. Production ML-KEM IKEv2 support.
- **Palo Alto Networks** — PAN-OS 11.2 and 12.1 Orion (August 2025), GA, shipping all three NIST PQC standards.
- **Check Point** — Gaia R82, GA, with production ML-KEM IKEv2 support.
- **Cisco** — ASA 9.19 transitional GA. Secure Firewall FTD 10.5 and ASA 9.25 targeted for GA in late 2026, with ML-DSA following in 2027.

> **Note — the interoperability problem nobody has fixed.** The algorithm-specific draft for ML-KEM in IKEv2, `draft-ietf-ipsecme-ikev2-mlkem`, **has not yet been published as an RFC**. Current vendor implementations therefore use **pre-RFC algorithm identifiers**. Two vendors can both claim ML-KEM support and still fail to negotiate with each other. Test the actual tunnel between your actual peers, not the vendor's feature matrix.

Sources: ww.t.com WAN PQ research; jaredwatkins.com networking PQ survey; pqprobe.com scorecard Q2 and Q3 2026.

## 4. The steps

### Step 1 — List the tunnels that matter

Every remote-access and site-to-site tunnel, with: the platform and version, the peer, whether it is IKEv1 or IKEv2, and what data crosses it.

    show version | include Version

Vendor-specific, but the four questions are the same everywhere.

### Step 2 — Confirm the software is new enough

Use the vendor matrix in `references/vendor-index.md`. The rule of thumb from the survey work: Fortinet, Palo Alto and Check Point are shipping production ML-KEM IKEv2 today; Cisco is on a dated plan with late 2026 GA for FTD 10.5 and ASA 9.25 and 2027 for ML-DSA.

### Step 3 — Upgrade, do not reconfigure

On every platform in scope, the hybrid key exchange is enabled by upgrading the software, not by writing a policy. There is no configuration switch; the platform negotiates the hybrid group automatically once it understands it.

### Step 4 — Test the tunnel against a known peer

Do not assume. On a lab pair, capture the negotiation:

    # on the initiating side, with IKEv2 debug enabled
    debug ike packet

Success: the IKE_SA_INIT exchange carries a key exchange payload listing the hybrid group, and the tunnel comes up. Failure: the tunnel comes up but the negotiation shows only the classical group — the peer is too old, or the identifiers do not match.

### Step 5 — For remote user access, check the client side too

Remote access is only as good as the client. The good news is that the clients are ahead: major browsers, Apple, and the major VPN clients have shipped hybrid support, and OpenSSH 10.0 shipped `sntrup761x25519-sha512` for hybrid SSH key exchange.

### Step 6 — Check the SD-WAN overlay separately

If you run an SD-WAN fabric, the fabric's own control and data plane are a second estate inside your estate. Fortinet, Cisco 8000 Series secure routers, and Palo Alto all have 2026 product milestones here.

### Step 7 — Record the peer matrix

For every external peer, write down their software version and whether the tunnel negotiates hybrid today. When their vendor ships the RFC-aligned identifiers, you will know exactly who to chase.

## 5. What this does not cover

- **Certificate-based IPsec authentication**, which is separate from key exchange and has the same root-first problem as everything else.
- **Third-party tunnels you do not operate**, including some managed SD-WAN services. These need a contractual conversation.
- **Site-to-site tunnels that terminate at a cloud provider's VPN service**, covered in the platform sheets.

## 6. The trap

**Upgrading one side only.** A tunnel negotiates the intersection of what both ends support. If you upgrade and the peer does not, you get a classical tunnel with no error message. The negotiation is invisible unless you capture it.

## 7. The measurement

Per tunnel, capture the negotiated key exchange group from the IKE debug output and store it with the tunnel inventory. Target: 100% of IKEv2 tunnels negotiating a hybrid group, and every peer with an IKEv1 tunnel recorded as a migration item.
