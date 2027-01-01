from manual_draw import Drawing
S = "blood_ledger/docs/blood_ledger_manual/svg/"

d = Drawing(S + "05_parts.svg", 960, 560, "Your app calls the router as any service. The router signs, the nodes agree on the order, and every node runs the same apps with the same rows")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "A window", ["in the Navigator"]); d.box(335, 54, 290, 62, "An app or an agent", ["calls it as any service"]); d.box(650, 54, 290, 62, "You, at the command line", ["JSON, one line"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 920, 62, "Your router", ["signs the call with two keys, guards your limits, takes the fastest node"], True)
d.line((480, 210), (480, 252))
d.head(20, 226, "EVERY NODE HAS ALL OF THIS")
d.frame(20, 254, 920, 226)
d.box(40, 272, 880, 62, "The ledger: hledger", ["puts the calls in blocks, votes, draws the writers, and keeps every block"], True)
for x in (180, 480, 780): d.line((x, 334), (x, 366))
d.box(40, 368, 280, 92, "coin", ["amounts of money", "its own rows"]); d.box(340, 368, 280, 92, "names", ["names, and who has them", "its own rows"]); d.box(640, 368, 280, 92, "your app", ["a schema and its methods", "its own rows"], True)
d.line((480, 480), (480, 504)); d.box(20, 506, 920, 42, "Mycelium: our network between the nodes, sealed"); d.save()

d = Drawing(S + "06_two_signatures.svg", 960, 380, "Each call has two signatures, and both must be good. If one kind is broken, the other still holds")
d.box(20, 130, 210, 82, "Your call", ["pay 5 to Ann", "number 12"])
d.line((230, 150), (270, 150), (270, 91), (298, 91)); d.line((230, 192), (270, 192), (270, 251), (298, 251))
d.box(300, 50, 300, 82, "Ed25519", ["the kind that is used today", "64 bytes"]); d.box(300, 210, 300, 82, "ML-DSA-65", ["made for quantum computers", "3,309 bytes"], True)
d.line((600, 91), (640, 91), (640, 150), (668, 150)); d.line((600, 251), (640, 251), (640, 192), (668, 192))
d.box(670, 130, 270, 82, "Every node checks", ["both good: it counts", "one bad: it is refused"], True)
d.text(480, 336, "A quantum computer breaks the first? The second still holds.", 14, middle=True)
d.text(480, 360, "Somebody finds a fault in the second? The first still holds.", 14, middle=True); d.save()

d = Drawing(S + "07_what_you_write.svg", 960, 380, "You write a schema, the methods, a test and a screen. All else is there or is made for you")
d.head(20, 20, "YOU WRITE"); d.head(510, 20, "YOU GET")
for i, (a, b) in enumerate([("A schema", "your rows, and what may happen"), ("The methods", "what each of them does"), ("Tests", "months pass in a second"), ("A screen", "if you want one")]):
    d.box(20, 54 + i * 76, 400, 62, a, [b], True)
for i, (a, b) in enumerate([("Blocks, votes and a fixed order", "you write nothing for it"), ("Signatures, safe against quantum", "the router and the nodes do it"), ("The same rows at every node", "also after a crash"), ("A client, JSON, and tools for agents", "made from your schema")]):
    d.box(510, 54 + i * 76, 430, 62, a, [b])
    d.line((420, 85 + i * 76), (508, 85 + i * 76))
d.save()
