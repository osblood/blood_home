from manual_draw import Drawing
S = "blood_planner/docs/blood_planner_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "You, the Navigator and agents ask one service. It keeps the rows and works out what is late. Another Hero has a copy of a project that you share")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 190, 62, "hplanner_ui", ["a window of its own"]); d.box(225, 54, 190, 62, "The Navigator", ["the same pages"]); d.box(430, 54, 190, 62, "An agent", ["the same calls"])
for x in (160, 320, 525): d.line((x, 116), (x, 166))
d.head(20, 134, "YOUR HERO"); d.head(680, 134, "ANOTHER HERO")
d.frame(20, 168, 600, 372)
d.box(40, 186, 560, 122, "The planner: hplanner", ["projects, boards, plans, people, money, to-dos", "Works out each time that you look: what is late, what", "moves because of it, which risk has no answer, and", "what it will cost in the end"], True)
d.box(680, 186, 260, 122, "Their planner", ["a copy of the project", "that you share. They work", "on when you are off, and", "send the changes later"])
d.line((678, 225), (602, 225)); d.line((600, 270), (678, 270))
d.line((175, 308), (175, 356)); d.line((465, 308), (465, 356), red=False)
d.box(40, 358, 270, 82, "SQLite", ["the working copy,", "for quick answers"]); d.box(330, 358, 270, 82, "blood_doc_generator", ["makes a report:", "PDF, Word, ebook"])
d.line((175, 440), (175, 456)); d.box(40, 458, 560, 62, "Foundry", ["the rows, kept. Also the code that a card points to"])
d.save()
