# The Standard Makefile

**Know one repo, and you know all.** `hlab.toml` says what is in a repo, and the program `hlab` knows how that is built. The `Makefile` is the same few lines everywhere: it hands each word on, so `make build` is `hlab make build`. `make` alone shows what there is to do.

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
| the app, quickly built | `make build` |
| the app installed and running | `make run` |
| what must be good before a push | `make check` |
| another branch of the shared libraries | `make build LIB_BRANCH=<name>`. Nothing is pinned: a build takes the newest of the branch |

`build`, `test`, `lint`, `release` and `check` run `libs` and `gen` first. So `lib/` is always what `../blood_lib` has, and `gen/` is always what the schemas say.

## Set it up in a new repo

The script of [Your First Service](02_your_first_service.md) does this for you. By hand: `cp ../blood_lib/scripts/thin.mk Makefile`, and a file `hlab.toml`:

```toml
[[program]]
name = "hnotes"
dir = "server"
```

## What is in the repo: `hlab.toml`

| You have | You write |
|---|---|
| a service | `[[program]]` with `name` and `dir`, the folder of its package |
| a window | the same, with `kind = "window"` |
| a page for a browser | the same, with `kind = "web"` |
| pictures of each scene of the window | `[[pictures]]` with `program` and `scenes` |
| a step that only this repo needs | `[[task]]` with `name`, `line` and `run`: programs with their arguments, no shell |

A longer step is a file in `scripts/`, and its task calls that.

## Rules

1. **Never change the Makefile of one repo.** It is `blood_lib/scripts/thin.mk`. Two repos need the same step? Then it belongs in `hlab`.
2. **The commit is written only when all is committed.** `hlab` writes it to `<DIR>/stamp.blood`, which is not in Git.
3. **Every task has a `line`,** which `make` shows.
4. **No secrets, machine addresses or names, and no target that deletes data.**
