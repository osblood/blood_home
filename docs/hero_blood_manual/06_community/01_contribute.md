# Join In

**You are welcome, with a question, a bug, a page that is unclear, or code.** You do not have to know Hero, and nobody knows Blood for long.

## Good first steps

| You like | Try this |
|---|---|
| to try things | the [quick start](../01_welcome/03_quick_start.md), and tell us where it stopped |
| words | read a page of this manual, and mend what you did not understand |
| Macs | run `hoffice` or `hnav` on Apple Silicon. macOS is one of our first two test platforms, and each report helps |
| libraries | take one from [blood_lib](https://forge.ourworld.tf/blood_code/blood_lib): SQLite rows, a PDF writer, a command line, pages. Say what is missing for you |
| speed | run our measurements on a quiet machine |
| to build | make a small service, and show it |

## Where to go

- **The website of Blood OS:** [bloodos.twin.tf](https://bloodos.twin.tf/).
- **Code and issues of Blood OS:** [forge.ourworld.tf/blood_code](https://forge.ourworld.tf/blood_code). Everybody can read it. What concerns all repos goes in the issues of `blood_home`.
- **Blood itself:** [blood-lang.org](https://blood-lang.org), [the repo](https://github.com/anomalyco/blood) and [the Discord](https://discord.gg/blood-lang).
- **PoraUI:** [porabuild.com](https://porabuild.com/poraui) and [the repo](https://github.com/Porabuild/PoraUI).

Is it a fault in Blood or in PoraUI? Then report it there, with a small example. When you are not sure, ask us first: it may be our own.

## A good bug report

1. What you did, as commands that somebody can copy.
2. What you saw, and what you had expected.
3. `<program> --version`, and your system.

Take names, addresses and keys out of it. The Forge is public.

## Change some code

```bash
hlab repo pull blood_planner && cd ~/hero/code/blood_planner
make setup && make build && make test
```

- Work happens on the branch `development`.
- `make check` has to be good, and a change comes with its test.
- Small changes go in fast. For a large one, open an issue first, so that nobody does the work twice.
- Do not edit `lib/` or `gen/` in a repo: they are made. A library lives in `blood_lib`.
- Do you work with an agent? Give it the [skills](https://forge.ourworld.tf/blood_code/blood_skills). Read what it made before you send it.

## Licence

All of it is under the **Apache License 2.0**. Copyright 2026 Incubaid NV, Belgium. You may use, change and sell it, also in closed products, when you keep the notices. What you send in is under the same licence.

Work of others keeps its own licence: PoraUI is Apache 2.0 by Porabuild, blood-web is MIT by Anomaly, and the fonts and zstd in `blood_lib` name theirs in the file `NOTICE`.
