# Getting Blood

**Blood is pre-alpha, and a new version can refuse old code. So each repo names its version**, in `workspace.blood`, and `blood` picks that one itself. On 30 December 2026 most of our repos are on 0.0.28, and a few still on 0.0.26.

## What you need first

| On | Needs |
|---|---|
| macOS | Apple Silicon (arm64), macOS 15 or newer, Apple Clang 17 or newer (Xcode Command Line Tools 16.3 or newer) |
| Linux | glibc 2.27 or newer, Clang 16 or newer |
| both | `git`, `curl`, `make`, `python3` |

On a Mac, install the command line tools with `xcode-select --install` if `clang --version` does not work.

## Let a repo do it

```bash
cd ~/hero/code/blood_planner
make setup          # says what is there, and installs what is missing
make setup-check    # only looks
```

It needs no root. It brings Blood, checked against a known SHA-256, the shared libraries, and what windows need. Every build does the same look, in a hundredth of a second.

## Or by hand

```bash
curl -fsSL https://blood-lang.org/install.sh -o blood_install.sh
sh blood_install.sh --version 0.0.28
mkdir -p ~/.local && ln -s ~/.blood/toolchains/v0.0.28 ~/.local/blood
export PATH=$HOME/.local/blood:$PATH
blood --version
```

Our Makefiles look in `~/.local/blood`. That is why the link is there.

## Try it

```bash
blood new hello && cd hello
blood test && blood run
# hello from hello
```

To learn the language, go to the source: [blood-lang.org](https://blood-lang.org), and the [Discord](https://discord.gg/blood-lang) of its community.

## More than one version

```bash
blood toolchain list
blood toolchain install 0.0.28
```

To move one repo to a newer version, set `toolchain` in its `workspace.blood`, read `~/.blood/default/share/migrations/UPGRADE.md`, and run all its tests. Move `blood_lib` first: the other repos take their libraries from it.

## When it does not work

| What you see | Why, and what to do |
|---|---|
| a Clang error while building | no Clang, or one older than 16. `blood check` and most tests need no Clang |
| `illegal instruction` on another machine | built for a newer CPU. Build with `BLOOD_CPU=generic` |
| a repo that worked now refuses its definitions | another Blood version. Check `toolchain` in `workspace.blood` |
| the disk fills up | the cache is in `~/.cache/blood` |
