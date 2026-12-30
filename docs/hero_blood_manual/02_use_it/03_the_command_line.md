# The Command Line

**Every program has the same standard commands, with the same meaning and the same exit codes.** Learn them once, for people, scripts and agents.

![The life of a service](../svg/04_service_life.svg)

## The standard commands

| Command | Does |
|---|---|
| none, `--help` | prints the help |
| `--server` | runs the server in the foreground. hero_proc and `make run-fg` use it |
| `--register` | tells hero_proc how to run it. Starts nothing |
| `--start [WORDS]` | registers, starts, and waits until it answers. Words after it go to the program |
| `--stop` | stops, and waits until it is gone. Also fine when it was not running |
| `--restart` | stop and start, so a new program file is used |
| `--status` | does it run: `0` yes, `3` no |
| `--list` | everything this program runs: the service and its windows for tests |
| `--logs [-n 200] [-f]` | the last lines, or follow them |
| `--delete` | stops it and takes it out of hero_proc. Data and program stay |
| `--health` | asks the running service: `blood_whiteboard is well` |
| `--version`, `--info` | name, version and commit |
| `--meta` | which schemas, screens and flows are in the program, as JSON |
| `--screen` | with `--start`: in `screen`, also when hero_proc answers |
| `--debug [NAME] [--visible]` | only for programs with a window: tests and agents can see and use it |

`--status`, `--list`, `--health`, `--version` and `--info` take `--json`.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | good |
| `1` | failed |
| `2` | wrong command |
| `3` | `--status` says it does not run |

## Example

```bash
hboard --status          # hboard: running, in hero_proc      (exit 0)
hboard --health          # blood_whiteboard is well
hboard --info --json     # {"name":"blood_whiteboard","version":"0.1.0","commit":"…","language":"blood"}
hboard --logs -n 50
hboard --restart
```

## Commands of the service itself

A service can add commands for people, for example `hproxy doors` or `hpub list`. The service's own commands have no `--`, and the standard ones do. Such a command calls the running server over `rpc_bin.sock`. It does not open the data itself.

## Where they come from

The standard commands are one library, `command_line` in `blood_lib`. A program calls it first, so they are the same everywhere. Change them there, never in a repo.

## How a program reaches hero_proc

`hboard --start` asks hero_proc to run the program file at its own path, with `--server`. The name in hero_proc is the name of the program file: `hboard`. An old entry with a different name is removed by `--start`, `--restart`, `--stop` or `--delete`.

When hero_proc does not answer, the program is started in `screen` instead. `--status` says so. Such a program is not restarted after a failure or a reboot. `screen -r blood.<name>` shows it, and its log is in `$PATH_VAR/command_line/<name>.log`.
