from manual_draw import Drawing
S = "blood_builder/docs/blood_builder_manual/svg/"

d = Drawing(S + "parts.svg", 960, 532, "A build master or a person asks. The router says who it is. The builder has one queue, lets others do the heavy work, and keeps the files")
d.head(20, 20, "WHO ASKS")
d.box(20, 54, 290, 62, "The build master", ["a commit to build or test"]); d.box(335, 54, 290, 62, "You, in the app Builder", ["in the Navigator"]); d.box(650, 54, 290, 62, "Your own program", ["a tree that is not committed"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 920, 42, "hrouter: says who is calling")
d.line((480, 190), (480, 218))
d.box(20, 220, 920, 82, "hbuilder", ["one queue: gets the tree, makes room on the disk, builds, tests,", "and says what went wrong"], True)
d.head(20, 326, "THE HEAVY WORK"); d.head(510, 326, "WHAT IS KEPT")
for i, (a, b) in enumerate([("hproc", ["runs cargo, git", "and the tests"]), ("hero_system_sal", ["a new container", "for Blood code"]), ("Its own folder", ["jobs in SQLite", "trees and logs"]), ("The drop pool", ["finished apps, by", "their hash"])]):
    x = (20, 245, 510, 735)[i]
    d.line((x + 190, 302), (x + 190, 358))
    d.box(x, 360, 205, 82, a, b)
d.box(20, 470, 920, 42, "On a Mac there is no container, and a builder that stands alone needs no router"); d.save()
