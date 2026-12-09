# Skills with teams: how to make it again

The service is an idea; this is the method it will follow, open to anyone (the "from zero" path).

1. **Pick the skill and the use case.** Write down what the buyer wants done, in one paragraph, and which skill (or product connectors) it needs.
2. **Read the skill.** List everything it can do: files, network, tools, connectors. Mark what the use case needs and what it does not.
3. **Design the team.** Split the work into roles. For each agent write a role definition: what it does, what it never does, who it asks.
4. **Write the behaviour policies.** Deny by default; allow only what the use case needs. Name each connector allowed, and each one that must not be used.
5. **Set up the environment.** Only the allowed hosts, tools and connectors; no credential present unless a policy allows it.
6. **Try the use case.** Run it once end to end; record prompts, models and outputs.
7. **Check.** A second reviewer checks the run against the policies and the definition of done.
8. **Package.** Role definitions, policies, connector map, use case and this file, as plain files; anything else in a vault, referenced by its id.
