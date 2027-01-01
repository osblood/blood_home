from manual_draw import Drawing

d = Drawing("blood_mycelium/docs/blood_mycelium_manual/svg/parts.svg", 960, 480, "An app sends to an address. The edge on that machine seals the packet, a supernode passes it on, and the edge on the other machine opens it")
for x, name, what, app in [(20, "YOUR LAPTOP", "sn0: a network card", ["ssh, a browser"]), (670, "YOUR SERVER", "sn0: a network card", ["a database, a website"])]:
    d.head(x, 20, name); d.frame(x, 54, 270, 386)
    d.box(x + 20, 74, 230, 62, "Your apps", app)
    d.box(x + 20, 176, 230, 62, "The interface", [what])
    d.box(x + 20, 278, 230, 62, "hmycelium_edge", ["seals and opens"], True)
    d.line((x + 135, 340), (x + 135, 362), red=False)
    d.box(x + 20, 364, 230, 62, "Its folder", ["the key, and who may in"])
d.line((155, 136), (155, 174)); d.line((155, 238), (155, 276)); d.line((805, 276), (805, 240)); d.line((805, 174), (805, 138))
d.head(340, 20, "ON THE WAY")
d.box(340, 176, 280, 82, "hmycelium_supernode", ["passes sealed packets on", "cannot open them"], True)
d.line((270, 295), (315, 295), (315, 217), (338, 217)); d.line((620, 217), (645, 217), (645, 295), (688, 295))
d.line((270, 325), (688, 325), red=False, dash=True)
d.text(480, 282, "far away: one or two supernodes", 13, middle=True); d.text(480, 346, "same network: straight", 13, middle=True)
d.save()
