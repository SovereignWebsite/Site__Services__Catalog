# Backup and recovery policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Makes sure [Company] can recover its data and services after loss, damage or ransomware.

## Scope

All data and systems listed as critical in the asset register.

## Policy

1. Critical data is backed up [daily], with at least one copy kept separate from the main systems and not reachable by normal user accounts.
2. Backups are encrypted and access to them is limited.
3. A restore is tested at least [every quarter], and the result is recorded in the monthly review.
4. Recovery targets: [how long the business can be without each critical system].

## Roles

- IT contact or managed service provider: runs backups.
- Security lead: checks restore tests.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- templates/asset-register.md (critical column)
- templates/monthly-security-review.md
