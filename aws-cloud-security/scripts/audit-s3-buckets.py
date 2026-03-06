"""
audit-s3-buckets.py

Scans all S3 buckets in your AWS account and flags any that have
public access enabled or missing encryption.

Usage:
    pip install boto3
    aws configure  (set your credentials first)
    python audit-s3-buckets.py

Requirements:
    - AWS credentials configured (aws configure)
    - IAM permissions: s3:ListAllMyBuckets, s3:GetBucketAcl,
      s3:GetBucketPublicAccessBlock, s3:GetBucketEncryption
"""

import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

def check_public_access_block(bucket_name):
    """Returns True if all public access is blocked."""
    try:
        resp = s3.get_bucket_public_access_block(Bucket=bucket_name)
        config = resp["PublicAccessBlockConfiguration"]
        return all([
            config.get("BlockPublicAcls", False),
            config.get("IgnorePublicAcls", False),
            config.get("BlockPublicPolicy", False),
            config.get("RestrictPublicBuckets", False),
        ])
    except ClientError as e:
        if e.response["Error"]["Code"] == "NoSuchPublicAccessBlockConfiguration":
            return False
        raise

def check_encryption(bucket_name):
    """Returns the encryption type or 'NOT ENCRYPTED'."""
    try:
        resp = s3.get_bucket_encryption(Bucket=bucket_name)
        rules = resp["ServerSideEncryptionConfiguration"]["Rules"]
        algo = rules[0]["ApplyServerSideEncryptionByDefault"]["SSEAlgorithm"]
        return algo  # 'AES256' or 'aws:kms'
    except ClientError as e:
        if e.response["Error"]["Code"] == "ServerSideEncryptionConfigurationNotFoundError":
            return "NOT ENCRYPTED"
        raise

def check_versioning(bucket_name):
    """Returns versioning status."""
    resp = s3.get_bucket_versioning(Bucket=bucket_name)
    return resp.get("Status", "Disabled")

def audit_buckets():
    print("=" * 70)
    print("S3 BUCKET SECURITY AUDIT")
    print("=" * 70)

    buckets = s3.list_buckets()["Buckets"]
    print(f"\nFound {len(buckets)} bucket(s)\n")

    issues_found = 0

    for bucket in buckets:
        name = bucket["Name"]
        print(f"Bucket: {name}")
        print("-" * 50)

        # Check public access block
        public_blocked = check_public_access_block(name)
        status = "✅ BLOCKED" if public_blocked else "❌ PUBLIC ACCESS NOT FULLY BLOCKED"
        print(f"  Public Access Block:  {status}")
        if not public_blocked:
            issues_found += 1

        # Check encryption
        encryption = check_encryption(name)
        enc_status = f"✅ {encryption}" if encryption != "NOT ENCRYPTED" else "❌ NOT ENCRYPTED"
        print(f"  Encryption:           {enc_status}")
        if encryption == "NOT ENCRYPTED":
            issues_found += 1

        # Check versioning
        versioning = check_versioning(name)
        ver_status = f"✅ {versioning}" if versioning == "Enabled" else f"⚠️  {versioning}"
        print(f"  Versioning:           {ver_status}")

        print()

    print("=" * 70)
    print(f"AUDIT COMPLETE — {issues_found} issue(s) found across {len(buckets)} bucket(s)")
    if issues_found == 0:
        print("✅ All buckets pass security checks.")
    else:
        print("❌ Fix the issues above to harden your S3 configuration.")
    print("=" * 70)

if __name__ == "__main__":
    audit_buckets()
