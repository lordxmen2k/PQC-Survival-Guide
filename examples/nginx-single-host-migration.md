# Worked example — the nginx migration, end to end

## 1. The starting position

One Ubuntu VM, nginx as the only web server, a single domain, a valid certificate from a public CA, and a Linux administrator who has never heard of post-quantum cryptography. The target state is that the site negotiates a hybrid post-quantum key exchange with every modern browser, without an outage and without a purchase.

## 2. The artefact — the state before

    $ nginx -V 2>&1 | grep -i openssl
    configure arguments: --with-http_ssl_module --with-http_v2_module --with-http_realip_module --with-threads --with-http_gzip_static_module --with-http_stub_status_module --with-http_ssl_module --with-openssl=/usr

    $ openssl version
    OpenSSL 3.0.16 11 Feb 2025 (Library: OpenSSL 3.0.16)

    $ grep -rn 'ssl_ecdh_curve\|ssl_protocols' /etc/nginx/
    /etc/nginx/sites-available/default:    ssl_protocols TLSv1.2 TLSv1.3;

    $ openssl s_client -connect example.test:443 </dev/null 2>/dev/null | grep 'Negotiated TLS1.3 group'
    Negotiated TLS1.3 group: X25519

Read that last line carefully. The group is X25519 — classical. The site is negotiating a key exchange that a future quantum computer could break.

## 3. The steps

### Step 1 — Decide whether the library is new enough

The OpenSSL version is **3.0.16**. Stop here.

### Step 2 — Upgrade the library

    $ sudo apt-get update && sudo apt-get install --only-upgrade libssl-dev openssl
    $ openssl version
    OpenSSL 3.5.4 30 Sep 2025 (Library: OpenSSL 3.5.4)

### Step 3 — Rebuild nginx against it

    $ sudo apt-get install --only-upgrade nginx
    $ nginx -V 2>&1 | grep -i openssl
    configure arguments: --with-http_ssl_module ... --with-openssl=/usr

    $ nginx -t
    nginx: the configuration file /etc/nginx/nginx.conf syntax is ok

> **Note — do not skip this and do not try to work around it.** OpenSSL 3.0 does not recognise `X25519MLKEM768`. If you put that name in the nginx configuration with 3.0 still linked, **the server will refuse to start** and you will have an outage to explain. If you put it in an `openssl.cnf` `Groups` line instead, the setting is **silently ignored** — no error, no warning, and none of the groups you listed applied. Both failure modes are avoided by checking the version first, which is why this is Step 1.

### Step 4 — Set the group list

In the server block for the site:

    ssl_protocols TLSv1.3;
    ssl_ecdh_curve X25519MLKEM768:X25519;

### Step 5 — Test and reload

    $ sudo nginx -t
    nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
    $ sudo systemctl reload nginx
    $ systemctl is-active nginx
    active

### Step 6 — Prove it

    $ openssl s_client -groups X25519MLKEM768 -connect example.test:443 </dev/null 2>/dev/null | grep 'Negotiated TLS1.3 group'
    Negotiated TLS1.3 group: X25519MLKEM768

    $ openssl s_client -connect example.test:443 </dev/null 2>/dev/null | grep 'Negotiated TLS1.3 group'
    Negotiated TLS1.3 group: X25519MLKEM768

The second command has no `-groups` flag at all, which is how a real browser connects. The result is the same, because OpenSSL 3.5 puts the hybrid group first in its default list. That is what makes this change invisible to your users.

### Step 7 — Check the client side

    $ openssl list -tls1_3 -tls-groups | grep MLKEM
    X25519MLKEM768    X25519 + ML-KEM-768
    SecP256r1MLKEM768  SecP256r1 + ML-KEM-768
    SecP384r1MLKEM1024 SecP384r1 + ML-KEM-1024
    X448MLKEM1024     X448 + ML-KEM-1024

### Step 8 — Check the certificate, and write down what you find

    $ openssl s_client -connect example.test:443 </dev/null 2>/dev/null \
        | openssl x509 -noout -text | grep -E 'Signature Algorithm|Public Key Algorithm'
    Signature Algorithm: sha256WithRSAEncryption
    Public Key Algorithm: rsaEncryption

**The certificate is still RSA.** This is expected and it is the point at which most people stop thinking. You now have post-quantum key agreement protecting the channel, and classical authentication protecting the identity. The second half of the problem is `certificate-chain-root-first-migration.md`.

## 4. The verification

The check that matters, and the one to put in monitoring:

    $ openssl s_client -connect example.test:443 </dev/null 2>/dev/null \
        | grep -q 'X25519MLKEM768' && echo 'hybrid confirmed'
    hybrid confirmed

Run it from a second host on a schedule. A server that is restarted onto an older image, or whose configuration is replaced by a deployment tool, will silently revert to X25519.

## 5. What this does not prove

- **That your certificate is post-quantum.** It is not, and it cannot be until a public CA issues browser-trusted post-quantum certificates, which has no date.
- **That your other services are protected.** A web server talking to a database, a queue or a payment API over classical TLS is still classical.
- **That your data is protected at rest.** Nothing here touches it.

## 6. What breaks, and how to undo it

| Symptom | Cause | Fix |
|---|---|---|
| nginx refuses to start | The linked OpenSSL is older than 3.5 and does not know the group name | Relink nginx against OpenSSL 3.5 |
| Negotiation still shows X25519 | The group is set but the server library is older than 3.5 | Check `nginx -V` output |
| Negotiation shows X25519 with no `-groups` flag | An explicit `ssl_ecdh_curve` elsewhere omits the hybrid group | Remove or correct that line |
| Connection fails for old clients only | The classical fallback was removed | Restore `X25519` as the second group |

To undo everything: remove the `ssl_ecdh_curve` line, run `nginx -t`, reload. Nothing else was changed.
