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

## Why it is there

To build an app you need its source, the language Blood at the right version, and time. Most people only want to use it. So each push to our source is built by machines of ours, and what comes out is put at an address that stays the same.

| You can | Read |
|---|---|
| get one app, or bring all of yours up to date | this page |
| look around in a browser, or open it all as a drive | [Look around](02_as_a_drive.md) |
| have your own app built there | [Build yours](03_build_yours.md) |
| see why something did not come | [When it fails](05_when_it_fails.md) |

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="From a new commit to a file on your computer" -->
![The Forge, the build master, the builders, the store and the proxy](svg/parts.svg)

The build master sees a new commit and gives it to the builders, one for each kind of computer. On Linux they also run its tests. What works becomes the newest at its address. You ask for that address, and get the file. More in [How it works](04_how_it_works.md).

## What makes it different

- **No account, and no program to install first.** `curl` is enough.
- **One address for the newest**, for each app and each kind of computer.
- **A build that fails takes nothing away.** You keep getting the last one that worked.
- **Each file has its checksum and its commit**, so you can see what you have and where it came from.
- **It is made with our own apps**: the build master, the builders and the proxy are in Blood too.

## For which computers

| Computer | Its name here |
|---|---|
| Linux on Intel or AMD: Ubuntu and Debian, not Alpine | `linux-x86_64` |
| a Mac with Apple Silicon | `macos-arm64` |

There is nothing yet for Linux on ARM, and nothing for an Intel Mac or Windows.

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
- **Many apps are two files:** the service `hboard`, and its window `hboard_ui`. Planner, Business, Code, Foundry and Lab need `hnav` for their window: `hnav --app hero_planner/planner`.
- **A service runs under `hproc`, and is called through `hrouter`.** `hnav` gets and starts these two when they are missing. For a server without a screen, see *Install* in the main manual, *Blood OS*.
- This is pre-alpha. The apps for the Mac are built by themselves like the others, but we tried few of them there.

## The apps in Rust

Those come from the older build farm, for Linux only. You need `zstd` for them:

```bash
curl -fsSL https://herobuilds.gent02.grid.tf/packed/lhumina_code/hero_router/development/intel/hero_router \
  | zstd -d -o hero_router && chmod +x hero_router
```

Leave out the last part for a list. The computer is `intel` or `arm`.
