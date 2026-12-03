# Scenario 2 — Containers, Kubernetes and the service mesh

## 1. What this is, in ordinary words

When your services talk to each other, they can be encrypted. Modern Kubernetes clusters often already negotiate the new kind of encryption between the machines that run the cluster itself — which means part of the work is already done and nobody noticed. The parts that are not done are the connections between your own services, and the certificates that identify them.

## 2. Why it matters to you

Internal traffic is where your most sensitive data moves. Service-to-service calls carry customer records, credentials and tokens. If an attacker records them today, the keys protecting them may not survive to the decade you need them to.

## 3. Where the state of play is

| Layer | PQ status, late 2026 | What you do |
|---|---|---|
| Kubernetes control plane — API server, kubelet, controllers | **v1.33 and later negotiate X25519MLKEM768 by default** | Check your version |
| Your `kubectl` session | Hybrid if the API server is v1.33+ | Nothing |
| Tenant custom-domain ingress (Envoy or nginx) | KEM: yes on Envoy with config, or by OpenSSL 3.5 default on nginx. **Signatures: classical** | Move the ingress controller |
| Service mesh mTLS | **Typically not** | This is the hard part |
| Ingress controller | **`ingress-nginx` is retired**; best-effort maintenance ended | **Move to Envoy Gateway** |
| cert-manager | ML-DSA design in progress: `privateKey: algorithm: MLDSA`, size 65 (44, 65 or 87); needs an API server built with **Go 1.27 or later**; behind the existing `ExperimentalCertificateSigningRequestControllers` gate | Plan the upgrade |
| etcd, database and secret encryption at rest | Classical | The real work |

Sources: kubernetes.io release notes for v1.33; bex.co Kubernetes PQ posts; cert-manager design document 20261007.mldsa-private-keys.md; redhat.com OpenShift PQ road map.

## 4. The steps

### Step 1 — Establish your starting position

    kubectl version --output=yaml | grep serverVersion
    kubectl get pods -n kube-system -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.containers[*].image}{"\n"}{end}'

Write down three things: the server version, whether your cluster is vanilla Kubernetes or a distribution, and which ingress controller you run. Everything after this depends on the answers.

### Step 2 — Check the control plane

If the server version is **1.33 or later**, your control plane already negotiates `X25519MLKEM768` on every TLS connection it makes. Nothing to configure. Confirm from a client:

    kubectl get --raw /version

and, from a machine that can reach the API server directly,

    openssl s_client -groups X25519MLKEM768 -connect your-api-server:6443

If the server version is **1.32 or earlier**, plan a cluster upgrade as part of this programme. The control plane is the cheapest part of the migration; do not leave it.

### Step 3 — Decide your ingress controller, and move if you are on ingress-nginx

The `ingress-nginx` project is retired and best-effort maintenance has ended. This is not a preference — staying on it is not a plan.

**Default: migrate to Envoy Gateway.** It is the supported path, it uses `ecdh_curves` natively, and it is where the Kubernetes project points.

If you cannot move in this quarter, the interim steps are:

1. Keep your current nginx-based ingress and apply Scenario 1 to it — that requires nginx linked against OpenSSL 3.5, and `ssl_ecdh_curve X25519MLKEM768:X25519;`.
2. Put Envoy Gateway in front of it for the ingress path while the migration proceeds.

### Step 4 — Configure the group list in Envoy

In your Envoy TLS context:

    typed_config:
      common_tls_context:
        tls_params:
          tls_cipher_suites: [TLS_AES_256_GCM_SHA384]
          ecdh_curves: [X25519MLKEM768, X25519]

Reload and verify:

    kubectl -n envoy-gateway-system rollout restart deploy/envoy-gateway
    kubectl -n envoy-gateway-system rollout status deploy/envoy-gateway

Then prove the negotiation:

    openssl s_client -groups X25519MLKEM768 -connect your-ingress-host:443

### Step 5 — Turn on hybrid in the mesh, mesh by mesh

Do this in one mesh at a time, starting with the least critical.

For an Istio mesh, set the mesh-wide traffic policy:

    apiVersion: security.istio.io/v1
    kind: PeerAuthentication
    metadata:
      name: default
      namespace: istio-system
    spec:
      mtls:
        mode: STRICT
    ---
    apiVersion: networking.istio.io/v1alpha3
    kind: DestinationRule
    metadata:
      name: default
      namespace: istio-system
    spec:
      trafficPolicy:
        tls:
          mode: MUTUAL

Whether the mesh then negotiates a hybrid group depends on the sidecar image. Check it directly:

    kubectl exec -n <namespace> <pod> -c istio-proxy -- \
      curl -s -o /dev/null -w '%{ssl_verify_result} %{http_version}\n' https://<other-service>

