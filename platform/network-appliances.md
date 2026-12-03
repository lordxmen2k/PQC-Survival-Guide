# Network and security appliances

The network layer shipped first, because IPsec was the easiest place to add a hybrid key exchange and the least disruptive. This sheet is the one to consult before you plan an appliance upgrade.

## Who has shipped

| Vendor | Product and version | Status |
|---|---|---|
| Fortinet | FortiOS 7.6 (July 2025), FortiOS 8.0, FortiWeb 8.0.3 | Production ML-KEM IKEv2 |
| Palo Alto Networks | PAN-OS 11.2 and 12.1 Orion (August 2025) | GA, shipping all three NIST PQC standards |
| Check Point | Gaia R82 | GA, production ML-KEM IKEv2 |
| Cisco | ASA 9.19 | Transitional GA |
| Cisco | Secure Firewall FTD 10.5, ASA 9.25 | GA targeted late 2026; ML-DSA following in 2027 |
| Cisco | 8000 Series secure routers | 2026 |
| Akamai | Edge | Hybrid PQC X25519MLKEM768 GA end to end since August 2026; on by default client-to-edge and Akamai-to-Akamai |

Also shipping: NetApp, Ciena, Juniper, IBM NIM, Citrix NetScaler, Zscaler, A10, Progress, Kemp, Tufin, Venafi, F5, NetBrain, Nokia, Ericsson.

Sources: ww.t.com WAN PQ research; jaredwatkins.com networking PQ survey; pqprobe.com scorecard Q2 and Q3 2026; MITRE PQC capability development report.

## The enabling detail that matters most

The MITRE PQC capability development report found post-quantum **key establishment in general release in five of the six categories where it applies** — web browsers, web servers, VPN and network encryption, PKI and certificate authority management, and cloud service connectivity — and **signatures in only two**.

That is the shape of the whole migration in one sentence: key exchange is a network-layer problem and it is largely solved; signatures are a PKI problem and they are not.

## The one interoperability hazard

The algorithm-specific draft for ML-KEM in IKEv2, `draft-ietf-ipsecme-ikev2-mlkem`, **has not yet been published as an RFC**. Current vendor implementations therefore use **pre-RFC algorithm identifiers**.

The consequence: two vendors can both claim production ML-KEM IKEv2 support and still fail to negotiate with each other. There is no configuration that fixes this; there is only testing the actual tunnel between the actual peers. The survey's finding was that this is the single most important open item in the network layer.

## The measurement

Capture the negotiation rather than trusting the feature matrix. On most platforms, enabling IKEv2 debug shows the key exchange payload listing the groups offered and the group agreed:

    debug ike packet

A hybrid tunnel shows a group list containing the hybrid identifier. A tunnel that comes up but shows only the classical group means the peer could not offer the hybrid one, and the negotiation is invisible without the capture.

## The scorecard caveat

The PQprobe Q3 2026 assessment scanned eleven products whose vendor material claims deployed post-quantum key exchange, and found nine negotiate ML-KEM by default on every host scanned. Every post-quantum negotiation in that cohort was X25519MLKEM768. A vendor feature matrix and a deployed default are different claims, and only the second one protects you.
