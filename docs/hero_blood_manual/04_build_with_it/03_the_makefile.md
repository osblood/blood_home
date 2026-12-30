# The Standard Makefile

**Every service repo has the same Makefile.** Know one, and you know all. `make` alone shows what it can do.

![The standard Makefile](../svg/07_makefile.svg)

## The targets

| Group | Targets | What they do |
|---|---|---|
| Build | `libs`, `gen`, `build`, `release`, `install` | copy the shared libraries, generate code from the schemas, compile, make the release build, install to `~/hero/bin` |
| Check | `libs-check`, `gen-check`, `lint`, `check` | look without changing; `check` is what must be good before a push |
| Test | `test`, `test-integration`, `test-compat`, `test-all` | unit tests, tests against the running service, tests against the Rust service, all of them |
| Run | `run`, `run-fg`, `start`, `stop`, `restart`, `status`, `logs`, `info` | install and start under hero_proc, or run in the foreground |
| Repo | `libs-pushed`, `push` | look whether the shared libraries are pushed; commit and push |
| Machine | `setup`, `setup-check` | install what is missing; only look |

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
cd ~/hero/code/my_repo
cp $S/Makefile Makefile
cp ~/hero/code/blood_lib/scripts/lib.mk lib.mk
make
```

The script of [Your First Service](02_your_first_service.md) does this for you.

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

1. **Never change the Makefile of one repo.** Change the shared one in `blood_skills`, raise its version, and copy it to all repos.
2. **The commit is written only when all is committed.** `make` writes it to `<DIR>/stamp.blood`, which is not in Git.
3. **Every target has a `##` line,** or `make` does not show it.
4. **No secrets, machine addresses or names, and no target that deletes data.**
