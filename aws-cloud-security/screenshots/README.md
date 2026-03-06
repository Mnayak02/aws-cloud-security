# Screenshots Guide

Add screenshots as you complete each phase. These make the repo look professional and prove you actually did the work.

## Suggested Screenshots

| Filename | What to capture |
|---|---|
| `01-vpc-subnets.png` | VPC console showing public + private subnets |
| `02-security-groups.png` | Security group inbound rules for web and app servers |
| `03-ec2-instances.png` | EC2 console showing both instances — note private subnet has no public IP |
| `04-iam-access-analyzer.png` | IAM Access Analyzer showing findings (before resolving) |
| `05-iam-access-analyzer-resolved.png` | Access Analyzer after resolving findings |
| `06-cloudtrail-events.png` | CloudTrail event history showing real API calls |
| `07-cloudwatch-alarms.png` | CloudWatch showing all 6 alarms in OK state |
| `08-alarm-triggered.png` | An alarm in ALARM state after testing |
| `09-s3-audit-output.png` | Terminal output from audit-s3-buckets.py |
| `10-config-compliance.png` | AWS Config showing compliant resources |

## Tips

- Blur or redact your AWS Account ID (12-digit number) before uploading screenshots
- Use browser zoom to make the relevant parts of the console clearly readable
- The most impressive screenshot is CloudWatch showing an alarm firing — do the root account test and capture it
