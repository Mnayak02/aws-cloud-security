# Phase 3 — CloudTrail: Audit Logging

CloudTrail records every API call made in your AWS account — who did what, when, and from where. It's the foundation of any AWS security monitoring setup.

---

## Step 1 — Create a Multi-Region Trail

A single-region trail misses activity in other regions. Always use multi-region.

1. **CloudTrail → Trails → Create trail**
2. Settings:
   - Trail name: `lab-audit-trail`
   - Storage location: **Create new S3 bucket**
   - Bucket name: `lab-cloudtrail-logs-[your-account-id]` (must be globally unique)
   - Log file SSE-KMS encryption: **Enabled** (create a new KMS key)
   - Log file validation: **Enabled** ← detects if logs are tampered with
   - SNS notification: optional
   - CloudWatch Logs: **Enabled** → create new log group `lab-cloudtrail-logs`
3. On the next page:
   - Management events: **Read and Write**
   - Data events: enable for S3 (select your lab bucket)
4. Create trail

---

## Step 2 — Verify Trail is Working

1. Perform any action in AWS console (e.g., go to EC2, click anything)
2. Wait 5–15 minutes
3. **CloudTrail → Event history**
4. You should see recent events listed with full details: user, time, source IP, API call

**Sample event to look for:**
```json
{
  "eventTime": "2024-06-15T14:23:11Z",
  "eventSource": "ec2.amazonaws.com",
  "eventName": "DescribeInstances",
  "sourceIPAddress": "203.0.113.45",
  "userAgent": "aws-cli/2.0",
  "userIdentity": {
    "type": "IAMUser",
    "userName": "mayur-admin"
  }
}
```

---

## Step 3 — Protect the CloudTrail S3 Bucket

The logs bucket itself must be locked down — an attacker who can delete logs can cover their tracks.

Apply the bucket policy in [`iam-policies/deny-public-s3-policy.json`](../iam-policies/deny-public-s3-policy.json) and also:

1. **S3 → lab-cloudtrail-logs bucket → Permissions**
2. Enable **MFA Delete** (prevents log deletion without MFA)
3. Enable **Object Lock** in compliance mode (prevents any deletion for set retention period)
4. Enable **Versioning** (retains previous versions of log files)

---

## Step 4 — Enable AWS Config

AWS Config tracks configuration changes over time and flags non-compliant resources.

1. **AWS Config → Get started**
2. Settings:
   - Record all resources: **Yes**
   - S3 bucket: use same `lab-cloudtrail-logs` bucket (different prefix)
3. **Add rules** — these check compliance automatically:
   - `root-account-mfa-enabled`
   - `iam-password-policy`
   - `s3-bucket-public-read-prohibited`
   - `s3-bucket-public-write-prohibited`
   - `ec2-security-group-attached-to-eni`
   - `cloudtrail-enabled`
4. Click **Confirm**

AWS Config will immediately evaluate your account and show compliant/non-compliant resources.

---

## ✅ Phase 3 Complete

Every API call in the account is now logged, tamper-proof, and stored securely. CloudWatch can now use these logs to trigger alerts.

→ Continue to [Phase 4 — CloudWatch Alarms](04-cloudwatch-alarms.md)
