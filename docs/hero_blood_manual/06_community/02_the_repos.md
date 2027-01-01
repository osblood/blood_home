# The Repos

**Almost all code is public, at [forge.ourworld.tf/blood_code](https://forge.ourworld.tf/blood_code).** Of our newest apps you can get the program, and not the code yet: see the end of this page. Each repo is one thing: a service, a tool or a library. On your machine they lie beside each other in `~/hero/code`.

## Services

| Repo | Apps | What it is |
|---|---|---|
| [blood_planner](https://forge.ourworld.tf/blood_code/blood_planner) | `hplanner` | Projects, boards, plans, money and time |
| [blood_business](https://forge.ourworld.tf/blood_code/blood_business) | `hbiz` | Customers, deals, contracts, invoices, books and people |
| [blood_communicator](https://forge.ourworld.tf/blood_code/blood_communicator) | `hcommunicator`, `hmail`, `hchat`, `hcal`, `hcontacts` | Contacts, calendar, mail and messages |
| [blood_whiteboard](https://forge.ourworld.tf/blood_code/blood_whiteboard) | `hboard`, `hboard_ui` | Whiteboards for several people |
| [blood_office](https://forge.ourworld.tf/blood_code/blood_office) | `hoffice` | Word, Excel and PowerPoint files |
| [blood_foundry](https://forge.ourworld.tf/blood_code/blood_foundry) | `hfoundry` | Repositories with their whole history in one file |
| [blood_code](https://forge.ourworld.tf/blood_code/blood_code) | `hcode`, `hcode_ui` | Repos, files, changes, jobs and skills |
| [blood_doc_generator](https://forge.ourworld.tf/blood_code/blood_doc_generator) | `hdocs` | Books from folders of Markdown |
| [blood_publisher](https://forge.ourworld.tf/blood_code/blood_publisher) | `hpub` | Books as web pages |
| [blood_agent](https://forge.ourworld.tf/blood_code/blood_agent) | `hagent` | The agent |

## What they stand on

| Repo | Apps | What it is |
|---|---|---|
| [blood_reflex](https://forge.ourworld.tf/blood_code/blood_reflex) | `hreflex` | Checks and runs flows |
| [blood_router](https://forge.ourworld.tf/blood_code/blood_router) | `hrouter` | Services, users and calls. In use on one of our Heroes; the others run the router in Rust |
| [blood_proc](https://forge.ourworld.tf/blood_code/blood_proc) | `hproc` | Keeps services running, does jobs, and holds the logs |
| [blood_proxy](https://forge.ourworld.tf/blood_code/blood_proxy) | `hproxy` | The way in from the web. It serves our own sites |
| [blood_indexer](https://forge.ourworld.tf/blood_code/blood_indexer) | `hindex` | Finds words in many texts, with an engine of its own |
| [blood_embedder](https://forge.ourworld.tf/blood_code/blood_embedder) | `hembed` | Texts as numbers, by what they mean, from models that run here |
| [blood_navigator](https://forge.ourworld.tf/blood_code/blood_navigator) | `hnav` | One window for all screens |

## Tools and libraries

| Repo | Apps | What it is |
|---|---|---|
| [blood_lab](https://forge.ourworld.tf/blood_code/blood_lab) | `hlab` | Installs, builds and updates the rest |
| [blood_buildmaster](https://forge.ourworld.tf/blood_code/blood_buildmaster) | `hbuildmaster` | Builds apps and books |
| [blood_oschema](https://forge.ourworld.tf/blood_code/blood_oschema) | `hoschema` | Schemas to Blood code |
| [blood_lib](https://forge.ourworld.tf/blood_code/blood_lib) | none | The shared libraries |
| [blood_skills](https://forge.ourworld.tf/blood_code/blood_skills) | none | What an agent has to know to work with Blood |
| [blood_home](https://forge.ourworld.tf/blood_code/blood_home) | none | This manual |

`poraui` there is a copy of [PoraUI](https://github.com/Porabuild/PoraUI) by Porabuild, so that a build does not depend on one place.

## In blood_lib

Libraries that you can use without the rest of Blood OS:

| Library | For |
|---|---|
| `rpcbin` | binary calls: packing, server, client, sessions, live streams |
| `command_line` | the standard commands |
| `store` | rows in SQLite |
| `webrpc` | web pages as calls |
| `pdf_writer` | PDF files, with their fonts |
| `docgen` | Markdown to books |
| `ui_debug` | see and use a window from a test |
| `cel` | expressions in CEL |
| `openrpc`, `oschema` | read schemas, write their description |
| `fonts`, `zstd` | free fonts, and the C compressor |

## Names

An app that you run has a short name with **`h`** in front. A window has `_ui` behind it. Foundry, Lab, Planner and Business have no window of their own: `hnav` shows their screens. The socket and the data keep the long name of the service, such as `blood_whiteboard`, because other Heroes know it by that name. `hlab apps list` shows both.

## The program, and not the code yet

These are new. [Install them with one line](../02_use_it/01_install.md), as all others.

| App | What it is | Manual |
|---|---|---|
| `hmeet` | Meetings: talk and show your screen | [videoconf](https://publisher.twin.tf/osblood/videoconf/) |
| `hacp` | One place to start and follow your coding agents | [acp](https://publisher.twin.tf/osblood/acp/) |
| `haibroker` | One place for all your AI models, with limits and costs | [aibroker](https://publisher.twin.tf/osblood/aibroker/) |
| `hledger` | A blockchain for a group that knows its members. A prototype | [ledger](https://publisher.twin.tf/osblood/ledger/) |
| `hbuilder` | One builder of the farm | [builder](https://publisher.twin.tf/osblood/builder/) |
| `bloodscript` | A small language for rules in an app. It cannot be installed yet | [bloodscript](https://publisher.twin.tf/osblood/bloodscript/) |
