from manual_draw import Drawing

d = Drawing("blood_reflex/docs/blood_reflex_manual/svg/parts.svg", 960, 540, "You ask, or you write a flow. A model may draft it, the compiler checks it, and then Reflex runs it on your services without a model")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You", ["in the Navigator"]); d.box(335, 54, 290, 62, "A script or an agent", ["through the router"]); d.box(650, 54, 290, 62, "The clock", ["a schedule, inside Reflex"])
d.line((165, 116), (165, 164)); d.line((480, 116), (480, 164)); d.line((795, 116), (795, 164))
d.head(335, 126, "HREFLEX"); d.frame(20, 166, 920, 124)
d.box(40, 184, 260, 88, "Write", ["by hand, or from a question", "in plain words"]); d.box(350, 184, 260, 88, "Check", ["the compiler makes a plan,", "or says what is wrong"], True); d.box(660, 184, 260, 88, "Run", ["what can go side by side", "does, each step is kept"], True)
d.line((300, 228), (348, 228)); d.line((610, 228), (658, 228))
d.head(20, 326, "WHAT IT CALLS")
d.box(20, 360, 290, 62, "A model, by the router", ["only to write and to judge"]); d.box(335, 360, 290, 62, "The router", ["what each method takes"]); d.box(650, 360, 290, 62, "Your services", ["do the work of each step"])
for x in (230, 480, 795): d.line((x, 290), (x, 358))
d.head(20, 444, "ITS DATA"); d.box(20, 478, 920, 42, "One SQLite file: flows, plans, runs, schedules"); d.line((640, 290), (640, 476))
d.save()
