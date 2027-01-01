# Install

**Our first test platforms are Linux and macOS, and no others for now.** Linux means an Intel or AMD processor (`x86_64`), macOS means a Mac with Apple Silicon (`arm64`). Windows, phones and other machines do not work yet. They will come very fast.

## 1-Line Binary Installer (macOS Apple Silicon & Linux x86_64)

For a local desktop, install the prebuilt release in one line:

```bash
curl -fsSL https://raw.githubusercontent.com/osblood/blood_release/development/get.sh | sh
heroblood
```

The installer fetches the latest release from [GitHub Releases](https://github.com/osblood/blood_release/releases/latest), verifies SHA256 checksums, and installs Blood Navigator (`heroblood`) with core basics, 26 native offline manuals in **Books**, and offline voice (pass `BLOOD_VARIANT=lite` for a smaller download, or `BLOOD_PORTABLE=1` on Linux to install into `~/.local/opt/hero-blood` without `sudo`).

Direct packages are also available on [GitHub Releases](https://github.com/osblood/blood_release/releases/latest):

- **macOS (Apple Silicon):** `.dmg` (drag `Hero Blood.app` to Applications; unsigned pre-alpha builds need Right-click -> Open on first launch) or `.zip` / `.tar.gz`.
- **Linux (`x86_64`):** `.deb` (`sudo apt install ./hero-blood_*_amd64.deb`) or portable `.tar.gz`.

From the command line (or inside **Marketplace** in Blood Navigator), install any of the 19 apps file-per-file:

```bash
heroblood list-apps
heroblood install <app>
```

## Download Single Apps, for Linux and the Mac

**Every app is ready to download, built from its newest commit.** This needs only `curl`, and no account:

```bash
curl -fsSL https://builds.twin.tf/latest/install.sh | sh                          # which apps there are
curl -fsSL https://builds.twin.tf/latest/install.sh | sh -s -- hnav hplanner      # get these, or bring them up to date
```

They go to `~/hero/bin`, each checked by its checksum. The files themselves are at [builds.twin.tf/latest/development](https://builds.twin.tf/latest/development/), in the folders `linux-x86_64` and `macos-arm64`. This line only brings the files: start a service with its own `--start`. More is in the book *Get and Build Apps*, in the same repo as this one.

## Install or Build with `hlab`

There are two ways with `hlab`: download the apps on Linux, or build them on your own machine.

| | Download | Build |
|---|---|---|
| Works on | Linux on Intel and AMD, with Ubuntu or Debian | the same, and a Mac with Apple Silicon and macOS 15 |
| Needs | `curl`, `screen` | a compiler as well |
| Good for | trying it, servers | changing the code |

Everything lives in one folder, `~/hero`: apps in `bin`, code in `code`, data in `var`. Nothing needs root.

## Download

One line gets `hlab`, and `hlab` gets the usual set and starts it:

```bash
curl -sSfL "https://forge.ourworld.tf/api/v1/repos/blood_code/blood_lab/raw/scripts/hlab_build.sh?ref=development" | bash
```

With `| bash -s -- core` it is another set, or some apps. With `--only-hlab` it stops at `hlab`. It can be run again at any time. Where there is no built `hlab`, or it cannot be downloaded, the script says so and builds instead.

From then on you ask `hlab` itself:

```bash
hlab service core --download          # a named set of apps, and start them
hlab service workstation --download   # the usual set
hlab service hboard,hpub --download   # only these
hlab service core --update            # of the last commit of each. Waits until it is built
hlab service core status              # also start, stop and restart
```

- `hero_proc` and `hero_router` come along when they are not here.
- Each app comes packed, is checked by its SHA-256, and is put in place in one step. One that you already have is not sent again.
- A service that ran is started again, with its data as it was.
- **A window needs the libraries of a desktop.** `hlab` says which are missing, and gives the `apt-get` line. `hoffice` is service and window in one, so it does not run without them.

## Build

```bash
curl -sSfL "https://forge.ourworld.tf/api/v1/repos/blood_code/blood_lab/raw/scripts/hlab_build.sh?ref=development" | bash -s -- --build
```

![What the install script does](../svg/03_install_steps.svg)

The repos are public, so no login is needed. Later you can run it again, with options:

```bash
bash ~/hero/code/blood_lab/scripts/hlab_build.sh [OPTIONS] [SET | APP...]
```

### What it needs

| On | Needs |
|---|---|
| both | `git`, `curl`, `make`, `python3` |
| Linux | `sudo apt-get install libc6-dev gcc`. For the windows it brings a Clang of its own, about 500 MB, in `~/.local/blood-ui` |
| Mac | Apple Silicon, macOS 15, and the Command Line Tools 16.3 or newer: `xcode-select --install` |

### What it does

1. It looks whether all of that is there.
2. It gets `blood_lab`, `blood_lib`, `blood_oschema` and PoraUI to `~/hero/code`.
3. It installs the version of Blood that `workspace.blood` names, in `~/.blood`, with a link in `~/.local/blood`.
4. It builds `hlab`.
5. It runs `hlab install` with the names you gave. Without a name that is the set `workstation`.

### Options

| Option | Does |
|---|---|
| `--build` | builds here. Without it the script downloads. On a Mac it always builds |
| `--dry-run` | prints what it would do, changes nothing |
| `--only-hlab` | stops when `hlab` is there |
| `--branch NAME` | uses another branch than `development` for hlab |
| `--pull` | builds, and also fast-forwards the repos of the apps |
| `--no-start` | installs the apps and starts nothing |
| `--force` | builds, and takes the state of the Forge. Local changes are kept in `git stash`, local commits on a branch `hlab_build_kept_<time>` |

### Settings

| Variable | Default |
|---|---|
| `HERO_BUILD_FARM_URL` | `https://herobuilds.gent02.grid.tf` |
| `FORGE_KEY` | none: the login that is here, if any |
| `FORGE_URL` | `https://forge.ourworld.tf` |
| `HLAB_REF` | `development` |
| `PATH_ROOT` | `$HOME/hero` |
| `PATH_CODE` | `$PATH_ROOT/code` |
| `PATH_BIN` | `$PATH_ROOT/bin` |
| `BLOOD_LINK` | `$HOME/.local/blood` |

## The sets

`hlab` calls a set a *deployment*. `hlab deployments` lists them.

| Set | Has |
|---|---|
| `minimal` | `hero_router` |
| `core` | minimal, and `hreflex`, `hfoundry`, `hcode`, `hdocs`, `hoffice`, `hagent`, `hnav` |
| `workstation` | core, and `hcommunicator`, `hplanner`, `hbiz`, `hboard`, `hpub` |
| `developer` | workstation, and `hoschema`, `hbuildmaster`, `ui_tools`, `skills`, `hrouter`, `hproxy` |

In a new install `hreflex` answers as the service `hero_reflex`, the name that the others ask for. A Rust `hero_reflex` that is already here stays. Only `hero_router`, and `hero_proc` under it, come from Rust.

## From then on

```bash
hlab deployments core     # is all of it here, and is each one well?
hlab install hboard       # one app; again it does nothing when it is the newest
hlab build core           # only build, in the checkouts
hlab update               # hlab first, then all that is installed and has something new
hlab reset                # shows what would go: all apps but hlab
hlab reset --yes          # does it
```

The same can be done with the mouse: run `hlab --start` once, and open `hlab_ui`, or **Blood Lab** in the Navigator. Builds and downloads go on there when you close the window.

- `hlab install` starts the services. One that runs is started again when its app is new.
- `hlab update` starts nothing that did not run.
- `hlab reset` stops the services and removes the apps. **Your data and the code stay**, so `hlab install` brings everything back as it was.
- Each of them takes `--dry-run`, and names of sets or apps.

## When it stops

Every error names the step and the line, for example `ERROR (compile and install hlab)`. Fix the cause and run the script again. When one app fails, `hlab install` goes on with the others and names it at the end. A lock in `~/hero/var/hlab_build.lock` stops two runs at once. A lock left by a run that is gone is taken over by itself.
