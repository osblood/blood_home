# Writing a Service

A Blood service is written so that a caller cannot tell it from a Rust one. You write the methods; the contract, the calls and the standard commands come from the schemas and the shared libraries.

## Start from the script

```bash
S=~/hero/code/blood_skills/skills/blood_service
$S/scripts/new_service.sh ~/hero/code/blood_notes blood_notes notes
cd ~/hero/code/blood_notes
make build          # generates, then compiles
make run            # installs it and starts it under hero_proc
blood_notes add "hello" && blood_notes list
make test-integration
```

The script makes the folder, the service and the Blood package. Files that already exist are kept.

## The repo

```text
<repo>/
├── hero_repo.toml, workspace.blood, package.lock, Makefile
├── services/<name>/           the contract: what goes in the program
│   ├── service.otoml
│   ├── oschemas/<domain>/     what can be called
│   └── happs/, flows/         the screens and the flows, if any
├── server/                    the one Blood package, with a main
│   ├── main.blood             yours: wiring and the service's own commands
│   ├── <domain>_live.blood    yours: the methods
│   ├── <domain>_rules.blood   yours: what a row must obey
│   ├── gen/                   made by oschema, not in Git
│   └── stamp.blood            made by make, not in Git
├── ui/                        the window, optional: a program of its own
├── lib.mk                     where the shared libraries come from: the newest of the branch
└── integration_test/run.sh
```

## Rules

1. **The contract comes first.** A service that exists in Rust keeps its `services/<name>/` as it is. The Rust repo stays the source.
2. **One program.** Server and command line are the same file.
3. **Never edit `gen/` or `lib/`.** Change the schema, or the library in `blood_lib`.
4. **Only `rpc_bin.sock`.** No HTTP and no JSON in the service. hero_router does that.
5. **Another name, another service.** The name is part of each method id. A Blood service beside a Rust one with the same name is a different service.
6. **Two programs at most:** `<svc>` for the server and `<svc>_ui` for the window (chapter 8).

## Schemas

The schema says what can be called and what a stored row looks like. The language is OSchema. Each domain is a folder of `*.oschema` files in `services/<name>/oschemas/<domain>/`. `make gen` turns them into Blood code in `server/gen/`.

Use `hoschema` (from `blood_oschema`) to generate, and the skills `oschema` and `oschema_intent` for the rules.

## Build, test, run

| Step | Command |
|---|---|
| generate and compile | `make build` |
| unit tests | `make test` |
| the service against the running services | `make test-integration` |
| the same calls against the Rust service | `make test-compat` |
| install and start | `make run` |
| before a push | `make check` |

## Embedded metadata

A program carries its own `services/<name>/`: `--meta` shows the files, and hero_router can call the service about a minute after it starts, without a checkout. Each file is listed in `_manifest.tsv` with its BLAKE3 hash, and the whole is packed with zstd. The line in `server/package.blood` that names the generated C file is the only setting needed. The details are in the skill `blood_one_binary`.

## Where to read more

| You want | Skill |
|---|---|
| the language itself | `blood`, and `blood_use` for the mistakes that cost time |
| the service in full | `blood_service` |
| the repo layout and the Makefile | `blood_makefile` |
| the shared libraries | `blood_lib` |
| the schema | `oschema`, `oschema_intent` |
| a window | `blood_hero_ui`, `blood_ui_debug` |
| packages and dependencies | `blood_packages` |
