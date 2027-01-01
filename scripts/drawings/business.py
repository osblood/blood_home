from manual_draw import Drawing
S = "blood_business/docs/blood_business_manual/svg/"

d = Drawing(S + "parts.svg", 960, 600, "The window, the Navigator and agents call one service. All parts of the company are in one store, so a deal, its invoice and the books are linked")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "The window: hbiz_ui", ["has a form for every method"]); d.box(335, 54, 290, 62, "The Navigator: hnav", ["the same data, in a tab"]); d.box(650, 54, 290, 62, "An agent", ["same methods, same rules"])
for x in (265, 480, 795): d.line((x, 116), (x, 166))
d.head(20, 134, "ONE SERVICE: HBIZ")
d.frame(20, 168, 920, 262)
d.box(40, 186, 880, 62, "Each call", ["is this person allowed? Then all of it is written, or nothing"], True)
d.line((480, 248), (480, 274))
d.box(40, 276, 280, 62, "Customers", ["companies, people, notes"]); d.box(340, 276, 280, 62, "Sales", ["deals, quotes, orders"]); d.box(640, 276, 280, 62, "Invoices", ["sent, paid, late"])
d.box(40, 350, 280, 62, "Books", ["double entry, bank, VAT"]); d.box(340, 350, 280, 62, "Shares and contracts", ["who owns what"]); d.box(640, 350, 280, 62, "Team and calendar", ["pay, leave, meetings"])
d.line((240, 430), (240, 478))
d.head(20, 446, "WHERE THE DATA IS"); d.head(500, 446, "FROM ELSEWHERE")
d.box(20, 480, 440, 102, "On your Hero", ["SQLite: the working copy, quick", "Foundry: the rows, kept", "one store for all thirteen parts"], True)
d.box(500, 480, 440, 102, "When you want it", ["European Central Bank: exchange rates", "the planner: projects and tasks of a", "customer. The window asks for these"]); d.line((720, 430), (720, 478), red=False)
d.save()
