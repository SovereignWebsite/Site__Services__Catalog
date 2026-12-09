# Security review: how to make it again

Usable by a person or any agent, without these sessions or any one provider.

1. **Consent first.** Get the site or estate owner's written consent for a passive review, naming what is in scope. No consent, no review. Keep the consent in the vault.
2. **Open the request.** Record who asked, their words verbatim, the input and the scope (what will and will not be checked, and a definition of done). The Factory's flow is: Asked, Scope, Make, Check, Package, Sign-off, Deliver, Wrap-up (https://sovereignweb-site.github.io/Site__Factory/services/security-review/).
3. **Passive checks only.** Read what is public: headers, TLS, DNS, published pages and files. Never attack, scan aggressively or log in. Record every tool, prompt and model with its parameters.
4. **Cyber Essentials lens.** Map findings to the Cyber Essentials requirements using the standard as linked data in SovereignWebsite/Site__Standards__Cyber-Essentials (data/standard/, rebuilt by tools/builders/; see docs/handover.md). Report readiness from the owner's own data; never a pass or a certificate.
5. **Write the report.** Findings, each with its evidence and a fix. Mark inference as inference.
6. **Check.** A second reviewer checks the report against the definition of done.
7. **Package.** Put the report, request, prompts, models, intermediate outputs and this file in a vault; the delivery repository holds text, links and the vault reference only (no media, no keys).
8. **Sign-off and deliver.** The owner of the service signs off the exact version; the link goes to the person who asked.

What not to copy: IASME question wording (no open licence), any key or token, anything the owner has not consented to.
