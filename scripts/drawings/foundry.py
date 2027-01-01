from manual_draw import Drawing

d = Drawing("blood_foundry/docs/blood_foundry_manual/svg/parts.svg", 960, 440, "Windows and the command line call the server straight, scripts and agents through the router. The server keeps each repository in one file, and brings it to another Hero through the router")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 200, 62, "The Navigator", ["Foundry and Files"]); d.box(240, 54, 200, 62, "hfoundry_ui", ["a window of its own"]); d.box(460, 54, 200, 62, "hfoundry", ["the command line"]); d.box(725, 54, 215, 62, "Scripts and agents", ["also a network drive"])
for x in (120, 340, 560, 832): d.line((x, 116), (x, 156))
d.box(20, 158, 640, 102, "The server: hfoundry", ["looks who may read and who may write, for each repository", "files, history, branches, issues and boards", "writes a change whole, or not at all"], True)
d.box(725, 158, 215, 102, "Your router", ["says who calls", "makes JSON fit", "brings messages"])
d.line((725, 190), (662, 190)); d.line((660, 230), (723, 230))
d.line((175, 260), (175, 318)); d.line((505, 260), (505, 318)); d.line((832, 260), (832, 318))
d.head(20, 280, "ON YOUR DISK")
d.box(20, 320, 310, 82, "db.foundry", ["one SQLite file for a repository,", "with its whole history"], True); d.box(350, 320, 310, 82, "dedupestor", ["blocks of large files, each once,", "for all repositories together"]); d.box(725, 320, 215, 82, "Another Hero", ["the same repository,", "whole, over Mycelium"])
d.save()
