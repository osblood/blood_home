# The Organisation

Every Blood repo lives in the `blood_code` organisation on the Forge: `forge.ourworld.tf/blood_code/<repo>`. Each one is cloned to `~/hero/code/<repo>`, on the branch `development`.

![The blood_code organisation](svg/02_org_map.svg)

## Programs and their names

A program that a person or a service runs is named with a short **`h`** prefix. The exceptions today are `blood_buildmaster` and `blood_agent`, which keep their full names. The rules are the same for all the others:

- The **service** has the plain name: `hboard`, `hplanner`, `hbiz`, `hcode`, `hfoundry`, `hoffice`, `hlab`, `hpub`.
- The **window** has the suffix `_ui`: `hboard_ui`, `hplanner_ui`.
- A repo with several parts gets one name for each: the communicator has `hcommunicator` (the service) and `hchat`, `hmail`, `hcal`, `hcontacts` (windows).
- **Never** `_server`, `_app` or `_client`, in the file name or in hero_proc.

The name in hero_proc is the name of the program file. The socket, the data folder and the rights keep the name of the service, such as `blood_whiteboard`, because other Heroes know it by that name.

## The table

| Repo | Programs in ~/hero/bin | What it is |
|---|---|---|
| `blood_lab` | `hlab`, `hlab_ui` | The Hero workstation tool, and its window. Installs and builds the rest |
| `blood_planner` | `hplanner`, `hplanner_ui` | Projects, boards, plans, money and time |
| `blood_business` | `hbiz`, `hbiz_ui` | Customers, deals, contracts, invoices, books and people |
| `blood_code` | `hcode`, `hcode_ui` | Repos, files, git, jobs, skills and scratchpads |
| `blood_foundry` | `hfoundry`, `hfoundry_ui` | Repositories with their whole history in one file |
| `blood_navigator` | `hnav` | The Navigator: opens the screens of services, and folders with happs or flows (chapter 11) |
| `blood_whiteboard` | `hboard`, `hboard_ui` | Whiteboards: items, connectors, comments, votes, versions |
| `blood_office` | `hoffice` | Word, Excel and PowerPoint files, for people and agents |
| `blood_communicator` | `hcommunicator`, `hchat`, `hmail`, `hcal`, `hcontacts` | Contacts, calendar, messages |
| `blood_publisher` | `hpub` | Finds the books in your repos and publishes them as web pages |
| `blood_buildmaster` | `blood_buildmaster` | Builds Blood programs and books |
| `blood_doc_generator` | `hdocs`, `hdocs_ui` | Books from folders of Markdown |
| `blood_agent` | `blood_agent` | The one agent for all work |
| `blood_reflex` | `hreflex` | `hero_reflex` in Blood, beside the Rust one |
| `blood_router` | `hrouter` | `hero_router` in Blood, beside the Rust one |
| `blood_oschema` | `hoschema` | The generator: schemas to Blood code, client and server |
| `blood_lib` | none | The shared libraries every repo uses |
| `blood_skills` | none | Agent skills for Blood |
| `blood_home` | none | This manual, and the overview of the repos |
| `blood_release` | none | Packages with a minimal local Hero |
| `blood_freeflow` | none | The specification of Freeflow in Blood |

## Which repo to start with

- To **use** the platform: `blood_lab`, then the services you need.
- To **write** a service: `blood_oschema` (the generator), `blood_lib` (the libraries), and `blood_planner` as the example of a whole service.
- To **read** the rules: `blood_skills`, and this manual.

The machine-readable list of programs is in `blood_lab`: `hlab apps names`. The list with the old names is there too, so that `hlab apps clean` can remove them.
