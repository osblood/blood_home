# Hero in Blood: home

Parts of the Hero platform, written in the language [Blood](https://github.com/anomalyco/blood).
This repo is the place for what concerns all of them: docs, plans and issues.

| Repo | What it is | Contracts in `services/` |
|---|---|---|
| [blood_oschema](https://forge.ourworld.tf/blood_code/blood_oschema) | Makes a Hero service in Blood from its oschema, with the shared RPC library and the first services | `hero_proc`, `hero_planner` |
| [blood_foundry](https://forge.ourworld.tf/blood_code/blood_foundry) | The backend of Hero Foundry: a repository with its history in one SQLite file | `hero_foundry` |
| [blood_office](https://forge.ourworld.tf/blood_code/blood_office) | A native office suite, starting with Word files | `hero_office` |

All of it is research: Blood is pre-alpha, and no Hero runs on this code. The Rust code is in
[lhumina_code](https://forge.ourworld.tf/lhumina_code).

Read [docs/home_blood_manual](docs/home_blood_manual/01_overview.md) first. Work happens on the branch `development`.
