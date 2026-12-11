# Catalogue entries: the shape

Each service in the catalogue is one folder, `site/entries/<slug>/`, holding three plain files:

| File | What it is |
|---|---|
| `entry.json` | The entry's data, in the shape of [entry.schema.json](entry.schema.json). |
| `entry.md` | The same entry for people: what the buyer gets, what is handed over, the evidence, who makes it. |
| `replicate.md` | How anyone makes this service again, from these files and the vaults they name, without any one session or provider. |

The list of entries is [index.json](index.json); the page people read is [index.html](index.html). Both, and each entry's index.html, are rendered from the entry.json files by `python3 tools/build-entries.py` (plain Python, no packages): run it after any change to an entry.

## Fields of entry.json

| Field | Meaning |
|---|---|
| `slug` | The folder name: lower case, words joined by hyphens. |
| `title` | The service's name. |
| `one_line` | What the buyer gets, in one sentence. |
| `kind` | One of `deliverable pack`, `repository`, `retained role` (such as vCISO or vCTO), `media piece`. |
| `contents` | The files, templates and policies handed over, one line each. |
| `evidence` | Past work that shows it: each item has `ref` (an F number, a delivery repository or a Pages link), `url`, and `checked` (the UTC date its link was read at source). |
| `replicate` | The path of this entry's replicate.md. |
| `who_makes_it` | The roles that make it (agents and human roles such as consultant). Roles only, never names. |
| `home` | The repository the service lives in once Dinis names it; `null` until then. |
| `articles` | Planned article titles. |
| `price` | Always `beta, no price` until Dinis sets one. |
| `status` | One of `idea`, `drafted`, `has evidence`, `ready to show`, `live`. |
| `vault_refs` | Vault references for any media (media never go in Git). |
| `updated` | UTC time of the last change, from `date -u`. |

## Rules for every entry

- No price, customer, figure or claim that is not already on the record. Every service is beta, with no price.
- Evidence links are read at source before an entry moves past `drafted`.
- Roles, never names of people.
- Text, links and vault references only: media go to vaults.
- First entries are the ones Dinis picks (F-0031): security review and vCISO pack (9 Dec 2026).

## Backup

The catalogue is plain JSON and Markdown in a public repository, plus vault references. A person or any tool can read, copy and rebuild it without these sessions; each entry's replicate.md says how.
