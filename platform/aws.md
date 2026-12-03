# Amazon Web Services

## 1. What is already on by default

- **Amazon CloudFront** negotiates hybrid ML-KEM on viewer connections, across all existing security policies, with no configuration. Live since September 2025.
- **Amazon IAM** implements hybrid ML-KEM.

## 2. What is opt-in

- **Application Load Balancer** and **Network Load Balancer** — PQ TLS listener policies, added November 2025. Apply the policy to the listener, for new and existing resources.
- **AWS KMS**, **AWS Certificate Manager**, **AWS Secrets Manager**, **AWS Payment Cryptography** — hybrid ML-KEM on the non-FIPS API endpoints, since April 2025. These are transparent on the server side, but **your client SDK must also offer the hybrid group**.
- **Amazon S3** — regional endpoints, S3 Tables, Express One Zone, S3 Vectors and PrivateLink, since November 2026.
- **Client-side workloads** — Secrets Manager Agent (Workload Credentials Provider) 2.0.0 and later, Lambda Extension v19 and later, and CSI Driver 2.0.0 and later, since April 2026.

## 3. What is still classical

| Hop | Status |
|---|---|
| CloudFront to origin | **No ML-KEM listed** |
| API Gateway to backend | **Egress is TLS 1.2 only** |
| CloudHSM | ML-DSA is **Preview** |
| Any service-to-service call inside your VPC | Classical unless you terminate at a load balancer with a PQ policy |
| Certificate signatures | Classical for public certificates |

## 4. How you measure it

CloudTrail records the negotiated key exchange in the `tlsDetails.keyExchange` field of the event. Filter it:

    aws cloudtrail lookup-events \
      --lookup-attributes AttributeKey=EventName,AttributeValue=ApiCall \
      --start-time 2026-12-01T00:00:00Z --end-time 2026-12-08T00:00:00Z \
      --query 'Events[].tlsDetails.keyExchange' | sort | uniq -c

Success: the counts are dominated by `X25519MLKEM768` and show `X25519` as a minority.

AWS publishes a service-by-service readiness table on its own post-quantum cryptography page, classifying each service **Transparent** or **Opt-in**. Use that classification to fill your own risk register.

## 5. The trap

**The API Gateway egress hop.** It is TLS 1.2 only. A client that negotiated a hybrid group with the gateway believes its traffic is protected by ML-KEM, and the backend connection is not post-quantum at all. There is no configuration that fixes this today; the workaround is to put an ALB with a PQ policy between the gateway and the backend.

Secondary trap: the KMS, ACM and Secrets Manager transparency is conditional on the client. A service that calls KMS with an old SDK will negotiate classical.

## 6. Where to look next

- aws.amazon.com/security/post-quantum-cryptography — the service status page.
- aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality — the readiness table.
- The AWS-LC project documentation — the FIPS 140-3-validated ML-KEM implementation underneath.
