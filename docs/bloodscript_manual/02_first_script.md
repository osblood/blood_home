# Your First Script

**Write a file that ends in `.bs`, and run it with `bloodscript`.**

## One line

```sh
bloodscript -e '6 * 7'
```

```out
42
```

`-e` runs what stands behind it, and shows the answer.

## A file

Save this as `hello.bs`:

```bs
let who = "world"
let year = 2026
print("hi ${who}, next year is ${year + 1}")
```

Run it with `bloodscript hello.bs`:

```out
hi world, next year is 2027
```

A file shows only what you `print`.

## Words for a script

What stands behind the name of the file goes to the script. `args()` gives it, as a list of texts: `bloodscript order.bs monday` gives `["monday"]`.

## Type, and see the answer

`bloodscript` without anything lets you type line by line. It remembers what you made before.

| You type | It does |
|---|---|
| `:vars` | shows your variables |
| `:help` | shows the help |
| `:quit` | stops |

## All ways to start it

| Command | What it does |
|---|---|
| `bloodscript FILE.bs WORDS...` | runs a file |
| `bloodscript -` | runs what comes in from another program |
| `bloodscript -e 'TEXT'` | runs this text |
| `bloodscript --check FILE.bs` | only looks whether it is right, and runs nothing |
| `--max-steps N` | stops after N steps |
| `--max-memory N` | stops above N bytes |
| `bloodscript --version`, `--help` | which version, and the help |

On Linux and a Mac a script can also start by itself: put `#!/usr/bin/env bloodscript` on its first line, and do `chmod +x hello.bs`.
