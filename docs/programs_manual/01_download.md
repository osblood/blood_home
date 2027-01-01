# Download an App

**Every app in Blood is ready to download, for Linux and for the Mac.** You need only `curl`, and no account.

```bash
curl -fsSL https://builds.twin.tf/latest/install.sh | sh -s -- hnav hplanner
```

This puts `hnav` and `hplanner` in `~/hero/bin`. It sees which computer you have, and checks each file by its checksum. Run the same line again to bring them up to date: what is the newest already stays.

| You want | Put after `sh -s --` |
|---|---|
| a list of all apps for your computer | nothing |
| some apps | their names: `hnav hplanner` |
| another folder | `--to /usr/local/bin hnav` |

Is `~/hero/bin` not in your `PATH` yet? Then add this line to `~/.bashrc` or `~/.zshrc`:

```bash
export PATH=$HOME/hero/bin:$PATH
```

## For which computers

| Computer | Its name here |
|---|---|
| Linux on Intel or AMD: Ubuntu and Debian, not Alpine | `linux-x86_64` |
| a Mac with Apple Silicon | `macos-arm64` |

There is nothing yet for Linux on ARM, and nothing for an Intel Mac or Windows. `hmycelium` is there for Linux only.

## One file, by its address

```bash
curl -fsSLO https://builds.twin.tf/latest/development/macos-arm64/hplanner
chmod +x hplanner
```

The address is always made in the same way:

```text
https://builds.twin.tf/latest/<branch>/<computer>/<app>
```

| Address, after `https://builds.twin.tf/` | What it is |
|---|---|
| `latest/development/linux-x86_64/` | the names of all apps. It works in a browser too |
| `latest/development/linux-x86_64/VERSIONS` | each app with its repo and its commit |
| `latest/development/linux-x86_64/SHA256SUMS` | the checksums, for `sha256sum -c` |
| `blood_code/blood_planner/development/macos-arm64/hplanner` | the same app, by its repo |
| any app with `.zst` behind it | the same file packed, much smaller. Unpack it with `zstd -d` |

`development` is the newest, and today the only branch with apps. `integration` and `main` come when something is promoted to them.

## Good to know

- You get the last build that worked. A push that does not build never takes an app away.
- **Many apps are two files:** the service `hplanner`, and its window `hplanner_ui`.
- **A service runs under `hproc`, and is called through `hrouter`.** `hnav` gets and starts these two when they are missing. For a server without a screen, see [Install](../hero_blood_manual/02_use_it/01_install.md).
- This is pre-alpha. The apps for the Mac are built by themselves like the others, but we tried few of them there.

## The apps in Rust

Those come from the older build farm, for Linux only. You need `zstd` for them:

```bash
curl -fsSL https://herobuilds.gent02.grid.tf/packed/lhumina_code/hero_router/development/intel/hero_router \
  | zstd -d -o hero_router && chmod +x hero_router
```

Leave out the last part for a list. The computer is `intel` or `arm`.
