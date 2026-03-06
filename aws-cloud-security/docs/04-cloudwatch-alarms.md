# Phase 4 — CloudWatch Alarms: Threat Detection

CloudWatch reads the CloudTrail logs (via the Log Group created in Phase 3) and fires alerts when specific patterns are detected.

The pattern: **CloudTrail logs → CloudWatch Log Group → Metric Filter → Alarm → SNS → Email**

---

## Step 1 — Create an SNS Topic for Alerts

All alarms will send notifications to this topic (your email).

1. **SNS → Topics → Create topic**
2. Type: **Standard**
3. Name: `lab-security-alerts`
4. Create topic
5. **Subscriptions → Create subscription**
   - Protocol: **Email**
   - Endpoint: your email address
6. Check your email → confirm the subscription

---

## Step 2 — Create Metric Filters + Alarms

For each alarm below, the process is the same:
1. **CloudWatch → Log groups → lab-cloudtrail-logs**
2. **Metric filters tab → Create metric filter**
3. Enter the filter pattern
4. Create metric → then create alarm on that metric

The JSON files in [`cloudwatch-alarms/`](../cloudwatch-alarms/) contain the filter patterns and alarm configs.

---

### Alarm 1 — Root Account Usage 🔴 Critical

**What it detects:** Any time the root account logs in or makes an API call.
Root should never be used for day-to-day activity.

**Filter pattern:**
```
{ $.userIdentity.type = "Root" && $.userIdentity.invokedBy NOT EXISTS && $.eventType != "AwsServiceEvent" }
```

**Alarm settings:**
- Threshold: >= 1 occurrence
- Period: 60 seconds
- Action: notify `lab-security-alerts` SNS topic

---

### Alarm 2 — Unauthorized API Calls 🔴 High

**What it detects:** AccessDenied or UnauthorizedOperation errors — could indicate a compromised credential probing for access.

**Filter pattern:**
```
{ ($.errorCode = "AccessDenied") || ($.errorCode = "UnauthorizedOperation") }
```

**Alarm settings:**
- Threshold: >= 5 occurrences in 5 minutes
- Period: 300 seconds

---

### Alarm 3 — Console Login Without MFA 🔴 High

**What it detects:** A user logged into the AWS console without using MFA.

**Filter pattern:**
```
{ $.eventName = "ConsoleLogin" && $.additionalEventData.MFAUsed != "Yes" }
```

**Alarm settings:**
- Threshold: >= 1 occurrence
- Period: 60 seconds

---

### Alarm 4 — Security Group Changes 🟡 Medium

**What it detects:** Any modification to security group rules — could indicate an attacker opening a backdoor port.

**Filter pattern:**
```
{ ($.eventName = "AuthorizeSecurityGroupIngress") || ($.eventName = "AuthorizeSecurityGroupEgress") || ($.eventName = "RevokeSecurityGroupIngress") || ($.eventName = "RevokeSecurityGroupEgress") || ($.eventName = "CreateSecurityGroup") || ($.eventName = "DeleteSecurityGroup") }
```

---

### Alarm 5 — IAM Policy Changes 🟡 Medium

**What it detects:** Creation or modification of IAM policies — a common attacker technique to escalate privileges.

**Filter pattern:**
```
{ ($.eventName = "DeleteGroupPolicy") || ($.eventName = "DeleteRolePolicy") || ($.eventName = "DeleteUserPolicy") || ($.eventName = "PutGroupPolicy") || ($.eventName = "PutRolePolicy") || ($.eventName = "PutUserPolicy") || ($.eventName = "CreatePolicy") || ($.eventName = "DeletePolicy") || ($.eventName = "CreatePolicyVersion") || ($.eventName = "DeletePolicyVersion") || ($.eventName = "SetDefaultPolicyVersion") }
```

---

### Alarm 6 — S3 Bucket Policy Changes 🟡 Medium

**What it detects:** Modification of S3 bucket policies — could expose data publicly.

**Filter pattern:**
```
{ ($.eventSource = "s3.amazonaws.com") && (($.eventName = "PutBucketAcl") || ($.eventName = "PutBucketPolicy") || ($.eventName = "PutBucketCors") || ($.eventName = "DeleteBucketPolicy")) }
```

---

## Step 3 — Test the Alarms

**Test root account alarm:**
1. Log out of your IAM user
2. Log in as root
3. Wait 2–3 minutes
4. Check your email — the alert should arrive
5. Log back in as your IAM user immediately

**Test unauthorized API calls:**
```bash
# Run from AWS CLI — this will intentionally fail with AccessDenied
aws s3 ls s3://some-bucket-you-dont-have-access-to
```

Run this 5+ times and the alarm should trigger.

---

## ✅ Phase 4 Complete

Six security alarms are now monitoring your AWS account in real time. Any suspicious activity triggers an email alert within minutes.

→ Continue to [Phase 5 — CIS Benchmark Mapping](05-cis-benchmark-mapping.md)
