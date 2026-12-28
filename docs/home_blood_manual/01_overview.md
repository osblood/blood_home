# Overview

**`blood_code` holds Hero parts written in Blood. They keep to the contracts of the Rust services, so either can stand in for the other.**

| Repo | What it is | Contracts in `services/` |
|---|---|---|
| [blood_oschema](https://forge.ourworld.tf/blood_code/blood_oschema) | Makes a Hero service in Blood from its oschema, with the shared RPC library and the first services | `hero_proc`, `hero_planner` |
| [blood_foundry](https://forge.ourworld.tf/blood_code/blood_foundry) | The backend of Hero Foundry: a repository with its history in one SQLite file | `hero_foundry` |
| [blood_office](https://forge.ourworld.tf/blood_code/blood_office) | A native office suite, starting with Word files | `hero_office` |

## Compatible with Hero

- `services/<service>/oschemas` is the contract of a service, and `services/<service>/happs` holds its screens. Each repo has a copy from the Rust repo, in the same places.
- The Rust repo stays the source of a contract. Copy it again when it changes; do not edit the copy.
- A service in Blood speaks binary RPC only. hero_router translates for browsers and for other Heroes.
- blood_foundry reads and writes the same file format as hero_foundry.

## How far it is

Blood is pre-alpha and changes often. No Hero runs on this code. What was tried and measured is in the manual of each repo.
