# vCISO pack v1

Beta, no price. The templates and policies a retained security lead (a vCISO) hands over and runs with a company. Written in our own words; not legal advice; not a certification.

## Policies

| File | Covers | Cyber Essentials |
|---|---|---|
| [00-information-security-policy.md](policies/00-information-security-policy.md) | The umbrella policy: accountability, registers, review cycle | all five controls |
| [01-acceptable-use.md](policies/01-acceptable-use.md) | What people may do with devices, accounts and data | malware protection, access |
| [02-access-control.md](policies/02-access-control.md) | Accounts, least privilege, MFA, admin accounts | user access control |
| [03-secure-configuration.md](policies/03-secure-configuration.md) | Baselines, default passwords, auto-run | secure configuration |
| [04-security-updates.md](policies/04-security-updates.md) | Supported software, 14-day window for critical and high risk fixes | security update management |
| [05-malware-protection.md](policies/05-malware-protection.md) | Anti-malware or application allow listing | malware protection |
| [06-firewalls-and-boundaries.md](policies/06-firewalls-and-boundaries.md) | Firewalls, admin interfaces | firewalls |
| [07-incident-response.md](policies/07-incident-response.md) | Report, contain, recover, learn | |
| [08-backup-and-recovery.md](policies/08-backup-and-recovery.md) | Backups, restore tests | |
| [09-suppliers-and-cloud.md](policies/09-suppliers-and-cloud.md) | Suppliers and cloud services | MFA for cloud services |
| [10-ai-agents.md](policies/10-ai-agents.md) | AI agents, skills and connectors, deny by default | |

## Templates for the recurring work

| File | When |
|---|---|
| [risk-register.md](templates/risk-register.md) | Always open; reviewed monthly |
| [asset-register.md](templates/asset-register.md) | Always open; reviewed monthly |
| [monthly-security-review.md](templates/monthly-security-review.md) | Every month |
| [quarterly-board-report.md](templates/quarterly-board-report.md) | Every quarter |
| [cyber-essentials-readiness.md](templates/cyber-essentials-readiness.md) | Every quarter |

## How to use it

1. The director names a security lead (the vCISO).
2. Fill in the [bracketed] items in each policy; directors approve the policy set.
3. Fill in the asset register, then run the Cyber Essentials readiness check; every gap becomes a risk.
4. From then on: the monthly review each month, the board report each quarter, a passive security review of public sites as a recurring check, and every policy reviewed at least yearly.

## Sources

Cyber Essentials references are node aliases (for example `ctl-security-update-mgmt-req-01-04`) in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json: NCSC, Cyber Essentials: Requirements for IT Infrastructure v3.3, effective 27 April 2026, Open Government Licence v3.0. Requirement wording is paraphrased; no IASME question wording is used.

Agreed by Dinis Cruz, 11 Dec 2026: the contents as proposed, and "Let's first do the" vCISO pack.
