from manual_draw import Drawing
S = "blood_film/docs/blood_film_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "You use the window, a script or an agent uses the program without a window. Both have the same code for the timeline, the colour and the sound. Pictures and sound go in, pictures, sound and cutting lists come out")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You", ["with the mouse and the keys"]); d.box(335, 54, 290, 62, "A script", ["one command, or a list of them"]); d.box(650, 54, 290, 62, "An app or an agent", ["through the router of your Hero"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 290, 62, "hfilm_ui", ["the window"], True); d.box(335, 148, 605, 62, "hfilm", ["no window: commands, and a service for other apps"], True)
for x in (270, 638): d.line((x, 210), (x, 260))
d.head(20, 226, "THE SAME CODE IN BOTH")
d.frame(20, 262, 920, 122)
d.box(40, 282, 280, 82, "The timeline", ["clips on tracks, in exact", "small steps, with undo"], True); d.box(340, 282, 280, 82, "The picture", ["titles, colour, and one", "track over the other"]); d.box(640, 282, 280, 82, "The sound", ["adds up the tracks"])
d.line((165, 436), (165, 386)); d.line((480, 384), (480, 436)); d.line((795, 384), (795, 436))
d.head(20, 402, "YOUR DISK")
d.box(20, 438, 290, 102, "What goes in", ["PNG, JPEG and BMP pictures", "WAV sound", "no video files yet"]); d.box(335, 438, 290, 102, "Your work: .bfilm", ["the list of cuts", "your pictures stay where", "they are"], True); d.box(650, 438, 290, 102, "What comes out", ["pictures, and WAV sound", "lists for other editors:", "EDL, FCPXML, OTIO"]); d.save()
