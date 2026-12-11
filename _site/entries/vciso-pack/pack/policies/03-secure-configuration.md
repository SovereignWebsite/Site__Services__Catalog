# Secure configuration policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Makes sure devices and services are set up to reduce the ways in.

## Scope

Every device and cloud service in the asset register.

## Policy

1. New devices and services are set up from [Company]'s baseline before use.
2. Unnecessary accounts, software and services are removed or disabled (ctl-secure-configuration-req-01-01).
3. Default passwords are changed to strong, unique passwords before use.
4. Auto-run features that would run files without the user's say-so are disabled (ctl-secure-configuration-req-01-04).
5. Devices lock after [n] minutes of inactivity and need a PIN, password or biometric to unlock.
6. Configuration changes are recorded.

## Roles

- IT contact or managed service provider: applies the baseline.
- Security lead: checks the baseline in the monthly review.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- ctl-secure-configuration (req-01-01, req-01-04)
- templates/asset-register.md
