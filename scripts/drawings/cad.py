from manual_draw import Drawing
S = "blood_cad/docs/blood_cad_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "You use the window, a script or an agent uses the program without a window. Both keep the steps of a part, make the shape from them, and write files for a printer or a drawing")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You", ["with the mouse, or you type"]); d.box(335, 54, 290, 62, "A script", ["one command, or a list of them"]); d.box(650, 54, 290, 62, "An app or an agent", ["through the router of your Hero"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 290, 62, "hcad_ui", ["the window"], True); d.box(335, 148, 605, 62, "hcad", ["no window: commands, and a service for other apps"], True)
for x in (270, 638): d.line((x, 210), (x, 260))
d.head(20, 226, "THE SAME CODE IN BOTH")
d.frame(20, 262, 920, 122)
d.box(40, 282, 264, 82, "The steps", ["a plate, a hole, a tube,", "and flat drawings"]); d.line((304, 323), (346, 323)); d.box(348, 282, 264, 82, "The shape", ["made again from the steps", "after each change"], True); d.line((612, 323), (654, 323)); d.box(656, 282, 264, 82, "What comes of it", ["the picture, the volume,", "and the files"])
d.line((180, 384), (180, 436)); d.line((780, 384), (780, 436))
d.head(20, 402, "YOUR DISK")
d.box(20, 438, 450, 102, "Your work: .bcad", ["the steps and the drawings,", "as text that you can read"], True); d.box(490, 438, 450, 102, "Other files", ["for a printer: STL, 3MF, OBJ", "for another design app: STEP, DXF", "to look at: PDF, SVG, PNG"]); d.save()
