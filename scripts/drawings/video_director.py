from manual_draw import Drawing
S = "blood_video_director/docs/blood_video_director_manual/svg/"

d = Drawing(S + "parts.svg", 960, 600, "You use the window, a script uses the command. Both keep a list of your edits. ffmpeg reads your clips and writes the new video")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 430, 62, "You", ["with the mouse and the keys"]); d.box(510, 54, 430, 62, "A script, or another app", ["makes, reads and exports a project"])
for x in (270, 725): d.line((x, 116), (x, 146))
d.box(20, 148, 430, 62, "hvideo_ui", ["the window: it shows and plays your work"], True); d.box(510, 148, 430, 62, "hvideo", ["no window: commands, and a service"], True)
d.line((270, 210), (270, 260)); d.line((510, 196), (480, 196), (480, 236), (360, 236), (360, 260))
d.head(20, 226, "THE SAME CODE IN BOTH")
d.box(20, 262, 430, 82, "The list of your edits", ["clips, titles, colours and effects", "you can go back 64 steps"], True); d.line((450, 303), (508, 303)); d.box(510, 262, 430, 82, "The order for ffmpeg", ["made from that list", "it does not hold all of it yet"])
d.line((725, 344), (725, 378)); d.box(510, 380, 430, 42, "ffmpeg: a program beside our apps")
d.head(20, 440, "YOUR DISK")
d.line((180, 476), (180, 346)); d.line((400, 476), (400, 401), (508, 401)); d.line((795, 422), (795, 476))
d.box(20, 478, 290, 102, "A project: .bvideo", ["the list, as text", "the window opens it, and", "cannot save it yet"]); d.box(335, 478, 290, 102, "Your clips", ["video, sound, pictures", "nothing changes them"]); d.box(650, 478, 290, 102, "The new video", ["MP4, or ProRes"], True); d.save()
