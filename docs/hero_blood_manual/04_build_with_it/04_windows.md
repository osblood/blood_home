# Windows with PoraUI

**[PoraUI](https://porabuild.com/poraui) gives Blood 82 ready components: buttons, tables, charts, dialogs, pickers.** It is made by Porabuild, is open under Apache 2.0, and draws on the graphics card. The windows of Blood OS are made with it.

## A new window

```bash
cd ~/hero/code
blood_lib/scripts/new_window.sh my_app my_app
cd my_app && make build
target/my_app            # on a desktop
```

This is a small program that greets you, with the plain `ui` toolkit of Blood. The first `make` on Linux also gets the libraries for windows, about 500 MB in `~/.local/blood-ui`.

## Add PoraUI

Name its four packages in `workspace.blood`. `make` takes them from the repo `poraui` beside yours:

```blood
members: ["my_app", "lib/rpcbin", "lib/command_line", "lib/ui_debug_api", "lib/ui_debug",
          "lib/poraui_core", "lib/poraui_theme", "lib/poraui", "lib/poraui_scene"]
```

And say in `my_app/package.blood` what the program uses:

```blood
Dep { name: "poraui.core" }
Dep { name: "poraui.theme" }
Dep { name: "poraui" }
```

## The whole program

```blood
namespace my_app

@derive(Copy) enum Msg { Save }

struct State { theme: poraui.theme.Theme, saved: bool = false }

fn draw(s: State, mut v: ui.View<Msg>) {
    let t = s.theme
    poraui.page(mut v, "page", t) { mut v =>
        poraui.button(mut v, "save", if s.saved { "Saved" } else { "Save" }, t,
                      poraui.Button { icon: .Some(.Check) }, Msg.Save)
    }
}

fn on(mut s: State, move msg: Msg, move cmds: ui.Cmds<Msg>) -> ui.Cmds<Msg> {
    match msg { .Save => s.saved = !s.saved }
    move cmds
}

pub fn main() -> u8 {
    provide { std.sys.Host, ui.WindowHost, std.tasks.PoolTasks } {
        let about = command_line.About { name: "my_app", version: "0.1.0", line: "One button", serves: false, window: true }
        if command_line.standard(about, std.os.args()) is .Some(code) { return code }
        ui_debug.run("My App", 360.0, 240.0, State { theme: poraui.theme.Theme.skin(.Dark, .Default) }, draw, on)
    }
}
```

There are three parts, and no more:

- **State** is all that the window knows.
- **`draw`** makes the picture from the state. It changes nothing.
- **`on`** gets a message, such as a click, and changes the state. Then `draw` runs again.

## Let a test click on it

`ui_debug.run` is the only difference with a normal window. With it, `--debug` draws the window in memory and lets a test in:

```bash
target/my_app --start --debug test_one
```

```python
import os, sys
sys.path.insert(0, os.path.expanduser("~/hero/code/blood_lib/testing"))
from blood_ui import Ui

with Ui() as ui:
    ui("ui_click", window="test_one", on="Save")
    assert "Saved" in ui("ui_elements", window="test_one")
```

```bash
target/my_app --stop --debug test_one
```

The same tools work for an agent: it can take a picture, read what is on the screen, click and type. `make claude` in a repo with a window shows how to give them to Claude Code. Nobody can do this to a window that was started without `--debug`.

## When the window has a service

- Call it from another task, never from `draw`: a window that waits is a window that hangs. `ui_debug.run_with` has a place for answers that come in later.
- Keep nothing in the window that you want to have tomorrow. That belongs in the service.

Examples to read: `blood_whiteboard/ui` and `blood_planner/ui`. They still use the older name of PoraUI in their code, `hero`.
