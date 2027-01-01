from manual_draw import Drawing
S = "blood_oschema/docs/blood_oschema_manual/svg/"

d = Drawing(S + "parts.svg", 960, 520, "You write the schema and the methods. hoschema and the libraries make the rest. The result is one app that others call")
d.head(20, 20, "YOU WRITE"); d.head(345, 20, "MADE FOR YOU"); d.head(670, 20, "IN THE LIBRARIES")
d.box(20, 54, 265, 82, "The schema", ["the things, and what", "can be asked"], True)
d.box(345, 54, 265, 82, "hoschema", ["reads it, and writes", "code of it"], True)
d.line((285, 95), (343, 95))
d.box(345, 176, 265, 102, "The declarations", ["types, client, list of", "methods, storage,", "documents"])
d.line((477, 136), (477, 174))
d.box(20, 176, 265, 102, "The methods", ["what the service does", "hoschema never changes", "this file"], True)
d.box(670, 54, 270, 224, "rpcbin and store", ["rpcbin packs, sends, and", "checks who may call", "", "store keeps the rows,", "finds them, and checks", "what is written"])
for x in (152, 477, 805): d.line((x, 278), (x, 316))
d.box(20, 318, 920, 62, "Your service", ["one program, with its schema inside"], True)
d.line((315, 428), (315, 382)); d.line((805, 380), (805, 428))
d.box(20, 430, 590, 70, "Who calls it, through hrouter", ["apps in Blood or Rust, browsers and agents"]); d.box(670, 430, 270, 70, "SQLite", ["the rows, on your disk"]); d.save()
