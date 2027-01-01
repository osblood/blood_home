from manual_draw import Drawing
S = "blood_code/docs/blood_code_manual/svg/"

d = Drawing(S + "parts.svg", 960, 540, "The windows and network drives ask one service. It reads your repositories itself, and gives long work to hero_proc")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "The window: hcode_ui", ["the whole workbench"]); d.box(335, 54, 290, 62, "The Navigator: hnav", ["the same work, in a tab"]); d.box(650, 54, 290, 62, "Any app that opens folders", ["a network drive, WebDAV"])
d.line((165, 116), (165, 226)); d.line((480, 116), (480, 226)); d.line((795, 116), (795, 146))
d.box(650, 148, 290, 62, "hero_router", ["makes the drive of it"]); d.line((795, 210), (795, 226))
d.head(20, 194, "YOUR HERO")
d.box(20, 228, 920, 82, "The service: hcode", ["lists, reads, edits, searches and compares. Knows skills, contexts and schemas", "only for this Hero and its admins. A drive has a key of its own"], True)
for x in (210, 360, 600, 835): d.line((x, 310), (x, 366))
d.head(20, 334, "WHAT IT WORKS ON")
d.box(20, 368, 210, 122, "Your code folder", ["repositories in Git,", "on your disk, as", "they are"], True); d.box(255, 368, 210, 122, "Foundry", ["repositories there.", "Each save is a", "commit"]); d.box(490, 368, 220, 122, "hero_proc", ["pull, push, build", "and scripts, as jobs", "that go on without", "the window"]); d.box(735, 368, 205, 122, "One SQLite file", ["tags, contexts,", "agent tools, and", "what you hid"])
d.text(480, 520, "Your files stay where they are. Every other tool sees them too.", 14, middle=True)
d.save()
