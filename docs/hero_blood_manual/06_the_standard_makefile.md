# The Standard Makefile

Every Blood repo has the same `Makefile`, and its targets have the same names as in the Rust repos. So `make build`, `make test` and `make run` do what you expect, in any Hero repo. The Rust one builds with `lab` and cargo. Blood builds with `blood`.

![What the standard Makefile does](svg/06_makefile_flow.svg)

## The targets

| Group | Targets | What they do |
|---|---|---|
| Build | `libs`, `gen`, `build`, `release`, `install` | copy the shared libraries, generate code from the schemas, compile, make the release build, install to `~/hero/bin` |
| Check | `libs-check`, `gen-check`, `lint`, `check` | look without changing; `check` is what must be good before a push |
| Test | `test`, `test-integration`, `test-compat`, `test-all` | unit tests, tests against the running service, tests against the Rust service, all of them |
| Run | `run`, `run-fg`, `start`, `stop`, `restart`, `status`, `logs`, `info` | install and start under hero_proc, or run in the foreground |
| Repo | `libs-pushed`, `push` | look whether the shared libraries are pushed; commit and push |

## The ones you use

| You want | Command |
|---|---|
| does it compile, and does it work | `make test` |
| the program, quickly built | `make build` |
| the program installed and running | `make run` |
| what must be good before a push | `make check` |
| another branch of the shared libraries | `make build LIB_BRANCH=<name>`. Nothing is pinned: a build takes the newest of the branch |

`build`, `test`, `lint`, `release` and `check` run `libs` and `gen` first. So `lib/` is always what `../blood_lib` has, and `gen/` is always what the schemas say.

## Set it up in a new repo

```bash
S=~/hero/code/blood_skills/skills/blood_makefile/resources
cp $S/Makefile ~/hero/code/<repo>/Makefile
cp ~/hero/code/blood_lib/scripts/lib.mk ~/hero/code/<repo>/lib.mk
cd ~/hero/code/<repo> && make && make -n build test run
```

A new service gets it by itself from `blood_service`.

## What is special in one repo: `repo.mk`

`repo.mk` is optional. It holds settings and extra targets, and never a standard target again.

| Setting | Default |
|---|---|
| `NAME` | the first folder in `services/`. Set it when that is a contract of a Rust service |
| `DIR`, `PKG` | `server`, and the package name in its `package.blood` |
| `CONTRACT` | `NAME`. Set it when the folder in `services/` has the name of the Rust service: `blood_planner` has `CONTRACT = hero_planner` |
| `SCHEMAS` | `services/<CONTRACT>/oschemas` |
| `INTEGRATION_CMD`, `COMPAT_CMD` | the two `run.sh` scripts, when they exist |

## Rules

1. **Never change the Makefile of one repo.** Change the shared one here, raise its version, and copy it to all repos.
2. **The commit is written only when all is committed.** `make` writes it to `<DIR>/stamp.blood`, which is not in Git.
3. **Every target has a `##` line,** or `make` does not show it.
4. **No secrets, machine addresses or names, and no target that deletes data.**

## Compare all repos

```bash
S=~/hero/code/blood_skills/skills/blood_makefile/resources/Makefile
for d in ~/hero/code/blood_*/services; do r=$(dirname $d); cmp -s $S $r/Makefile && echo "ok      $r" || echo "differs $r"; done
```

## Blood and Rust

| Rust | Blood |
|---|---|
| `lab build`, optionally on the build farm | `blood build`, on this machine only |
| `lab service` starts and stops | the program does it: `<name> --start` |
| `fmt` | none |
| `build-ui` | none: the screens are happs |
| tests in `crates/<name>_tests/` | `*_tests.blood` next to the code, plus `integration_test/run.sh` and `compatibility_test/run.sh` |
