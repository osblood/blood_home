# Getting Blood

Blood is the language. It is **pre-alpha**, and our repos use one exact version: **0.0.26**. Another version may not compile them, so never take "latest".

## What you need first

| On | Needs |
|---|---|
| macOS | Apple Silicon (arm64), macOS 15 or newer, Apple Clang 17 or newer (Xcode Command Line Tools 16.3 or newer) |
| Linux | glibc 2.27 or newer, Clang 16 or newer |
| both | `git`, `curl`, `make`, `python3` |

On a Mac, install the command line tools with `xcode-select --install` if `clang --version` does not work.

## Is it already there?

```bash
~/.local/blood/blood --version
# blood 0.0.26 (store vintage #e480e909)
```

If that prints `0.0.26`, go on to chapter 4 or 5. Any other answer means install the right one.

## Install it by hand

This is for a machine without our repos. The installer checks the SHA-256 of the file it downloads, and puts Blood in `~/.blood`:

```bash
curl -fsSL https://blood-lang.org/install.sh -o blood_install.sh
sh blood_install.sh --version 0.0.26
ls -d ~/.local/blood || ln -s ~/.blood/default ~/.local/blood
export PATH=$HOME/.local/blood:$PATH
blood --version
```

The Makefiles of `blood_code` look for Blood in `~/.local/blood`. That is why the link is there.

## Let a repo do it

In any repo of the organisation, `make setup` looks at what the machine has, and installs what is missing, without root: Blood, `blood_lib`, and for a program with a window the UI libraries. `make setup-check` only looks and changes nothing. Every build does the same check.

The install script of chapter 4 does this step too, with the version it reads from `blood_lab/workspace.blood`.

## Try it

```bash
blood new hello && cd hello
blood test && blood run
```

## More than one version

```bash
blood toolchain list
blood toolchain install 0.0.26
```

To move one repo to a newer version, set `toolchain` in its `workspace.blood`, read `~/.blood/default/share/migrations/UPGRADE.md`, and run all its tests. Move `blood_oschema` first: the other repos copy a library from it.

## When it does not work

| What you see | Why, and what to do |
|---|---|
| a Clang error while building | no Clang, or one older than 16. `blood check` and most tests need no Clang |
| `illegal instruction` on another machine | built for a newer CPU. Build with `BLOOD_CPU=generic` |
| a repo that worked now refuses its definitions | another Blood version. Check `toolchain` in `workspace.blood` |
| the disk fills up | the cache is in `~/.cache/blood` |
