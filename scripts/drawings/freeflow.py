from manual_draw import Drawing
S = "blood_freeflow/docs/blood_freeflow_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "The window on your computer shows a space. Freeflow on your Hero keeps the space and runs its components. Each component calls its own service")
d.head(20, 20, "ANY COMPUTER OF YOURS")
d.box(20, 54, 440, 62, "The window: hfreeflow_ui", ["shows a space, sends what you press"], True); d.box(500, 54, 440, 62, "hero_router", ["holds your key, knows your Heroes"])
d.line((460, 85), (498, 85)); d.line((720, 116), (720, 166))
d.head(20, 134, "YOUR HERO"); d.frame(20, 168, 920, 372)
d.box(40, 186, 880, 62, "hero_router", ["says who is calling"])
d.line((480, 248), (480, 274))
d.box(40, 276, 590, 82, "Freeflow: hfreeflow", ["keeps your spaces and each step that you do", "runs the components, and tells every window what changed"], True)
d.box(670, 276, 250, 82, "One SQLite file", ["spaces, sessions, steps"]); d.line((630, 317), (668, 317), red=False)
d.text(40, 392, "A space for the house, with three components:", 14)
for x in (170, 480, 790): d.line((x, 400), (x, 424))
d.box(40, 426, 260, 94, "The planner", ["open at your to-dos"]); d.box(350, 426, 260, 94, "Business", ["open at your bills"]); d.box(660, 426, 260, 94, "Another service", ["when you chose it", "for this space"])
d.save()
