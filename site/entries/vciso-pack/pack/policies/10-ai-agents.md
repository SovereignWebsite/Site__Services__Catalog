# AI agents, skills and connectors policy

> Template, vCISO pack v1 (beta). Replace every [bracketed] item. This is a starting point written in our own words, not legal advice and not a certification. Cyber Essentials references are node aliases in SovereignWebsite/Site__Standards__Cyber-Essentials data/standard/requirements.json (NCSC Requirements for IT Infrastructure v3.3, Open Government Licence v3.0).

**Owner:** [security lead (vCISO)] · **Approved by:** [director] · **Version:** [1.0] · **Approved on:** [date] · **Next review:** [date, at most 12 months on]

## Purpose

Keeps AI agents, their skills and their connectors to what [Company] has approved, so they cannot do more than the job needs.

## Scope

Every AI assistant, agent, skill, plugin or connector used with [Company]'s data or accounts.

## Policy

1. Only AI tools, skills and connectors on the approved list are used with [Company] data.
2. Each approved agent has a written role: what it does, what it never does, and who it answers to.
3. Each agent runs under a behaviour policy that denies by default and allows only what its role needs: the hosts it may reach, the connectors it may use, and the ones it must not use.
4. A connector or credential being available is not permission to use it.
5. Agents never hold or print keys or tokens; credentials are injected by the environment, not pasted into prompts.
6. Anything an agent does that changes data outside its own area, sends messages, or spends money needs a named person's approval.
7. New skills and connectors are reviewed by the security lead before approval.

## Roles

- Security lead: keeps the approved list and reviews new skills and connectors.
- Agent owners: keep each agent's role and behaviour policy current.

## Exceptions

Any exception is written down in the risk register with its reason, an owner and an end date, and approved by the security lead.

## Maps to

- Agent Behaviour Policies service: https://sovereignweb-site.github.io/Site__Factory/services/agent-behaviour-policies/
- Skills with teams: https://catalog.services.sovereignweb.site/ideas/skills-with-teams/
