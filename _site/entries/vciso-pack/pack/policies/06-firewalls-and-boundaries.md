# Firewall and boundary policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Controls what can reach [Company]'s devices and services from the internet.

## Scope

Boundary firewalls, routers, and the software firewalls on devices and cloud services in scope.

## Policy

1. Every device in scope is protected by a correctly configured firewall (boundary, software or cloud equivalent).
2. Default administrative passwords on firewalls and routers are changed to strong, unique passwords, or remote administration is disabled (ctl-firewalls-req-02-01).
3. The administrative interface is not reachable from the internet unless there is a documented business need and it is protected by multi-factor authentication or an IP allow list with properly managed passwords (ctl-firewalls-req-02-02, -01, -02).
4. Inbound rules are approved, documented with their business reason, and removed when no longer needed.
5. Firewall rules are reviewed [every quarter].

## Roles

- IT contact or managed service provider: manages firewall rules.
- Security lead: approves rules and runs the quarterly rule review.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- ctl-firewalls (req-02-01, req-02-02)
