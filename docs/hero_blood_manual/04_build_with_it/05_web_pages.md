# Web Pages with blood-web

**A service can make web pages too, without a web server in it.** [blood-web](https://github.com/anomalyco/blood-web) writes the HTML, and `blood_proxy` brings it to the browser.

![How a web page reaches a browser](../svg/08_web_pages.svg)

> blood-web is made by Anomaly, the makers of Blood, under the MIT licence. They call it experimental and very early, and say not to rely on it. We use one fixed commit, and tried it with all its own tests on Blood 0.0.28.

## A page

Take it in, in `package.blood`:

```blood
Dep { name: "web", source: .Git {
    url: "https://github.com/anomalyco/blood-web.git",
    rev: "0d84474afe4b0c062e522461d82d74a4041ed02d",
    path: "pkg/web",
} }
```

And write a page:

```blood
priv fn home() -> str {
    web.page(web.Head { title: "Notes" }) { v =>
        v.main { v =>
            v.h1 { v => v.text("Notes") }
            v.p { v => v.text("Written in Blood, and sent as plain HTML.") }
        }
    }
}
```

What comes out is only HTML. There is no script in it, so it is there at once, also on an old phone.

## Answer with it

The library `webrpc` in `blood_lib` turns a web request into an ordinary call. Your service has one more domain, `http`, and gives a reply:

```blood
priv layer Web: webrpc.Site {
    fn answer(ask: webrpc.Ask) -> webrpc.Reply fails { rpcbin.Fault } {
        match ask.path {
            "/" => webrpc.html(home())
            _ => webrpc.not_found()
        }
    }
}
```

The library does the rest: files from a folder, forms, large answers in parts, live events. It has no byte ranges and no WebSockets.

## Open a door

```bash
hproxy listen [::]:8080                 # let visitors in, now and at each start
hproxy open notes.localhost www_notes   # a name, and the service behind it
hproxy doors                            # what is open
hproxy check                            # what does not work
```

`hproxy folder NAME DIR` opens a door to plain files.

> **Careful.** `[::]:8080` listens on every network that this machine is on. The proxy has no certificates of its own at the time of writing, so put a gateway with `https` before it when the page is for the internet.

## To read further

- `blood_publisher` serves the books of a Hero in this way.
- `www_blood_os`, the website of Blood OS, is made with blood-web and is one service like the others.
