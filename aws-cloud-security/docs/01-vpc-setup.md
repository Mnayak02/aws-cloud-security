# Phase 1 — VPC Setup & Network Segmentation

---

## Why VPC Segmentation Matters

Putting everything in one flat network means a compromised web server has direct access to your database. A properly segmented VPC ensures:
- Public subnet: only resources that NEED internet access
- Private subnet: databases, app servers — no direct internet route
- Security groups: instance-level firewall
- NACLs: subnet-level firewall (stateless, extra layer)

---

## Step 1 — Create the VPC

1. Go to **AWS Console → VPC → Create VPC**
2. Select **"VPC and more"** (creates subnets automatically)
3. Settings:
   - Name: `lab-vpc`
   - IPv4 CIDR: `10.0.0.0/16`
   - Availability Zones: **1**
   - Public subnets: **1**
   - Private subnets: **1**
   - NAT Gateway: **None** (costs money — skip for lab)
   - VPC Endpoints: **None**
4. Click **Create VPC**

This creates:
- `lab-vpc` — the VPC
- `lab-subnet-public1` — `10.0.1.0/24`
- `lab-subnet-private1` — `10.0.2.0/24`
- Internet Gateway (attached to public subnet only)
- Route tables for each subnet

---

## Step 2 — Enable VPC Flow Logs

Flow Logs capture all network traffic in/out of your VPC — essential for security monitoring.

1. Go to **VPC → Your VPC → Flow Logs tab**
2. Click **Create flow log**
3. Settings:
   - Filter: **All** (capture accepted AND rejected traffic)
   - Destination: **Send to S3 bucket**
   - S3 bucket ARN: create a new bucket called `lab-vpc-flowlogs-[your-account-id]`
   - Log format: **AWS default format**
4. Click **Create flow log**

---

## Step 3 — Configure Security Groups

Security groups are **stateful** instance-level firewalls. Create two:

### Web Server Security Group (Public)
1. **VPC → Security Groups → Create security group**
2. Name: `lab-sg-web`
3. VPC: `lab-vpc`
4. Inbound rules:
   | Port | Protocol | Source | Reason |
   |---|---|---|---|
   | 443 | TCP | `0.0.0.0/0` | HTTPS from internet |
   | 22 | TCP | Your IP only | SSH for admin only |
5. Outbound: Allow all (default)

### App Server Security Group (Private)
1. Create security group: `lab-sg-app`
2. VPC: `lab-vpc`
3. Inbound rules:
   | Port | Protocol | Source | Reason |
   |---|---|---|---|
   | 8080 | TCP | `lab-sg-web` (SG ID) | Only from web tier |
4. **No SSH inbound** — access only through the web server (bastion pattern)
5. Outbound: Allow all

---

## Step 4 — Configure NACLs

NACLs are **stateless** subnet-level firewalls — they add an extra layer beyond security groups.

### Public Subnet NACL
1. **VPC → Network ACLs → Create network ACL**
2. Name: `lab-nacl-public`, VPC: `lab-vpc`
3. Associate with: `lab-subnet-public1`

**Inbound rules:**
| Rule # | Type | Port | Source | Allow/Deny |
|---|---|---|---|---|
| 100 | HTTPS | 443 | `0.0.0.0/0` | Allow |
| 110 | Custom TCP | 1024-65535 | `0.0.0.0/0` | Allow (return traffic) |
| * | All traffic | All | `0.0.0.0/0` | Deny |

**Outbound rules:**
| Rule # | Type | Port | Destination | Allow/Deny |
|---|---|---|---|---|
| 100 | HTTPS | 443 | `0.0.0.0/0` | Allow |
| 110 | Custom TCP | 1024-65535 | `0.0.0.0/0` | Allow |
| * | All traffic | All | `0.0.0.0/0` | Deny |

---

## Step 5 — Launch EC2 Instances

### Web Server (Public Subnet)
1. **EC2 → Launch Instance**
2. Name: `lab-web-server`
3. AMI: **Amazon Linux 2023** (free tier)
4. Instance type: **t2.micro** (free tier)
5. Key pair: create new → download `.pem` file → **store it securely**
6. Network settings:
   - VPC: `lab-vpc`
   - Subnet: `lab-subnet-public1`
   - Auto-assign public IP: **Enable**
   - Security group: `lab-sg-web`
7. Launch

### App Server (Private Subnet)
1. Launch another instance: `lab-app-server`
2. Same settings EXCEPT:
   - Subnet: `lab-subnet-private1`
   - Auto-assign public IP: **Disable**
   - Security group: `lab-sg-app`

---

## ✅ Phase 1 Complete

Two-tier VPC with proper network segmentation is running. The app server has no public IP and is only reachable from the web server.

→ Continue to [Phase 2 — IAM Setup](02-iam-setup.md)
