from manual_draw import Drawing
S = "blood_music/docs/blood_music_manual/svg/"

d = Drawing(S + "parts.svg", 960, 620, "You use the window, a script uses the command. Both make a plan from your words, and one of two engines makes the sound. All of it is on your own computer")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 430, 62, "You", ["a few words, or a whole text"]); d.box(510, 54, 430, 62, "A script, or another app", ["the same words, in one command"])
for x in (270, 725): d.line((x, 116), (x, 146))
d.box(20, 148, 430, 62, "hmusic_ui", ["the window"], True); d.box(510, 148, 430, 62, "hmusic", ["no window: commands, and a service"], True)
d.line((270, 210), (270, 260)); d.line((510, 196), (480, 196), (480, 236), (360, 236), (360, 260))
d.head(20, 226, "THE SAME CODE IN BOTH")
d.box(20, 262, 430, 82, "The plan", ["title, tempo, key, parts and notes", "you can read and change it"]); d.line((450, 303), (508, 303)); d.box(510, 262, 400, 82, "The small engine", ["simple tones, from the notes", "on every computer, at once"], True)
d.line((330, 344), (330, 402), (508, 402), red=False, dash=True); d.text(342, 394, "only the words"); d.box(510, 370, 400, 64, "The large model, beside the app", ["ACE Music: it sings, on a Mac only"])
d.line((910, 303), (926, 303), (926, 496)); d.line((710, 434), (710, 496))
d.head(20, 460, "YOUR DISK")
d.line((180, 344), (180, 496))
d.box(20, 498, 430, 102, "Your library: library.json", ["your songs, with their notes", "kept when you press Save Library"]); d.box(510, 498, 430, 102, "Files", ["sound: FLAC and WAV", "notes: MIDI and sheet music", "pictures: a cover"], True); d.save()