For a definitive answer, capture the handshake from outside the mesh:

    openssl s_client -groups X25519MLKEM768 -connect <service>.<namespace>.svc:443

### Step 6 — Plan the certificate work, but do not start it yet

cert-manager's ML-DSA support needs an API server built with Go 1.27 or later and sits behind the `ExperimentalCertificateSigningRequestControllers` feature gate. Enabling a feature gate in production to get PQ signatures is not a trade worth making this quarter.

Instead, do this now:

1. Confirm your API server build has Go 1.27 or later. If not, put it on the upgrade plan.
2. Read the cert-manager ML-DSA design document and decide whether to enable the gate in a non-production cluster first.
3. **Do the public certificates by hand where you can.** For a service with a public hostname, the certificate is still classical because no public CA issues browser-trusted PQ certificates yet (see `research/04_certificate_wall.md`). Key agreement does not depend on it. Do the key agreement now and the signature when the CA can.

### Step 7 — Deal with the systems layer, which nobody else will do for you

In order, and this is where the remaining classical cryptography lives:

1. **etcd.** Kubernetes encrypts secrets in etcd at rest using a provider you configure. Confirm which provider is in use and whether it is quantum-resistant: `kubectl -n kube-system get cm kube-apiserver-etcd-client-certificate` is not the relevant object; look at the apiserver's `--encryption-provider-config` flag value.
2. **Secret encryption at rest.** If you use the Kubernetes secrets encryption feature, the same question applies to its provider configuration.
3. **Database encryption at rest.** Almost always classical. Managed by the database provider, not by you — see `platform/aws.md`, `platform/azure.md` and `platform/google-cloud.md` for what each provider supports at the data-store layer.
4. **Image and artefact signing.** Sigstore and the SLSA framework sign build artefacts. Keyless signing uses an ephemeral certificate tied to an OIDC identity; whether the signing key is quantum-resistant is a separate question from whether the transport is.

### Step 8 — If you run RHEL or OpenShift, use crypto-policy rather than configuration

On OpenShift **4.22 or later**, ML-KEM (FIPS 203) ships by default — a capable client negotiating a 4.22 cluster gets `X25519MLKEM768` automatically, with no configuration. TLS 1.3 has been available across the full OpenShift control plane since 4.19.

- On **RHEL 10.2 or later**, the `DEFAULT` crypto-policy profile enables it automatically.
- On **RHEL 9.8 or later**, set the crypto-policy profile explicitly.

Check what you are on:

    crypto-policies policy-check

> **Note — a misconfigured crypto-policy is invisible.** An `openssl.cnf` `Groups` line that names a group your OpenSSL does not recognise is **silently ignored** — no error, no warning, and none of the groups you listed are applied. You can believe you are protected and not be. `crypto-policies policy-check` is the only reliable way to know what your system will actually negotiate.

## 5. What this does not cover

- **Certificates.** Still classical throughout. See `examples/certificate-chain-root-first-migration.md`.
- **Your application code.** The mesh protects the transport between services; it does not change what your services encrypt at rest or how they sign things.
- **Databases you operate yourself** rather than as a managed service.
- **Anything running outside the cluster.** CI runners, laptops and the jump host are all classical.

## 6. The trap, in the order you meet it

1. **Believing the control plane covers the mesh.** The API server negotiates hybrid; the sidecars usually do not. This is the single most common false report of progress.
2. **The retired ingress controller.** Staying on `ingress-nginx` is not a plan.
3. **Enabling a feature gate in production** to get PQ signatures. The certificate work will wait; the key agreement work will not.
4. **The silent crypto-policy ignore.** Covered in Step 8.

## 7. The measurement

- **Control plane:** `openssl s_client -groups X25519MLKEM768` against the API server.
- **Ingress:** the same check against your ingress hostname, from outside the cluster.
- **Mesh:** the same check against a service's cluster DNS name, from a pod outside the mesh namespace.
- **Fleet-wide:** take the API server's own audit and request logs, and the ingress controller's access logs, and count what proportion of connections negotiated a hybrid group. On Google Cloud, load balancer PQ key exchange is on by default for frontend connections and appears in the LB logs; on AWS, ALB and NLB access logs carry the negotiated group; on Azure, Application Gateway and Front Door access logs carry it too.
- **Kubernetes exposes the negotiated group as `tlsInfo.negotiatedProtocol` and the cipher suite in the API server audit log** — check your audit policy actually records request and response bodies for the relevant verb, because the default audit policy does not.
