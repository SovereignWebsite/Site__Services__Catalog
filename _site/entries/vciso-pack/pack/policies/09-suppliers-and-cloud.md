# Supplier and cloud service policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Manages the security risk that comes with suppliers and cloud services.

## Scope

Every supplier or cloud service that stores, processes or can reach [Company]'s data.

## Policy

1. Each supplier and cloud service is listed in the asset register with its owner and the data it holds.
2. Before use, the security lead checks it against a short list: multi-factor authentication available, data location, how [Company] gets its data back, and any security certificate the supplier holds (read its scope: what it covers and what it leaves out).
3. Cloud services are configured by [Company] to meet the same baseline as devices (access, configuration, updates where [Company] manages them).
4. Suppliers are reviewed [every year]; services no longer used are closed and their data recovered or deleted.

## Roles

- Service owner: keeps the supplier entry current.
- Security lead: approves new suppliers and runs the yearly review.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- ctl-user-access-control-req-01-04 (MFA for cloud services)
- templates/asset-register.md
