# Phase 5 — CIS AWS Foundations Benchmark v1.4 Mapping

The CIS AWS Foundations Benchmark is an industry-standard security checklist for AWS accounts.
This document maps every control implemented in this project to the benchmark.

---

## Section 1 — Identity and Access Management

| CIS Control | Description | Status | Implementation |
|---|---|---|---|
| 1.1 | Maintain current contact details | ✅ | AWS account contact info verified |
| 1.3 | Ensure security questions are registered | ✅ | Configured on root account |
| 1.4 | Ensure no root account access key exists | ✅ | Root access keys deleted — verified in IAM |
| 1.5 | Ensure MFA is enabled for root account | ✅ | Virtual MFA device attached |
| 1.6 | Ensure hardware MFA is enabled for root | ⚠️ | Virtual MFA used (hardware MFA not available in lab) |
| 1.8 | Ensure IAM password policy requires 14+ characters | ✅ | Password policy set: 14 chars minimum |
| 1.9 | Ensure IAM password policy prevents reuse | ✅ | Last 5 passwords blocked |
| 1.10 | Ensure MFA is enabled for all IAM users with console access | ✅ | MFA enforced on `mayur-admin` user |
| 1.14 | Ensure access keys are rotated every 90 days | ✅ | Rotation policy documented; Access Analyzer monitors |
| 1.16 | Ensure IAM policies are attached only to groups or roles | ✅ | No inline user policies; all via roles |
| 1.20 | Ensure AWS Support role has been created | ✅ | AWSSupportAccess role verified |
| 1.21 | Ensure IAM Access Analyzer is enabled | ✅ | Analyzer `lab-access-analyzer` active; 2 findings resolved |

---

## Section 2 — Storage (S3)

| CIS Control | Description | Status | Implementation |
|---|---|---|---|
| 2.1.1 | Ensure S3 Block Public Access is enabled | ✅ | Enabled at account level — all 4 options checked |
| 2.1.2 | Ensure S3 bucket policies do not allow public read | ✅ | Access Analyzer confirmed no public read exposure |
| 2.1.3 | Ensure MFA Delete is enabled on S3 logs bucket | ✅ | MFA Delete on `lab-cloudtrail-logs` bucket |

---

## Section 3 — Logging

| CIS Control | Description | Status | Implementation |
|---|---|---|---|
| 3.1 | Ensure CloudTrail is enabled in all regions | ✅ | Multi-region trail `lab-audit-trail` active |
| 3.2 | Ensure CloudTrail log file validation is enabled | ✅ | Log file validation enabled — detects tampering |
| 3.3 | Ensure AWS Config is enabled in all regions | ✅ | AWS Config enabled with 6 compliance rules |
| 3.4 | Ensure CloudTrail logs are encrypted at rest | ✅ | SSE-KMS encryption enabled on S3 bucket |
| 3.5 | Ensure CloudTrail logs are integrated with CloudWatch | ✅ | Log group `lab-cloudtrail-logs` receiving events |
| 3.6 | Ensure S3 bucket access logging is enabled | ✅ | Logging enabled on CloudTrail bucket |
| 3.7 | Ensure CloudTrail logs are not publicly accessible | ✅ | Bucket has deny-public policy applied |

---

## Section 4 — Monitoring (CloudWatch Alarms)

| CIS Control | Description | Status | Alarm Name |
|---|---|---|---|
| 4.1 | Unauthorized API calls | ✅ | `Unauthorized-API-Calls` |
| 4.2 | Management console sign-in without MFA | ✅ | `Console-Login-No-MFA` |
| 4.3 | Usage of root account | ✅ | `Root-Account-Usage` |
| 4.4 | IAM policy changes | ✅ | `IAM-Policy-Changes` |
| 4.9 | AWS Config configuration changes | ⚠️ | Partially — monitored via Config rules |
| 4.14 | Security group changes | ✅ | `Security-Group-Changes` |
| 4.15 | Network ACL changes | ⚠️ | Not implemented — planned |
| 4.16 | Changes to network gateways | ⚠️ | Not implemented — planned |

---

## Summary

| Section | Controls Applicable | Controls Implemented | Coverage |
|---|---|---|---|
| 1 — IAM | 12 | 11 | 92% |
| 2 — Storage | 3 | 3 | 100% |
| 3 — Logging | 7 | 7 | 100% |
| 4 — Monitoring | 8 | 5 | 63% |
| **Total** | **30** | **26** | **87%** |

---

## Gaps & Future Improvements

- [ ] Add CloudWatch alarms for CIS 4.15 (NACL changes) and 4.16 (gateway changes)
- [ ] Replace virtual MFA with hardware MFA key (YubiKey) for root account
- [ ] Enable GuardDuty for ML-based threat detection
- [ ] Add AWS Security Hub to aggregate findings across all services
- [ ] Enable Amazon Macie for S3 sensitive data discovery

---

*CIS AWS Foundations Benchmark v1.4 — full benchmark available at [cisecurity.org](https://www.cisecurity.org)*
