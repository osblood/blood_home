from manual_draw import Drawing
S = "blood_lib/docs/blood_lib_manual/svg/"

d = Drawing(S + "parts.svg", 960, 500, "The apps are on top, the libraries they share are in the middle, and the language Blood is below")
d.head(20, 20, "THE APPS")
for i, (a, b) in enumerate([("hpub", "serves books"), ("hdocs", "makes books"), ("hnav", "the Navigator"), ("your app", "what is special for it")]):
    d.box(20 + i * 235, 54, 215, 62, a, [b], a == "your app"); d.line((127 + i * 235, 116), (127 + i * 235, 166))
d.head(20, 134, "BLOOD_LIB")
d.frame(20, 168, 920, 226)
for i, (a, b) in enumerate([("Talk", ["rpcbin, webrpc,", "hero_link"]), ("Keep", ["store,", "foundry_rows, drive"]), ("Start and stop", ["command_line,", "builds, machine"]), ("Books", ["docgen, docbook,", "pdf_writer"]), ("Windows", ["ui_debug, docs_view,", "fonts"]), ("Schemas, flows", ["oschema, openrpc,", "flow_types, cel"])]):
    d.box(40 + (i % 3) * 300, 186 + (i // 3) * 100, 280, 82, a, b)
d.line((480, 394), (480, 426))
d.box(20, 428, 920, 52, "Blood: the language, its compiler, and its own standard library"); d.save()
