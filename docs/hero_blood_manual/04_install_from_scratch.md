# Install From Scratch

Two steps. The script `scripts/hlab_build.sh` in `blood_lab` brings a machine to `hlab`. All the rest `hlab` does: the script ends with `hlab install`.

## Run it

```bash
curl -sSfL "https://forge.ourworld.tf/api/v1/repos/blood_code/blood_lab/raw/scripts/hlab_build.sh?ref=development" | bash
```

No login is needed: the repos are public. For one that is private, put a token of the Forge in `FORGE_KEY`; the script gives it to git and `hlab` and writes it nowhere. Once `blood_lab` is there:

```bash
bash ~/hero/code/blood_lab/scripts/hlab_build.sh [OPTIONS] [DEPLOYMENT | APP...]
```

It can be run again at any time. It never throws work away and never touches data.

![What hlab_build.sh does](svg/03_install_steps.svg)

## What it does, in order

1. **Pre-flight.** It checks for `git`, `curl`, `make` and `python3`, and for the host: Apple Silicon (`arm64`) and macOS 15 or newer (Intel Macs have no Blood 0.0.26 release), or Linux (`x86_64`). On a Mac it needs Apple Clang 17 or newer. On Linux it needs the files of the C library (`sudo apt-get install libc6-dev gcc`), and no system `clang`: `setup.sh` installs a self-contained rootless UI runtime (`~/.local/blood-ui`, Clang 19 + `ui-clang` + Wayland/Vulkan/Weston) and the Makefiles automatically set `BLOOD_CC` to `~/.local/blood-ui/bin/ui-clang` when host `clang` is absent. Window binaries on Linux are built through `blood_lib/scripts/build_window.py`.
2. **Folders.** It works in `~/hero` only: code in `~/hero/code`, programs in `~/hero/bin`. Other folders would give two halves of one install.
3. **Repos.** It clones `blood_lab`, `blood_lib`, `poraui` (shallow `--depth 1` to avoid pulling full binary history) and `blood_oschema` into `~/hero/code`, or fast-forwards them to the branch (`development`). A clone is made beside its folder first, so a broken clone leaves nothing behind.
4. **Blood.** It reads the version from `workspace.blood` in `blood_lab` (0.0.26) and makes sure it is installed at `~/.local/blood`. It uses `blood_lib/scripts/setup.sh` for that.
5. **hlab.** It builds the workstation tool with `make install` in `blood_lab`. The result is `~/hero/bin/hlab`.
6. **The rest.** It runs `hlab install`, with the names you gave. Without a name that is the deployment `workstation`.

## Options

| Option | Does |
|---|---|
| `--dry-run` | prints what it would do, changes nothing |
| `--only-hlab` | stops when `hlab` is there |
| `--branch NAME` | uses another branch than `development` for hlab |
| `--pull` | also fast-forwards the repos of the apps |
| `--no-start` | installs the apps and starts nothing |
| `--force` | takes the state of the Forge. Local changes are kept in `git stash`, local commits on a branch `hlab_build_kept_<time>` |

## Environment

| Variable | Default |
|---|---|
| `FORGE_KEY` | none: the login that is here, if any |
| `FORGE_URL` | `https://forge.ourworld.tf` |
| `HLAB_REF` | `development` |
| `PATH_ROOT` | `$HOME/hero` |
| `PATH_CODE` | `$PATH_ROOT/code` |
| `PATH_BIN` | `$PATH_ROOT/bin` |
| `BLOOD_LINK` | `$HOME/.local/blood` |

## Deployments

A deployment is a named set of apps. `hlab deployments` lists them, and the list is in `blood_lab/packages/build/deployments.blood`.

| Deployment | Has |
|---|---|
| `minimal` | `hero_router` |
| `core` | minimal, and `hero_reflex`, `hfoundry`, `hcode`, `hdocs`, `hoffice`, `blood_agent`, `hnav` |
| `workstation` | core, and `hcommunicator`, `hplanner`, `hbiz`, `hboard`, `hpub` |
| `developer` | workstation, and `hoschema`, `blood_buildmaster`, `ui_tools`, `skills`, `hreflex`, `hrouter` |

Everything is the Blood program, but for `hero_router` and `hero_proc` under it: those are from Rust. When they are not here, they are downloaded; after that `lab` updates them. `hero_reflex` is the Blood program `hreflex` under the name that all others ask for. A Rust `hero_reflex` that is here already stays. `hreflex` and `hrouter` by their own names are for developers: nothing starts them by itself. The deployments of servers (`operator`, `hub`, `depot`, `mos`, `router`) are in `lab`: `lab service deployments`.

## Without building: download

The build master has the programs ready. No checkout, no compiler and no login are needed, only `hlab` itself:

```bash
hlab service core --download          # all programs of core, and start them: about a minute
hlab service workstation --download
hlab service hboard,hpub --download   # some apps
hlab service core --update            # of the last commit of each: waits until it is built
hlab service core status              # also start, stop, restart
```

- It also brings and starts `hero_proc` and `hero_router` when they are not here.
- A program is sent packed, checked by its SHA-256, and put in place in one step. One that is here already is not sent again.
- A service that ran is restarted, with its data as it was.
- There are programs for Linux on Intel and AMD. Elsewhere it says that there are none: use `hlab install`.
- Programs with a window need the libraries of a desktop. On a server without one, `hlab` says which are missing and with which `apt-get` line they come. The services do without, but for `hoffice`, which is service and window in one program.
- The address is `https://herobuilds.gent02.grid.tf`. `HERO_BUILD_FARM_URL` names another one.

## From then on

```bash
hlab deployments core     # is all of it here, and does each say that it is well?
hlab install hboard       # one app; again it does nothing when it is the newest
hlab build core           # only build, in the checkouts
hlab update               # hlab first, then all that is installed and has something new
hlab reset                # shows what would go: all apps but hlab
hlab reset --yes          # does it
```

`hlab install` starts the services, and restarts one that runs when its program is a new one. `hlab update` starts nothing that does not run. `hlab reset` stops the services, takes them out of hero_proc and removes the programs. `hlab`, all data, the checkouts and what is from Rust stay, so `hlab install` brings everything back as it was. It also leaves a service that another one in hero_proc requires, and says so. Each takes `--dry-run`, and the names of deployments or apps.

## When it stops

Every error names the step and the line, for example `ERROR (compile and install hlab)`. Fix the cause and run the script again. When one app fails, `hlab install` goes on with the others and names it at the end. A lock in `~/hero/var/hlab_build.lock` stops two runs at once. A lock left by a run that is gone is taken over by itself.
