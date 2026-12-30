# One Binary for Each Service

**A service is one file.** Its server, its command line, its schemas, its screens and its flows are all in it. Copy it to another machine, start it, and it works.

![One binary for each service](../svg/05_one_binary.svg)

## Look inside

```bash
hplanner --version      # who are you
hplanner --meta         # what do you carry
```

`--meta` lists every file that is in the program, with its size. For `hplanner` that is its happs and the schemas of its domains, packed to 128 KB.

## Why it matters

| Without it | With it |
|---|---|
| the server and its description can be of different versions | they are in one file, so they always fit |
| a screen has to be installed beside the service | the Navigator asks the service for it |
| the router needs the source code to know the methods | it asks the service |
| an update is many files | an update is one file, put in place in one step |

## How it gets in

The folder `services/<name>/` in the repo is what goes in. `make gen` packs it with zstd, writes a list with a BLAKE3 hash for each file, and the compiler takes it into the program. You do nothing for it.

```text
services/<name>/
├── service.otoml          who it is
├── oschemas/<domain>/     what can be called, and what is stored
├── happs/, happs2/        its screens
└── flows/                 its flows
```

## The same commands everywhere

Since the command line is in the same file, each service can start, stop and explain itself: `--start`, `--status`, `--logs`, `--health`. See [The Command Line](../02_use_it/03_the_command_line.md).
