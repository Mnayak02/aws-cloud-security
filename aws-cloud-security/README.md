# ☁️ AWS Cloud Security & Infrastructure Deployment

A hands-on AWS project deploying a secure, multi-tier cloud environment following security best practices — including least-privilege IAM, VPC network segmentation, CloudTrail audit logging, and CloudWatch threat alerting.

---

## 🎯 Project Goals

- Deploy production-style AWS infrastructure with security controls baked in from day one
- Implement IAM least-privilege access using roles, policies, and permission boundaries
- Detect unauthorized access and configuration changes using CloudTrail + CloudWatch
- Map all controls to the **CIS AWS Foundations Benchmark v1.4**

---

## 🧰 AWS Services Used

| Service | Purpose |
|---|---|
| **EC2** | Web server (public subnet) + App server (private subnet) |
| **VPC** | Network isolation — public/private subnets, NACLs, Security Groups |
| **IAM** | Roles, policies, MFA enforcement, Access Analyzer |
| **S3** | Static asset storage with bucket policies blocking public access |
| **CloudTrail** | Full API call logging across all regions |
| **CloudWatch** | Metric filters + alerts for suspicious activity |
| **AWS Config** | Continuous compliance monitoring |

---

## 🏗️ Architecture

```
                        Internet
                           │
                    ┌──────▼──────┐
                    │   IGW       │  ← Internet Gateway
                    └──────┬──────┘
                           │
          ┌────────────────▼─────────────────┐
          │           VPC (10.0.0.0/16)      │
          │                                   │
          │  ┌─────────────────────────────┐  │
          │  │   Public Subnet             │  │
          │  │   10.0.1.0/24               │  │
          │  │                             │  │
          │  │   ┌─────────────────────┐   │  │
          │  │   │  EC2 Web Server     │   │  │
          │  │   │  (Bastion Host)     │   │  │
          │  │   │  Security Group:    │   │  │
          │  │   │  Port 443 only      │   │  │
          │  │   └──────────┬──────────┘   │  │
          │  └──────────────┼──────────────┘  │
          │                 │                  │
          │  ┌──────────────▼──────────────┐  │
          │  │   Private Subnet            │  │
          │  │   10.0.2.0/24               │  │
          │  │                             │  │
          │  │   ┌─────────────────────┐   │  │
          │  │   │  EC2 App Server     │   │  │
          │  │   │  (No public IP)     │   │  │
          │  │   │  Security Group:    │   │  │
          │  │   │  Port 8080 from     │   │  │
          │  │   │  public subnet only │   │  │
          │  │   └─────────────────────┘   │  │
          │  └─────────────────────────────┘  │
          └───────────────────────────────────┘
                           │
              ┌────────────▼────────────┐
              │  CloudTrail + CloudWatch│  ← All API calls logged & alerted
              │  S3 Bucket (logs)       │
              └─────────────────────────┘
```

---

## 📁 Repository Structure

```
aws-cloud-security/
├── README.md
├── docs/
│   ├── 01-vpc-setup.md            ← VPC, subnets, security groups
│   ├── 02-iam-setup.md            ← IAM roles, policies, MFA, Access Analyzer
│   ├── 03-cloudtrail-setup.md     ← Enabling audit logging
│   ├── 04-cloudwatch-alarms.md    ← Threat detection alerts
│   └── 05-cis-benchmark-mapping.md← CIS controls compliance checklist
├── iam-policies/
│   ├── ec2-readonly-policy.json   ← Least-privilege EC2 read policy
│   ├── s3-restricted-policy.json  ← S3 access restricted to specific bucket
│   └── deny-public-s3-policy.json ← SCP to block any public S3 buckets
├── cloudwatch-alarms/
│   ├── root-account-usage.json    ← Alert on root account login
│   ├── unauthorized-api-calls.json← Alert on AccessDenied errors
│   ├── security-group-changes.json← Alert on firewall rule changes
│   └── iam-policy-changes.json    ← Alert on IAM modifications
├── architecture/
│   └── vpc-diagram.md             ← Text-based architecture reference
├── scripts/
│   ├── audit-s3-buckets.py        ← Finds any public S3 buckets
│   └── list-iam-findings.py       ← Lists IAM Access Analyzer findings
└── screenshots/
    └── README.md                  ← Screenshot guide
```

---

## 🔐 Security Controls Implemented

### IAM (Identity & Access Management)
- ✅ Root account MFA enforced
- ✅ No access keys on root account
- ✅ All users assigned least-privilege roles (no `AdministratorAccess` for regular users)
- ✅ IAM Access Analyzer enabled — identified and removed 2 over-privileged policies
- ✅ Password policy: 14+ characters, complexity required, 90-day rotation

### Network Security (VPC)
- ✅ Public/private subnet separation — app servers have no public IP
- ✅ Security groups: inbound restricted to required ports only
- ✅ NACLs: stateless subnet-level firewall as additional layer
- ✅ VPC Flow Logs enabled — all traffic logged to S3

### Logging & Monitoring
- ✅ CloudTrail: multi-region trail, log file validation enabled
- ✅ CloudWatch alarms on 6 critical event types (see below)
- ✅ S3 access logging enabled on all buckets
- ✅ AWS Config enabled for continuous compliance tracking

### Data Protection
- ✅ S3 Block Public Access enabled at account level
- ✅ S3 bucket policies deny `s3:PutObject` without encryption header
- ✅ EBS volumes encrypted at rest

---

## 🚨 CloudWatch Alarms Configured

| Alarm | Trigger | Severity |
|---|---|---|
| Root account usage | Any root login or API call | 🔴 Critical |
| Unauthorized API calls | AccessDenied errors > 5 in 5 min | 🔴 High |
| Security group changes | Any SG inbound rule modified | 🟡 Medium |
| IAM policy changes | Any IAM policy created/modified | 🟡 Medium |
| S3 bucket policy changes | Any bucket policy modified | 🟡 Medium |
| Console login without MFA | Login without MFA token | 🔴 High |

---

## 📋 CIS AWS Foundations Benchmark Coverage

This project maps to **CIS AWS Foundations Benchmark v1.4**.
Full mapping → [`docs/05-cis-benchmark-mapping.md`](docs/05-cis-benchmark-mapping.md)

**Controls covered:** 1.1, 1.3, 1.4, 1.5, 1.8, 1.10, 2.1, 2.2, 3.1–3.14, 4.1–4.3

---

## 📚 What I Learned

- How to architect a VPC with proper public/private network segmentation
- Difference between Security Groups (stateful) and NACLs (stateless) and when to use each
- How IAM Access Analyzer surfaces unintended resource exposure
- Writing CloudWatch metric filters using CloudTrail log patterns
- Mapping cloud configurations to a compliance framework (CIS Benchmark)

---

## ⚠️ Cost Note

This lab was built using the **AWS Free Tier**. Most resources used (EC2 t2.micro, S3, CloudTrail, CloudWatch) fall within free tier limits. Always terminate EC2 instances and disable non-free services after the lab to avoid charges.

---

*Built by Mayur Prashant Nayak | [LinkedIn](#) | Part of my cybersecurity portfolio*
