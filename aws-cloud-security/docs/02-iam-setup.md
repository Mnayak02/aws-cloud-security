# Phase 2 — IAM Setup: Least-Privilege Access

---

## IAM Security Principles Used

1. **Least privilege** — grant only the permissions needed, nothing more
2. **No root account for daily use** — root is locked away with MFA
3. **Roles over users** — EC2 instances use IAM roles, not hardcoded credentials
4. **Access Analyzer** — continuously scan for unintended external access

---

## Step 1 — Secure the Root Account

The root account has unlimited AWS access. It must be locked down immediately.

1. Log into AWS as root → click your name (top right) → **Security credentials**
2. **Enable MFA:**
   - Click **Assign MFA device**
   - Choose **Authenticator app** (Google Authenticator or Authy)
   - Scan the QR code → enter two consecutive codes → click **Add MFA**
3. **Delete or deactivate root access keys:**
   - Under "Access keys" — if any exist, click **Delete**
   - Root should NEVER have programmatic access keys
4. From now on: use an IAM admin user for all daily tasks, not root

---

## Step 2 — Create an IAM Admin User

1. **IAM → Users → Create user**
2. Name: `mayur-admin`
3. Check **"Provide user access to the AWS Management Console"**
4. Set a strong password
5. **Permissions:** Attach policy `AdministratorAccess` directly
6. Also enable MFA for this user (repeat Step 1 process)

---

## Step 3 — Create Least-Privilege Roles for EC2

EC2 instances should use IAM **roles** — never paste access keys into a server.

### Read-Only EC2 Role (for web server)
1. **IAM → Roles → Create role**
2. Trusted entity: **AWS service → EC2**
3. Attach policy: use the custom policy in [`iam-policies/ec2-readonly-policy.json`](../iam-policies/ec2-readonly-policy.json)
4. Name: `lab-role-ec2-readonly`

### Attach role to EC2 instance:
1. **EC2 → Instances → select lab-web-server**
2. **Actions → Security → Modify IAM role**
3. Select `lab-role-ec2-readonly` → Save

---

## Step 4 — Set Account Password Policy

1. **IAM → Account settings → Edit password policy**
2. Configure:
   - Minimum length: **14 characters**
   - Require uppercase: ✅
   - Require lowercase: ✅
   - Require numbers: ✅
   - Require symbols: ✅
   - Password expiration: **90 days**
   - Prevent password reuse: **last 5 passwords**
3. Save changes

---

## Step 5 — Enable IAM Access Analyzer

Access Analyzer continuously monitors your account and flags any resources (S3 buckets, IAM roles, etc.) that are accessible from outside your account.

1. **IAM → Access Analyzer → Create analyzer**
2. Name: `lab-access-analyzer`
3. Zone of trust: **Current account**
4. Create

**Review findings:**
- Go to **Access Analyzer → Findings**
- Any finding here means something in your account is accessible externally
- For this lab: resolve each finding by tightening the policy or confirming it's intentional (archive it)

**Findings I resolved in this lab:**
- S3 bucket had a permissive bucket policy — restricted to specific IAM role only
- EC2 role had `s3:*` — scoped down to specific bucket ARN

---

## Step 6 — Block Public S3 Access at Account Level

1. **S3 → Block Public Access settings for this account**
2. Click **Edit** → check ALL four boxes:
   - Block all public ACLs
   - Ignore public ACLs
   - Block all public bucket policies
   - Restrict public bucket policies
3. Save → confirm

This is a single setting that overrides any accidentally permissive bucket — a critical safeguard.

---

## ✅ Phase 2 Complete

IAM is locked down: root secured with MFA, users have least-privilege roles, Access Analyzer is monitoring for drift, and S3 public access is blocked account-wide.

→ Continue to [Phase 3 — CloudTrail Setup](03-cloudtrail-setup.md)
