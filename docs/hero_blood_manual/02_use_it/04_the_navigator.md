# The Navigator

**`hnav` is one window for the screens of all services.** Start it without anything, and it shows the services, books and apps of your Hero.

![The Navigator](../images/hnav.png)

## Open a folder

Give it a folder, and it opens what is in there: a **happ** (screens, in a folder with `happ.otoml`), or **flows** (`.hflow` files). Nothing has to be registered, imported or built first.

```bash
hnav .                                             # the folder you are in
hnav my_flows                                      # a folder with flows
hnav ~/hero/code/blood_planner/services/hero_planner/happs2/planner    # one happ
```

## What you get

| You open | You see |
|---|---|
| a folder with `happ.otoml` | that happ, at once |
| a folder with flows, happs or screens in it, at most 7 folders deep | a list. Press one to start it |
| one `.hflow` file | its folder, with that flow picked |
| a book: a folder with `booklet.toml` or `.collection_docs` | the book |

Flows run on `hero_reflex`, and the screens call the services of this Hero, so those have to run.

## Run flows

1. Pick a flow. `hnav` lets hero_reflex check it, and shows *ready*, or the file and line of what is wrong.
2. Fill in its inputs. Values that you always need go in an `inputs.toml` in the folder.
3. Press *Run*. The steps and the result show below it.

A folder with two or more numbered flows also has *Run all in order*. It stops at the first failure, and then still runs the flows from 90 on, which tidy up.

## How to sort a folder

**What belongs to one service lives in that service. All else goes in `flows/` of its repo, with one folder for each task.**

```text
<repo>/
├── services/<service>/
│   ├── happs2/<happ>/           screens for hnav; they go in the program
│   └── flows/<flow>/            one operation of this service
├── flows/<task>/                several steps that belong together
│   ├── README.md                its first title is the name in the list
│   ├── inputs.toml              values for the inputs
│   ├── 10_check.hflow
│   ├── 20_create.hflow
│   ├── 90_remove.hflow          from 90 on: tidies up, also after a failure
│   └── helpers/                 flows that the others call
└── hflow_tests/<scenario>/      the same form, for tests
```

- **The number is the order**, by its value: `2_` is before `10_`. Leave room between them, so that a new step needs no other names.
- **No number, no order.** Names without a number come after those with one, by the alphabet. Helpers are last.
- **A name that starts with `.` or `_` is passed over**, a file as well as a folder with all in it. Use `_` for what is not ready: `_30_new.hflow`, `_old/`.

## Check without a window

```bash
hnav --check .        # every happ, flow and screen below this folder; runs nothing
```

It names the file and line of each fault, and the exit code is 1 when something is wrong. Use it before a push.

## More

The whole text, with where values come from, how flows call each other, and what to do when something does not work, is in the repo of the program: `blood_navigator/docs/blood_navigator_specs/09_start_from_a_folder.md`.
