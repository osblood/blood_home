# Introduction

**Bloodscript is a small language for a few lines inside another app: a rule, a price, a filter. A script can count, choose and repeat, and it touches nothing that the app did not give it.**

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `bloodscript` is one of them.

<!-- mdbooklet:image width="100%" align="center" caption="The engine counts steps and memory, and the script reaches only the functions of the app" -->
![A script goes into the engine, and reaches only the functions that the app gave it](svg/01_script.svg)

## What it is for

- **A rule that changes often.** A discount, a check on a form, who gets which message. You change a few lines, and not the app.
- **Code of somebody else.** A customer or an agent writes the rule. It cannot read your files, and it cannot keep your app busy for ever.
- **A small job on your own machine.** As a command, it reads files and starts programs, like other script languages.

It is not for heavy work. A large calculation is better written in Blood.

## Two ways to use it

| | Inside an app | As a command |
|---|---|---|
| Who runs it | an app in Blood, with the library | you, with `bloodscript file.bs` |
| Files, programs, the clock | only what the app gives | yes |
| Steps | at most 1,000,000, unless the app says otherwise | no limit, unless you give one |
| Memory | 64 MB | 256 MB |

**The command is for your own scripts.** For a script of somebody else, give it limits and read [Safety](08_safety.md) first.

## How far it is

This is version 0.6.0, of January 2027.

- **You cannot install it with one line yet**, as you can our other apps. It is made for Blood 0.0.25, and our build machines work with a newer one. Until it has moved, it is there for who has its source.
- None of our apps has it inside yet.
- Its source is not public on our Forge.

The examples in this book were all run with version 0.6.0. What you see below an example is what it said.
