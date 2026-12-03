# 05 — The vendor map

Working notes. The full argument is in `RESEARCH_BASE.md` section 6. The index by region is in `references/vendor-index.md`.

## Filed by the job, not by size

A published seven-part taxonomy (Elisity, 1 November 2026) is the right frame, because that is how an enterprise buys.

1. **Cryptographic discovery and inventory (CBOM)** — finds where quantum-vulnerable algorithms, keys and certificates are used; records them as a CBOM. *Does not change any cryptography.* Stage: discover, prioritise, verify.
2. **PQC libraries, IP and HSMs** — implements ML-KEM, ML-DSA and SLH-DSA in software, silicon and key-protection hardware. *Does not find where old crypto lives, and does not deploy itself into your applications.* Stage: migrate.
3. **PKI and certificates** — private CA, public CA, certificate lifecycle management, signature migration.
4. **Quantum-safe network and VPN** — TLS terminators, IPsec, SD-WAN, VPN concentrators, load balancers, CDNs.
5. **PQC gateways for legacy systems** — shims and proxies that insert PQ without touching the application.
6. **Compensating controls for systems that cannot migrate** — re-encryption, data-access governance, physical and procedural controls.
7. **Quantum key distribution** — the physical layer; adjacent, not a substitute for PQC.

## Big tier

**Cloud and managed platforms.** AWS, Microsoft, Google Cloud, Oracle, Cloudflare, Akamai (hybrid PQC X25519MLKEM768 GA end to end since August 2026, on by default client-to-edge and Akamai-to-Akamai), Fastly, NetScaler, IBM, Alibaba Cloud, Tencent, Huawei.

**Certificate authorities and registrars.** Let's Encrypt, DigiCert, GlobalSign, Sectigo, GoDaddy, Network Solutions, Entrust, Certum, Buypass, Actalis, SSL.com, ZeroSSL, SwissSign, Gandi and OVHcloud (France), Infomaniak (Switzerland), dogado (Germany), SpaceTec (Germany), Namecheap.

