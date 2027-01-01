# Overview

**`blood_code`, our group on the Forge, holds the apps of Hero OS, written in Blood.** Hero OS is all of them together, and in Blood we call it Blood OS. The manual *Blood OS*, in this same repo, says what it is, how to install it and what we measured. This small book is for who works on the repos.

The list of all repos, with their apps, is in one place: *The Repos* in that manual.

## Why there are so many repos

Each repo is one thing: a service, a tool or a library. So you can build, test and change one without the others. The price is that they have to agree on how they look and how they talk. That is what this book is about.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="From a contract to a service, and what the repos share" -->
![The contract, hoschema, the service, and the shared repos](svg/parts.svg)

1. A service begins with its **contract**: a schema that says what there is and what can be called.
2. `hoschema` makes the types, the client and the list of methods from it. You write what the methods do.
3. What comes out is **one file**: the server, its commands and its screens.
4. Libraries, skills and these manuals are repos too. All lie beside each other in `~/hero/code`.

## What makes it different

- **Callers cannot tell Blood from Rust.** Most contracts are those of the services in Rust, so we can compare the two on the same work.
- **All repos have the same Makefile**, with the same names for the same things.
- **Every book begins in the same way.** See [Write a manual](03_write_a_manual.md).

## Contracts

A contract is the folder `services/<service>/`: the schemas, the screens and the flows. Most services have the contract of the one in Rust, so either can stand in for the other.

| Repo | Contract in `services/` | Comes from |
|---|---|---|
| blood_planner | `hero_planner` | Rust |
| blood_business | `hero_business` | Rust |
| blood_foundry | `hero_foundry`, and a small one of its own | Rust |
| blood_code | `hero_code` | Rust, without slides; the domain `git` is changed here |
| blood_reflex | `hero_reflex` | Rust |
| blood_router | `hero_router` | Rust |
| blood_proxy | `hero_proxy` | Rust |
| blood_office | `blood_office` (served), `hero_office` (not served) | its own |
| blood_whiteboard, blood_communicator, blood_agent, blood_doc_generator, blood_publisher, blood_buildmaster, blood_lab | the name of the repo | its own |
| blood_oschema | `hero_proc`, to test with | Rust |

- For a contract from Rust, the Rust repo stays the source. Copy it again when it changes, and do not edit the copy.
- A service in Blood speaks binary RPC only. hero_router translates for browsers and for other Heroes.
- blood_foundry reads and writes the same file format as hero_foundry.

## Reaching a Blood service

hero_router finds a service by its socket, and asks it for its definitions. In `hero_repo.toml` the `[[services]]` entry has `purpose = ["rpc"]` and `sockets = []`. Do not declare `rpc_bin` there: the router then looks for a service with another name.

## How far it is

Blood is pre-alpha and changes often. Since 30 December 2026 `hreflex` runs one of our own Heroes in place of the service in Rust. What was tried and measured is in the manual of each repo, and together in *Blood OS*.
