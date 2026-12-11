# Security update policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Keeps software supported and patched, so known weaknesses are closed quickly.

## Scope

All operating systems, firmware and software on devices in the asset register, and cloud services [Company] configures.

## Policy

1. Only supported software is used; software is removed when it becomes unsupported, or the device is removed from scope (ctl-security-update-mgmt-req-01-02).
2. Automatic updates are turned on wherever possible.
3. Updates that fix 'critical' or 'high risk' vulnerabilities are installed within 14 days of release, including when they come bundled with other fixes (ctl-security-update-mgmt-req-01-04, ctl-security-update-mgmt-req-02).
4. Other updates are installed within [n] days.
5. Update status is checked every month and recorded in the monthly review.

## Roles

- IT contact or managed service provider: applies updates.
- Security lead: tracks the 14-day window and records exceptions in the risk register.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- ctl-security-update-mgmt (req-01-02, req-01-04, req-02)
- templates/monthly-security-review.md
