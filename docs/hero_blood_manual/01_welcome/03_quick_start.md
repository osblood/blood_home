# Quick Start

**Our first test platforms are Linux and macOS, and no others for now.** Linux means an Intel or AMD processor (`x86_64`), macOS means a Mac with Apple Silicon (`arm64`). Windows, phones and other machines do not work yet. They will come very fast.

## Fastest Way: 1-Line Installer (macOS Apple Silicon & Linux x86_64)

```bash
curl -fsSL https://raw.githubusercontent.com/osblood/blood_release/development/get.sh | sh
heroblood
```

This downloads the latest dual-platform release from [GitHub Releases](https://github.com/osblood/blood_release/releases/latest) and verifies its SHA256 checksum. Standard includes 26 native offline manuals in **Books** and offline voice (or pass `BLOOD_VARIANT=lite` for a smaller download).

Once Blood Navigator opens, install any of the 19 apps file-per-file from **Marketplace** or on the command line with `heroblood install <app>`. Direct `.dmg` (macOS Apple Silicon) and `.deb` / `.tar.gz` (Linux) downloads are also on the [GitHub Releases](https://github.com/osblood/blood_release/releases/latest) page.

## Install from Source / Server (`hlab`)

**From an empty Ubuntu to a running service, in less than a minute.** We ran these lines on 30 December 2026 in a new container with Ubuntu 24.04. The download and start took 17 seconds.

The lines below are for Linux servers or building from source. For a desktop package, see the 1-line installer above or [Install](../02_use_it/01_install.md).

## 1. Get the tool

```bash
sudo apt-get install -y curl screen ca-certificates

curl -sSfL "https://forge.ourworld.tf/api/v1/repos/blood_code/blood_lab/raw/scripts/hlab_build.sh?ref=development" | bash -s -- --only-hlab
export PATH=$HOME/hero/bin:$PATH
```

`hlab` installs the rest. Put the `export` line in your `~/.bashrc` too.

## 2. Get two services

```bash
hlab service hboard,hdocs --download
```

This brings whiteboards (`hboard`) and the maker of books (`hdocs`), and what they stand on. All of it goes to `~/hero`. No root, no account, no compiler.

On a server it says that a window cannot run without the libraries of a desktop, and gives the `apt-get` line for them. The services run without.

## 3. See that it runs

```bash
hboard --status        # hboard: running, in hero_proc
hboard --health        # blood_whiteboard is well
```

## 4. Call it

```bash
curl -s --unix-socket ~/hero/var/sockets/local/hero_router/rpc.sock \
  http://localhost/local/blood_whiteboard/api/system/rpc \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"health","params":{}}'
```

```json
{"id":1,"jsonrpc":"2.0","result":{"boards":0,"items":0,"uptime":31,"users":0,"version":"0.1.0","workspaces":0}}
```

## 5. Make a book

```bash
hdocs init my_book
hdocs build my_book -f ebook,pdf -o .
```

You now have a website in one file and a PDF, made from Markdown. This manual is made the same way.

## And then

| You want | Do this |
|---|---|
| the usual set of apps | `hlab service workstation --download` |
| a look at a whiteboard, on a desktop | `hboard_ui` |
| everything gone again | `hlab reset --yes`. Your data stays in `~/hero/var` |
| to write your own | [Your First Service](../04_build_with_it/02_your_first_service.md) |

> **Careful.** This is pre-alpha software in a pre-alpha language. Try it on a machine, or in an account, where nothing can be lost.