**Hardware security and secure elements.** Thales (CipherTrust Manager, HSMs; also the vendor behind OCI's external-vault integration), Entrust nShield, IBM, SafeNet and Luna, Utimaco (Germany), Crypto4A (France and Ottawa, QxHSM), Crypto AG (Germany, under Unisec), HSM.net, Asecur.io, Kloch, SafeLogic, SEALSQ (Switzerland and Spain — PQ secure microcontrollers and Root of Trust; Quantum Highway Network across the US and Europe, 24 November 2026), NXP (Netherlands — EdgeLock and PQ secure elements), Infineon (Germany — PQ-enabled TPMs, SLE 97), STMicroelectronics (France and Italy — PQ secure elements), Renesas (Japan).

**Network and security appliances.** Fortinet (FortiOS 7.6.1 GA; FortiOS 8.0 and FortiWeb 8.0.3), Palo Alto Networks (PAN-OS 11.2 and 12.1 Orion GA, August 2025, all three NIST PQC standards), Check Point (Gaia R82 GA), Cisco (ASA 9.19 transitional GA; Secure Firewall FTD 10.5 and ASA 9.25 GA targeted late 2026, ML-DSA in 2027; 8000 Series secure routers 2026), NetApp, Ciena, Juniper, IBM NIM, Citrix NetScaler, Zscaler, A10, Progress, Kemp, Tufin, Venafi, F5, NetBrain, Nokia, Ericsson.

## Medium tier

**Advisory and systems integration.** Deloitte (Quantum Cyber Readiness — cryptography inventory and analysis, PQC implementation and transition, governance), Accenture, Capgemini, IBM Consulting (Quantum Safe portfolio, Explorer discovery tooling; frequently ranked the overall market leader), TCS, PwC, KPMG, EY, NTT DATA, Atos through Eviden (Atos sold Qaptiva to the French State with Bull Advanced Computing in March 2026; its remaining quantum exposure is PQC through Eviden), Thales, ST Engineering, Fujitsu, NEC, Hitachi, Toshiba, Kyndryl, Presight, Sopra Steria, Reply.

**Discovery and CBOM tooling.** IBM (Explorer), Keyfactor (Command), SandboxAQ, ISARA (Advance for inventory, monitoring and risk scoring, integrating with CMDBs, cloud KMS and databases; Radiate for quantum-safe migration), CryptoNext, AppViewX, Entrust, Elisity, Mondoo (PQC Readiness policy and PQC Asset Inventory query pack — TLS on host listening ports, weak versions, static RSA key exchange, ML-KEM hybrid and certificate algorithms, SSH PQ key exchange, and nginx, Apache, HAProxy and PostgreSQL TLS settings on Linux), Panaseer, SafeGuard Cyber, Q.security (AI-native cryptographic governance and remediation platform), Venafi, Cisco, Palo Alto, Netwitness, Origo, SAFELOGIC.

## Small but prominent

Each solved one specific hard problem, which is why each gets a page rather than a mention.

- **PQShield** (Oxford, UK, 2018 spin-out) — PQC libraries and silicon; NIST-compliant in software and hardware.
- **OQTAC** (Oxford Quantum Tunneling, UK) — compact PQC for constrained environments.
- **CryptoNext** (France) — PQC libraries and migration tools; among the first to offer a PQC-ready VPN; backed by Auriga Cyber Ventures since 2022.
- **Crypto4A** (Ottawa and France) — quantum-safe HSMs (QxHSM) on a FIPS post-quantum path.
- **SafeLogic** (France and Greece) — quantum-safe silicon; secure elements placed inside Indian payment and transit architecture in a Swiss-led deal, August 2026.
- **Cosmian** (Paris) — post-quantum and confidential-computing cryptography including the Covercrypt ETSI path.
- **Quintessence Labs** (UK) — Photonic Quantum Safe, a network-attached cryptographic platform for data centres.
- **SEALSQ** (Switzerland and Spain) — PQ secure microcontrollers and Root of Trust.
- **WISeKey** (Switzerland) — quantum-safe components and the exKYBER engine.
- **ISARA** (Waterloo, Canada) — ISARA Advance and ISARA Radiate.
- **Utimaco** (Germany), **Kudelski Security** (Switzerland), **Kloch** (HSM), **IDEMIA** (France), **Entro Security**.
- **Singapore** — Netrust; Aires Applied Technology (symmetric and wave encryption with PQ integrated); Arishti CyberTech (Pune, MessageMe quantum-safe messaging); Automatski (Bengaluru).
- **India** — JISA Softech, pQCee, QNu Labs, Quantum XChange.
- **Middle East** — Falqon Systems (leading a EUR 7.5 million European QKD project, December 2026); VentureOne (EQKD with the UAE Cyber Security Council).
- **Africa** — Cassava Technologies (South Africa), whose subsidiary Liquid C2 launched quantum-safe networking on 17 November 2026 and which with US-based Graphiant will deploy PQ across African markets beginning with South African enterprises in the first half of 2027; Alumo (South Africa, HSMs); PayAttention (Egypt).
- **Israel** — a state-backed consortium spanning nine companies and six universities, stood up to build quantum-safe network technology across the full communications stack, August 2026.

## Certificate lifecycle management, compared

A 2 December 2026 review compared DigiCert Trust Lifecycle Manager (furthest along on private PQ certificates), Keyfactor Command (discovery and ML-DSA enrollment paths) and Sectigo Certificate Manager (ACME, SCEP, EST automation, experimental private PQC), with the note that **experimental support is never presented as production-ready**.

## Market size — analyst forecasts, not authoritative

Two different measures, which must not be averaged:

- PQC migration **services** market: USD 586.0 million (2025), USD 858.7 million (2026), projected USD 7.85 billion by 2036 at 24.8% CAGR.
- Wider PQC market: USD 0.60 billion (2026) to USD 3.80 billion (2031) at 44.5% CAGR.
- A further report names the leading players as NXP, Thales, AWS, IDEMIA, Palo Alto Networks, ST Engineering, DigiCert, Kloch, Patero, Post-Quantum, PQShield, Entrust, IBM, QNu Labs, Utimaco, JISA Softech, pQCee and Quantum XChange.

Sources: elisity.com; entangledfuture.com; quantumvantage.com; marketsandmarkets.com; globenewswire.com PQC migration services report; cyberkendra.com.
