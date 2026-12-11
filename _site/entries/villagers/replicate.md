# Villagers: how to make it again

The service is an idea; this is the method it will follow.

1. **Take the original as it is.** Copy the vibe-coded project into a repository; change nothing yet. Record what it does, page by page.
2. **Map its reach.** List every host, connector, credential and file it touches.
3. **Write tests for what works,** so the refactor keeps it.
4. **Refactor in the same environment.** Split the "salad" into clear parts; remove what is unused; keep behaviour the same.
5. **Lock it down.** Behaviour policies for any agents; only the hosts and connectors it needs.
6. **Review.** A security review (passive, with the owner's consent) of the result.
7. **Hand over** the repository, its tests, policies and this file.
