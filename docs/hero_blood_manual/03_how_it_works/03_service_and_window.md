# Service and Window

**The service holds the data. The window shows it.** They are two apps, and the name says which is which.

![The service and its window](../svg/06_service_and_window.svg)

## The names

| Suffix | Is | Example |
|---|---|---|
| none | the **service**: the server and the command line | `hboard`, `hplanner`, `hcode` |
| `_ui` | the **window** only. It never starts a server | `hboard_ui`, `hvoice_ui` |

`hnav` is only a window. It also shows the screens that a service carries, its happs. Foundry, Lab, Planner, Business and Code have only those, and no `_ui` app: `hnav --app blood_foundry/foundry`, `hnav --app blood_lab/lab`, `hnav --app hero_planner/planner`, `hnav --app blood_business/business`, `hnav --app blood_code/code`.

`hoffice` is both in one: the document that you see is the one that an agent edits. The communicator has a window for each part: `hchat`, `hmail`, `hcal`, `hcontacts`.

## Why two

- The service runs day and night, on a server too. It needs no screen.
- You open a window when you want one, and close it again. Nothing is lost.
- Other Heroes, scripts and agents use the service without the window.

## A window can be tested

Start a window with `--debug NAME`, and it is drawn in memory. A test, or an agent, can then see it, click in it and type. [Windows with PoraUI](../04_build_with_it/04_windows.md) shows how.
