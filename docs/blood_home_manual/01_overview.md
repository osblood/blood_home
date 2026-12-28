# Overview

**`blood_code` holds Hero parts written in Blood. They keep to the contracts of the Rust services, so either can stand in for the other.**

| Repo | What it is | Contracts in `services/` |
|---|---|---|
| [blood_oschema](https://forge.ourworld.tf/blood_code/blood_oschema) | Makes a Hero service in Blood from its oschema, for the other repos here | `hero_proc`, to test with |
| [blood_planner](https://forge.ourworld.tf/blood_code/blood_planner) | Projects, boards, plans, money and time: the example of a whole service | `hero_planner` |
| [blood_business](https://forge.ourworld.tf/blood_code/blood_business) | Customers, deals, contracts, invoices, books and people. The largest service: 13 domains, 793 methods | `hero_business` |
| [blood_communicator](https://forge.ourworld.tf/blood_code/blood_communicator) | Contacts, calendar and messages, and what other Heroes may do with them. It has its own contract: Heroes call each other, without custom messages | |
| [blood_foundry](https://forge.ourworld.tf/blood_code/blood_foundry) | The backend of Hero Foundry: a repository with its history in one SQLite file | `hero_foundry` |
| [blood_office](https://forge.ourworld.tf/blood_code/blood_office) | A native office suite, starting with Word files, with an agent backend for them | `blood_office` (served), `hero_office` (not served) |

## Compatible with Hero

- `services/<service>/oschemas` is the contract of a service, and `services/<service>/happs` holds its screens. Each repo has a copy from the Rust repo, in the same places.
- The Rust repo stays the source of a contract. Copy it again when it changes; do not edit the copy.
- A service in Blood speaks binary RPC only. hero_router translates for browsers and for other Heroes.
- blood_foundry reads and writes the same file format as hero_foundry.

## Reaching a Blood service

- hero_router calls a Blood service only when its `hero_repo.toml` has a `[[services]]` entry whose `path` holds an `oschema` or `schemas` folder. Declare only `rpc_bin` and no named socket, or hero_router takes another name. Checked in blood_office; the other repos are not checked yet.
- blood_office serves its `document` domain with 20 methods (create, open, read, edit, comment, tracked changes, save, export, close). It is reachable through hero_router as MCP at `/local/blood_office/mcp` and as JSON-RPC at `/local/blood_office/api/document/rpc`. It runs with the window or headless.
- blood_office's Makefile: `make start` runs it headless under hero_proc, `make start FILE=x.docx` runs it with a window on that file. Others: `build`, `check`, `test`, `test-integration`, `run`, `stop`, `restart`, `status`, `logs`, `window`, `push`.

## How far it is

Blood is pre-alpha and changes often. No Hero runs on this code. What was tried and measured is in the manual of each repo.
