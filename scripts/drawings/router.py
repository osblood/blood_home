from manual_draw import Drawing

d = Drawing("blood_router/docs/blood_router_manual/svg/parts.svg", 960, 430, "Scripts, agents and other Heroes call the router. The router calls the services of this Hero, models and other Heroes. An app of this Hero goes straight to a service")
d.head(20, 20, "WHO CALLS")
for x, a, b in [(20, "A script, a browser", "JSON over HTTP"), (255, "An AI agent", "tools over MCP"), (490, "Another Hero", "over Mycelium"), (725, "An app of this Hero", "straight to a service")]:
    d.box(x, 54, 215, 62, a, [b])
for x in (127, 362, 597): d.line((x, 116), (x, 156))
d.box(20, 158, 685, 102, "The router: hrouter", ["finds the services, and asks each what it can do", "checks who calls, and what they may do", "makes one kind of call out of JSON, MCP and far calls"], True)
for x in (180, 430, 597): d.line((x, 260), (x, 318))
d.line((705, 209), (770, 209), (770, 318)); d.line((880, 116), (880, 318), red=False)
d.head(20, 280, "ITS DATA"); d.head(255, 280, "WHAT IT CALLS")
d.box(20, 320, 215, 82, "SQLite files", ["rights, vaults, catalog", "secrets, encrypted"]); d.box(255, 320, 215, 82, "AI models", ["in the cloud, or here", "the next when one fails"]); d.box(490, 320, 215, 82, "Another Hero", ["its services,", "as if they were here"]); d.box(725, 320, 215, 82, "Services", ["each has one socket,", "and no web server"], True)
d.save()
