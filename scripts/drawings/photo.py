from manual_draw import Drawing
S = "blood_photo/docs/blood_photo_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "You use the window, a script or an agent uses the program without a window. Both have the same code for layers, and both read and write your files")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You", ["with the mouse and the keys"]); d.box(335, 54, 290, 62, "A script", ["one command, or a whole folder"]); d.box(650, 54, 290, 62, "An app or an agent", ["through the router of your Hero"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 290, 62, "hphoto_ui", ["the window"], True); d.box(335, 148, 605, 62, "hphoto", ["no window: commands, and a service for other apps"], True)
for x in (270, 638): d.line((x, 210), (x, 260))
d.head(20, 226, "THE SAME CODE IN BOTH")
d.frame(20, 262, 920, 122)
d.box(40, 282, 280, 82, "The layers", ["photo, text, shapes,", "adjustments, styles"]); d.box(340, 282, 280, 82, "The commands", ["103 of them, with undo", "each makes the same change"]); d.box(640, 282, 280, 82, "The picture", ["adds up the layers,", "from the lowest to the top"])
d.line((250, 384), (250, 436)); d.line((690, 384), (690, 436)); d.line((740, 436), (740, 386))
d.head(20, 402, "YOUR DISK")
d.box(20, 438, 450, 102, "Your work: .bphoto", ["all layers, as you left them", "you can change each of them", "next week"], True); d.box(490, 438, 450, 102, "Other files", ["in and out: PNG, JPEG, PSD, ORA and more", "only in: WebP and SVG"]); d.save()
