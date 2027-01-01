from manual_draw import Drawing
S = "blood_lab/docs/blood_lab_manual/svg/"

d = Drawing(S + "parts.svg", 960, 510, "You use hlab from a terminal, a window or the Navigator. It works with the starter of services, git, the build master and the router, and keeps all of it in one folder")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You, in a terminal", ["a script or an agent too"]); d.box(335, 54, 290, 62, "hlab_ui", ["a window of its own"]); d.box(650, 54, 290, 62, "The app Lab", ["in the Navigator, hnav"])
for x in (165, 480, 795): d.line((x, 116), (x, 146))
d.box(20, 148, 920, 62, "hlab", ["one program: the command, and the service that the two windows ask"], True)
d.head(20, 236, "WHAT IT WORKS WITH")
for i, (a, b) in enumerate([("hproc", ["starts the services", "runs what takes long"]), ("git and the Forge", ["your checkouts", "and the repos there"]), ("The build master", ["apps that are", "built already"]), ("hrouter", ["keeps the secrets", "knows who calls"])]):
    x = 20 + i * 235
    d.line((x + 190, 210), (x + 190, 268)); d.box(x, 270, 215, 82, a, b); d.line((x + 190, 352), (x + 190, 416), red=False)
d.head(20, 384, "ON YOUR DISK")
d.box(20, 418, 920, 72, "~/hero", ["bin: the apps · code: the checkouts · var: data, and which versions you hold"]); d.save()
