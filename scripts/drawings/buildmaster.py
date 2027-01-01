from manual_draw import Drawing
S = "blood_buildmaster/docs/blood_buildmaster_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "New commits and people ask for builds. The build master gives each to a builder, keeps the result, and offers it for download")
d.head(20, 20, "WHO ASKS")
d.box(20, 54, 290, 62, "The Forge", ["asked each minute what is new"]); d.box(335, 54, 290, 62, "The app Builds", ["in the Navigator"]); d.box(650, 54, 290, 62, "The command", ["hbuildmaster build ..."])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 920, 62, "hbuildmaster", ["a queue, a log for each build, and who may ask"], True)
d.head(20, 236, "WHO DOES THE WORK")
for i, (a, b) in enumerate([("The builders", ["Blood and Rust, on other", "machines or on this one"]), ("hdocs", ["books, here"]), ("A fresh container", ["tries a finished app, and", "is thrown away after it"])]):
    x = 20 + i * 315
    d.line((x + 240, 210), (x + 240, 268)); d.box(x, 270, 290, 82, a, b)
d.line((165, 352), (165, 406)); d.line((555, 352), (555, 406)); d.head(200, 368, "WHERE IT IS KEPT")
d.box(20, 408, 400, 62, "The drop pool", ["copies of the apps, on more machines"]); d.box(490, 408, 450, 62, "The disk of the master", ["builds, logs and files; lists in SQLite"]); d.line((420, 439), (488, 439))
d.line((715, 470), (715, 498)); d.box(20, 500, 920, 42, "builds.twin.tf: the newest good apps, for everybody", red=True); d.save()
