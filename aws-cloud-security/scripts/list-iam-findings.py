"""
list-iam-findings.py

Lists all active IAM Access Analyzer findings in your AWS account.
Findings indicate resources that are accessible from outside your account —
these should be reviewed and either remediated or archived.

Usage:
    pip install boto3
    aws configure
    python list-iam-findings.py

Requirements:
    - IAM Access Analyzer must be enabled (see docs/02-iam-setup.md)
    - IAM permissions: access-analyzer:ListAnalyzers, access-analyzer:ListFindings
"""

import boto3
import json
from datetime import datetime

def list_findings():
    client = boto3.client("accessanalyzer", region_name="us-east-1")

    print("=" * 70)
    print("IAM ACCESS ANALYZER — ACTIVE FINDINGS")
    print(f"Run time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)

    # Get all analyzers
    analyzers = client.list_analyzers()["analyzers"]
    if not analyzers:
        print("\n⚠️  No analyzers found. Enable IAM Access Analyzer first.")
        print("    See: docs/02-iam-setup.md — Step 5")
        return

    for analyzer in analyzers:
        analyzer_arn = analyzer["arn"]
        print(f"\nAnalyzer: {analyzer['name']}")
        print(f"Status:   {analyzer['status']}")
        print(f"ARN:      {analyzer_arn}\n")

        # Get active findings
        paginator = client.get_paginator("list_findings")
        pages = paginator.paginate(
            analyzerArn=analyzer_arn,
            filter={"status": {"eq": ["ACTIVE"]}}
        )

        findings = []
        for page in pages:
            findings.extend(page["findings"])

        if not findings:
            print("  ✅ No active findings — no external access detected.")
            continue

        print(f"  ❌ {len(findings)} active finding(s) require review:\n")

        for i, finding in enumerate(findings, 1):
            print(f"  Finding #{i}")
            print(f"    ID:           {finding['id']}")
            print(f"    Resource:     {finding.get('resource', 'N/A')}")
            print(f"    Resource Type:{finding.get('resourceType', 'N/A')}")
            print(f"    Created:      {finding.get('createdAt', 'N/A')}")

            # Show who has access
            principal = finding.get("principal", {})
            if principal:
                print(f"    External Access From: {json.dumps(principal, indent=6)}")

            # Show what actions are allowed
            actions = finding.get("action", [])
            if actions:
                print(f"    Allowed Actions: {', '.join(actions[:5])}")
                if len(actions) > 5:
                    print(f"                     ... and {len(actions)-5} more")

            print(f"    → Remediation: Review this resource and restrict access,")
            print(f"      or archive this finding if external access is intentional.")
            print()

    print("=" * 70)
    print("RECOMMENDATION: Resolve all active findings before deploying to production.")
    print("=" * 70)

if __name__ == "__main__":
    list_findings()
