# Access control policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Makes sure only the right people (and agents) have access, with no more rights than they need.

## Scope

All staff, contractors and agents (human or AI) acting for [Company], and every device, account and service that stores or processes [Company]'s data, on premises or in the cloud.

## Policy

1. Every user has their own account; shared accounts are not used.
2. Accounts are created only after approval, and removed or disabled promptly when someone leaves or no longer needs them.
3. Access is the least needed for the role, and is reviewed [every quarter].
4. Administrative work is done from separate administrative accounts, used only for that work: no email or web browsing from them (ctl-user-access-control-req-01-05).
5. Multi-factor authentication is used wherever it is available, and always for cloud services (ctl-user-access-control-req-01-04) and administrative accounts (ctl-user-access-control-req-02).
6. Passwords protected by multi-factor authentication are at least 8 characters, with no maximum length (ctl-user-access-control-req-03).
7. Unused accounts, including guest and unused administrative accounts, are removed or disabled (ctl-secure-configuration-req-01-01).

## Roles

- Line managers: request and approve access, tell [IT contact] when someone leaves.
- Security lead: runs the quarterly access review.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- ctl-user-access-control (req-01-04, req-01-05, req-02, req-03)
- ctl-secure-configuration-req-01-01
- templates/monthly-security-review.md (access review section)
