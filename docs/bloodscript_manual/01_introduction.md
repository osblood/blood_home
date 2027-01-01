# Introduction

**Bloodscript is a small language for a few lines inside another app: a rule, a price, a filter. A script can count, choose and repeat, and it touches nothing that the app did not give it.**

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `bloodscript` is one of them.

## Why we made it

A shop gives 10% off, and next week 15%, but only for books. If that rule is inside the app, somebody has to change the app, build it and start it again. If a customer or an agent may write the rule, it is worse: then code of somebody else runs with all the rights of your app.

So the rule has to be outside the app, short and easy to read. And it has to be closed in.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="The engine counts steps and memory, and the script reaches only the functions of the app" -->
![A script goes into the engine, and reaches only the functions that the app gave it](svg/01_script.svg)

Your app makes an engine and tells it which functions a script may use. The engine turns the script into small steps and counts them while it runs. A script that wants more than it may have gets an error, and your app goes on.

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

## What makes it different

- **It begins with nothing.** There is no word in the language for a file or the network. You add functions, and take nothing away.
- **It counts steps and memory**, and not seconds. So the same script stops at the same place on a fast and on a slow machine.
- **It is Blood only**, without a library in another language, and it asks for no rights. The compiler guards that.
- **An error says the line**, in words for the one who wrote the script.

Older script languages have far more libraries, and many more people who know them. See [Safety](08_safety.md) for what the engine does not do for you.

## How far it is

This is version 0.6.0, of January 2027.

- **You cannot install it with one line yet**, as you can our other apps. It is made for Blood 0.0.25, and our build machines work with a newer one. Until it has moved, it is there for who has its source.
- None of our apps has it inside yet.
- Its source is not public on our Forge.

The examples in this book were all run with version 0.6.0. What you see below an example is what it said.
