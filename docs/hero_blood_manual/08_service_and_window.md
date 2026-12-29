# Service and Window

Some programs have a window and a server. Blood keeps them apart, and the names tell you which is which.

![The service and the window](svg/05_service_vs_ui.svg)

## The rule

| Suffix | Is | Example |
|---|---|---|
| none | the **service**: the server and the command line | `hboard`, `hplanner`, `hcode`, `hoffice` |
| `_ui` | the **window** only. It never starts a server | `hboard_ui`, `hplanner_ui`, `hcode_ui` |

A repo with one program has only the plain name: `hnav`, `hpub`. The communicator has a window for each part: `hchat`, `hmail`, `hcal`, `hcontacts`.

Never `_server`, `_app` or `_client`. Those were the old names; `hlab apps clean` removes them from hero_proc.

## Why two programs

- The **service** can run without a screen, under hero_proc, on a server, for hours. It holds the data.
- The **window** is what a person sees. It is opened when wanted and closed again. It holds no data of its own.
- Other Heroes, scripts and agents call the service. They do not need the window.

So the service has no window code and no UI package in its dependencies. The window calls the service as any client does. If the service is not running, the window says so and tells you how to start it, for example `hboard --start`.

## Each has its own folder

| Program | Folder in the repo | Built by |
|---|---|---|
| `hboard` | `server/` | `make build` |
| `hboard_ui` | `ui/` | `make build` in the window folder |

## Test a window

Programs with a window can be tested without a screen: `--debug` lets a test, or an agent, see the window and use it. The details are in the skill `blood_ui_debug`. Headless capture and the test harness are in `blood_ui_testing`.

## Which one you need

| You want | Run |
|---|---|
| a Hero that keeps data and answers calls | `hboard --start` |
| to look at a board and click on it | `hboard_ui` |
| a board for a script | the service, and call it (chapter 9) |
