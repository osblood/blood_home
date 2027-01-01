from manual_draw import Drawing
d = Drawing("blood_db/docs/blood_db_manual/svg/parts.svg", 960, 560, "Services, agents and apps that know Redis ask hdb. It has four kinds of memory, and keeps all of it in files on your disk")
d.head(20, 20, "WHO ASKS")
d.box(20, 54, 290, 62, "Services, and the command", ["straight, over a socket"]); d.box(335, 54, 290, 62, "Agents, flows and windows", ["as any service of your Hero"]); d.box(650, 54, 290, 62, "Apps that know Redis", ["they stay as they are"])
d.line((480, 116), (480, 146)); d.line((795, 116), (795, 146))
d.box(335, 148, 290, 62, "The router", ["knows who asks"]); d.box(650, 148, 290, 62, "hdb --redis", ["speaks the language of Redis"])
for x in (165, 480, 795): d.line((x, 116 if x == 165 else 210), (x, 244))
d.box(20, 246, 920, 62, "hdb", ["takes each call, and finds the right one of up to 1,000 databases"], True)
for x in (127, 362, 597, 832): d.line((x, 308), (x, 342))
for x, t, a, b in ((20, "Values", "a name, and what", "belongs to it"), (255, "Graph", "things, and the lines", "between them"), (490, "Ontology", "which kinds and lines", "the graph may have"), (725, "Vectors", "rows of numbers, to", "find what looks alike")):
    d.box(x, 344, 215, 82, t, [a, b])
for x in (127, 362, 597, 832): d.line((x, 426), (x, 460))
d.box(20, 462, 920, 62, "Files on your own disk", ["in ~/hero/var/blood_db. Not encrypted"]); d.save()
