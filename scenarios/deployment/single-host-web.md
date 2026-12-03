# Scenario 1 — One web server (nginx on a Linux VM)

## 1. What this is, in ordinary words

Your website's server and a visitor's browser agree on a secret key before they exchange any data. That agreement used to be done with one mathematical trick. It can now be done with two tricks at once — the old one and a new one — so the connection survives even if the new one turns out to be flawed. Turning that on is a configuration change to the web server, not a new project.

## 2. Why it matters to you

If you ignore it, the data you serve and the data you collect can be recorded today and decrypted years from now, by whoever cracks the old key exchange first. Nothing else on this page protects against that.

## 3. Where the state of play is

- nginx does not implement TLS itself. It uses whatever TLS library it was compiled against, and OpenSSL 3.5 is the first release that understands the hybrid groups.
- OpenSSL 3.5 added native support for ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205), and changed its default TLS group list to prefer hybrid groups, with X25519MLKEM768 and X25519 as the default key shares.
- The hybrid group was standardised as RFC 10024 in August 2026.
- Browsers negotiate it by default: Chrome and Edge from version 131, Firefox and Safari too.

Sources: docs.nginx.com enable post-quantum cryptography; OpenSSL 3.5 release notes; owasp.org TLS cheat sheet; postquantum.report nginx guide.

## 4. The steps

### Step 1 — Find out which TLS library you have

    nginx -V 2>&1 | grep -i openssl
    openssl version

Success looks like `OpenSSL 3.5.x` or later. If it says 3.0, stop and go to Step 2.

### Step 2 — If you have OpenSSL 3.0 or older, upgrade first

Do not skip this. OpenSSL 3.0 does not recognise the group name `X25519MLKEM768` at all.

> **Note — before you run any of the above, read this.** Step 2 has two different failure modes and only one of them tells you something went wrong. With nginx, naming a group that your OpenSSL does not recognise makes **the server refuse to start** — you will notice immediately. In an `openssl.cnf` file, the same mistake is **silently ignored**: no error, no warning, and none of the groups you listed are applied. You will believe you are protected and you will not be. That is why the version check comes first and the group list second.

Upgrade path, in order of preference:

1. Install OpenSSL 3.5 or later from your distribution's repository, then rebuild nginx against it. On Debian and Ubuntu: `apt install libssl-dev` after adding the distribution's current stable OpenSSL, then `nginx -V` to confirm the new library.
2. If your distribution ships only OpenSSL 3.0, use a distribution that ships 3.5, or link nginx against a self-built OpenSSL 3.5 in `/usr/local`. Rebuilding nginx is required — the group is a property of the library it is linked against, not of a configuration file.
3. Do not attempt to work around this by writing the group name into `openssl.cnf`. It will be ignored silently.

### Step 3 — Check what your configuration already does

    grep -rn ssl_ecdh_curve /etc/nginx/
    grep -rn ssl_protocols /etc/nginx/

Write down what you find. You need both answers before you change anything.

### Step 4 — Allow TLS 1.3

In your server block:

    ssl_protocols TLSv1.3;

nginx includes TLSv1.3 in its default `ssl_protocols` value alongside TLSv1.2. Post-quantum key exchange requires TLS 1.3; TLS 1.2 has no equivalent.

### Step 5 — Set the group list explicitly

    ssl_ecdh_curve X25519MLKEM768:X25519;

Keep `X25519` second so that clients which cannot do ML-KEM still connect. Leaving the setting on the OpenSSL default is acceptable only if the configuration contains no `ssl_ecdh_curve` line at all — in that case OpenSSL 3.5 puts X25519MLKEM768 first by itself.

### Step 6 — Reload and check you have not broken anything

    nginx -t
    systemctl reload nginx

Success: `nginx -t` reports syntax is OK and the reload completes without dropping connections. If `nginx -t` fails with an unknown group name, you are on OpenSSL 3.0 — go back to Step 2.

### Step 7 — Prove the hybrid group is actually being negotiated

    openssl s_client -groups X25519MLKEM768 -connect yourhost.example:443

Success looks like:

    Negotiated TLS1.3 group: X25519MLKEM768

Compare with a plain connection, which should report the classical group:

    Negotiated TLS1.3 group: X25519

### Step 8 — Check what the four available groups are

    openssl list -tls1_3 -tls-groups
    openssl list -kem-algorithms

OpenSSL 3.5 ships four hybrid groups: `X25519MLKEM768` (X25519 plus ML-KEM-768), `SecP256r1MLKEM768` (P-256 plus ML-KEM-768), `SecP384r1MLKEM1024` (P-384 plus ML-KEM-1024) and `X448MLKEM1024` (X448 plus ML-KEM-1024).

## 5. What this does not cover

- **Your certificate.** Key agreement is now quantum-resistant; authentication is not. If your certificate is signed with RSA or ECDSA, an attacker who breaks the certificate algorithm can still impersonate you. See `examples/certificate-chain-root-first-migration.md`.
- **Your origin.** If a CDN or load balancer sits in front of this server, the connection between them is a separate configuration. See `scenarios/deployment/multi-vpc-multicloud.md`.
- **Your application's own cryptography.** Data at rest, internal APIs and anything hand-rolled in your code are unaffected by this change.
- **Revocation and certificate lifetime.** You are now reissuing certificates far more often. See the CA/Browser Forum schedule in `references/deadline-table.md`.

## 6. The trap, in the order you meet it

1. **The OpenSSL 3.0 refusal to start.** Already covered above. It is loud, which is a mercy.
2. **The silent `openssl.cnf` ignore.** Covered above. It is quiet, which is not.
3. **Share ordering.** OpenSSL, BoringSSL and rustls support the hybrid group but send the ordinary X25519 share first, so if the server has to reject it to retry in the hybrid group the client pays an extra round trip. Setting the hybrid group first in `ssl_ecdh_curve` avoids the retry.
4. **Certificate size.** If you later move to ML-DSA certificates the chain grows dramatically. See `research/04_certificate_wall.md`.

## 7. The measurement

For one host, the `openssl s_client` check in Step 7 is the measurement. For a fleet, you need telemetry from the terminator, not from the origin — see `platform/aws.md` for CloudTrail's `tlsDetails.keyExchange` field and `platform/cloudflare.md` for Cloudflare's `ClientTLSKeyExchangeGroup` field in Logpush.
