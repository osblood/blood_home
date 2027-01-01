from manual_draw import Drawing
S = "blood_vector/docs/blood_vector_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "You use the window, a script or an agent uses the program without a window. Both have the same code for shapes, and both read and write your files")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You", ["with the mouse and the keys"]); d.box(335, 54, 290, 62, "A script", ["one command, or a list of them"]); d.box(650, 54, 290, 62, "An app or an agent", ["through the router of your Hero"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 290, 62, "hvector_ui", ["the window"], True); d.box(335, 148, 605, 62, "hvector", ["no window: commands, and a service for other apps"], True)
for x in (270, 638): d.line((x, 210), (x, 260))
d.head(20, 226, "THE SAME CODE IN BOTH")
d.frame(20, 262, 920, 122)
d.box(40, 282, 280, 82, "The drawing", ["shapes, colours, layers", "and boards"]); d.box(340, 282, 280, 82, "The commands", ["73 of them, with undo", "each makes the same change"]); d.box(640, 282, 280, 82, "The picture", ["makes dots of the shapes,", "for the size that you ask"])
d.line((250, 384), (250, 436)); d.line((690, 384), (690, 436)); d.line((740, 436), (740, 386))
d.head(20, 402, "YOUR DISK")
d.box(20, 438, 450, 102, "Your work: .bvec or .bvecz", ["all shapes, as you left them", ".bvec is text, .bvecz is packed"], True); d.box(490, 438, 450, 102, "Other files", ["SVG in and out", "PDF, still shapes", "PNG, JPEG, BMP and QOI, in dots"]); d.save()
