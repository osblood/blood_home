# Blood OS: home

**Parts of Hero OS, written again in the language [Blood](https://blood-lang.org).** A planner, whiteboards, an office suite, mail, a store for repositories, a maker of books, an agent, and the router and proxy that hold them together.

Website: [bloodos.twin.tf](https://bloodos.twin.tf/). This repo has what concerns all of them: the manual, plans and issues.

| Read | |
|---|---|
| [Why we made this](docs/hero_blood_manual/01_welcome/01_why_we_made_this.md) | the story |
| [Quick start](docs/hero_blood_manual/01_welcome/03_quick_start.md) | from an empty Ubuntu to a running service |
| [Blood and Rust, measured](docs/hero_blood_manual/05_results/01_blood_and_rust.md) | the results, also where Rust is better |
| [All repos](docs/hero_blood_manual/06_community/02_the_repos.md) | which repo makes which program |
| [Join in](docs/hero_blood_manual/06_community/01_contribute.md) | questions, bugs, code |

The whole manual in one file: [ebook](ebook/hero_in_blood-ebook.html) or [PDF](ebook/hero_in_blood.pdf). To make them again:

```bash
hdocs build docs/hero_blood_manual -f ebook,pdf -o ebook --output-name hero_in_blood --strict --no-publish
```

Two smaller books: [working on the repos](docs/blood_home_manual/01_overview.md), and [get and build programs](docs/programs_manual/01_download.md).

## State

**Our first test platforms are Linux and macOS, and no others for now.** Linux means an Intel or AMD processor, macOS means a Mac with Apple Silicon. Windows, phones and other machines do not work yet. They will come very fast.

Blood is pre-alpha, and so is this. Since 30 December 2026 the flow service `hreflex` runs one of our own Heroes; the rest runs on our development machine. The router in Blood does the work on that Hero too, since the same day; `hero_proc` is still the one in Rust. See [Where it stands](docs/hero_blood_manual/01_welcome/05_where_it_stands.md).

## Who and what

Blood and blood-web are made by [Anomaly](https://anoma.ly), and PoraUI by [Porabuild](https://porabuild.com). We are not affiliated with them.

Apache License 2.0. Copyright 2026 Incubaid NV, Belgium. Work happens on the branch `development`.
