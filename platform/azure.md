# Microsoft and Azure

## 1. What is already on by default

- **Windows Server 2025 and Windows 11 24H2/25H2** — ML-KEM and ML-DSA available in the Windows cryptography APIs, CNG and SymCrypt, since November 2025.
- **.NET 10** — ML-KEM, ML-DSA and SLH-DSA in System.Security.Cryptography.
- **OpenShift 4.22** — ML-KEM (FIPS 203) by default; a capable client negotiates X25519MLKEM768 with no configuration.

## 2. What is opt-in, and what is off by default

| Item | Status | Default |
|---|---|---|
| Schannel hybrid key exchange | GA, July 2026 (KB5089573 Windows 11, KB5099536 Windows Server 2025) | **Disabled.** Enable via Group Policy, MDM, or the TLS PowerShell cmdlets |
| ASP.NET / Kestrel hybrid TLS 1.3 | GA on Windows Server 2025 | On when the platform supports it |
| .NET 10 HttpClient hybrid | Windows Server 2025, or Linux with SymCrypt-OpenSSL 1.9.0 or later | On |
| Azure Application Gateway | X25519MLKEM768 since 2025 | **Opt-in**, via `TlsPolicy-PQC-Preview` |
| Azure Front Door | Hybrid TLS 1.3, documented November 2026 | Configure |
| Azure Key Vault ML-KEM and ML-DSA key types | Rolling out through 2026 and 2027 | **Some tier and region combinations only** |
| Azure Key Vault Managed HSM, PQC key types | **Not native.** PQC operations require external HSMs via BYOK | — |
| Azure Key Vault Premium, PQ-resistant AES key wrapping | Public Preview | Opt-in |

**Microsoft's Quantum Safe Program timeline was accelerated from 2033 to 2029 on 30 June 2026.** That is the most aggressive published commitment of the three major providers.

## 3. What is still classical

- **Azure SQL and Microsoft SQL Server endpoints.** SymCrypt has the post-quantum algorithms; Schannel does not. Anything terminating inside Azure SQL is classical.
- **Azure Key Vault Managed HSM.** No native post-quantum key types.
- **Any service that has not been individually enabled.** The rollout varies by service and the defaults are not uniform.

## 4. How you measure it

Application Gateway and Front Door access logs carry the negotiated key exchange group. Enable the field in the access log schema, then aggregate it.

**Front Door versus Application Gateway.** Front Door is the global edge: content delivery, global HTTP load balancing, TLS termination, acceleration, and WAF, across scale units, clusters and stamps. Application Gateway is regional: HTTP and HTTPS load balancing for VMs, containers and other resources in the same scale unit. A multi-region estate has both, and they are configured separately. Check both.

## 5. The trap

**Schannel ships the hybrid groups disabled.** You will install the July 2026 update, enable TLS 1.3, and still be negotiating classical, because the groups are off by default and need Group Policy or MDM. And unlike nginx with an old OpenSSL, this fails silently.

Second trap: **Managed HSM cannot hold post-quantum key types natively.** If your design assumes Key Vault as a hardware root of trust for post-quantum keys, you need the BYOK path to an external HSM instead, and you need to design for that now rather than discover it when you try to create a key.

## 6. Where to look next

- techcommunity.microsoft.com — the Post Quantum Crypto tech blog, including the Front Door announcement and the Key Vault Premium preview.
- learn.microsoft.com/azure/frontdoor/front-door-faq — the Front Door scope and configuration reference.
- The Windows release notes for KB5089573 and KB5099536 — the exact group policy names and cmdlets.
