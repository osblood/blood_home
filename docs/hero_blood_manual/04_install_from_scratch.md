# Install From Scratch

One script takes a machine with nothing from our organisation to all the Blood programs, running under hero_proc. It is `scripts/hlab_build.sh` in `blood_lab`.

## Run it

From the Forge, without a checkout:

```bash
curl -sSfL "https://forge.ourworld.tf/api/v1/repos/blood_code/blood_lab/raw/scripts/hlab_build.sh?ref=development" | bash
```

Or, once `blood_lab` is there:

```bash
bash ~/hero/code/blood_lab/scripts/hlab_build.sh [OPTIONS]
```

It can be run again at any time. It never throws work away, never removes an old program before the new one is installed and running, and never touches data.

![What hlab_build.sh does](svg/03_install_steps.svg)

## What it does, in order

1. **Pre-flight.** It checks for `git`, `curl`, `make` and `python3`, and for the host: Apple Silicon (`arm64`) and macOS 15 or newer (Intel Macs have no Blood 0.0.26 release), or Linux (`x86_64`). On a Mac it needs Apple Clang 17 or newer. On Linux no `sudo` or system `clang` is required: `setup.sh` installs a self-contained rootless UI runtime (`~/.local/blood-ui`, Clang 19 + `ui-clang` + Wayland/Vulkan/Weston) and the Makefiles automatically set `BLOOD_CC` to `~/.local/blood-ui/bin/ui-clang` when host `clang` is absent. Window binaries on Linux are built through `blood_lib/scripts/build_window.py`.
2. **Folders.** It works in `~/hero` only: code in `~/hero/code`, programs in `~/hero/bin`. Other folders would give two halves of one install.
3. **Repos.** It clones `blood_lab`, `blood_lib`, `poraui` (shallow `--depth 1` to avoid pulling full binary history) and `blood_oschema` into `~/hero/code`, or fast-forwards them to the branch (`development`). A clone is made beside its folder first, so a broken clone leaves nothing behind.
4. **Blood.** It reads the version from `workspace.blood` in `blood_lab` (0.0.26) and makes sure it is installed at `~/.local/blood`. It uses `blood_lib/scripts/setup.sh` for that.
5. **hlab.** It builds the workstation tool with `make install` in `blood_lab`. The result is `~/hero/bin/hlab`.
6. **Every app.** It runs `hlab build` for each Blood app it knows, in order, and restarts nothing unless you ask.
7. **Clean up.** It removes the old names of programs (such as `blood_whiteboard`, `hboard_server`) from hero_proc, once the new ones run.

## Options

| Option | Does |
|---|---|
| `--dry-run` | prints what it would do, changes nothing |
| `--only-hlab` | stops after `hlab` is built and installed |
| `--apps "hboard hplanner"` | installs only the listed apps |
| `--branch NAME` | uses another branch than `development` |
| `--pull` | fast-forwards the app repos before building |
| `--restart` | restarts the running services, so they use the new programs |
| `--no-clean` | leaves old programs and names in hero_proc |
| `--continue-on-error` | keeps going when one app fails |
| `--force` | takes the state of the Forge. Local changes are kept in `git stash`, local commits on a branch `hlab_build_kept_<time>` |

## Environment

| Variable | Default |
|---|---|
| `FORGE_URL` | `https://forge.ourworld.tf` |
| `HLAB_REF` | `development` |
| `PATH_ROOT` | `$HOME/hero` |
| `PATH_CODE` | `$PATH_ROOT/code` |
| `PATH_BIN` | `$PATH_ROOT/bin` |
| `BLOOD_LINK` | `$HOME/.local/blood` |

## After it ends

```bash
hlab apps list            # what is installed, what runs, what is left of before
hlab service list         # the services hero_proc knows
~/hero/bin/hboard --status
```

Then the services are reachable. Chapter 9 shows how to call one.

## When it stops

Every error names the step and the line, for example `ERROR (install known Blood binaries via hlab)`. Fix the cause and run the script again. A lock in `~/hero/var/hlab_build.lock` stops two runs at once. A lock left by a run that is gone is taken over by itself.
