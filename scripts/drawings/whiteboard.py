from manual_draw import Drawing
S = "blood_whiteboard/docs/blood_whiteboard_manual/svg/"

d = Drawing(S + "parts.svg", 960, 510, "Every window sends its steps to one service. The service checks who you are, numbers each step, keeps it, and tells the other windows")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 82, "Your window: hboard_ui", ["draws the board", "keeps nothing itself"]); d.box(335, 54, 290, 82, "The windows of others", ["you see their pointers", "and what they do"]); d.box(650, 54, 290, 82, "An agent or a script", ["makes the same calls", "as the window"])
for x in (165, 480): d.line((x, 136), (x, 186))
d.line((795, 136), (795, 206), (622, 206))
d.box(20, 188, 600, 122, "The service: hboard", ["1. asks the router who calls, and looks at your role", "2. writes the whole step, or nothing of it", "3. gives the board its next number", "4. tells the other windows that there is something new"], True)
d.box(660, 228, 280, 82, "hero_router", ["says who calls", "opens a session"]); d.line((620, 269), (658, 269), red=False)
d.line((300, 310), (300, 360))
d.head(20, 328, "ON YOUR HERO"); d.head(660, 328, "TO TAKE AWAY")
d.box(20, 362, 600, 122, "One SQLite file", ["boards, items and connectors", "comments, votes and reactions", "who may see what", "versions to go back to"])
d.box(660, 362, 280, 122, "A board as a file", ["a program that makes it", "again on any Hero, run by", "hero_reflex. Or JSON"]); d.line((620, 423), (658, 423), red=False)
d.save()
