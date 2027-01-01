"""The drawings of the books in this repo."""
from manual_draw import Drawing

d = Drawing("blood_home/docs/hero_blood_manual/svg/05_how_it_fits.svg", 960, 600, "People, agents, the web and other Heroes come in through the router, which passes each call to one of the services. Each service keeps its own data on your machine")
d.head(20, 20, "WHO COMES IN")
for x, t, l in ((20, "You", "windows"), (255, "Your agents", "they ask first"), (490, "The web", "through hproxy"), (725, "Other Heroes", "over Mycelium")):
    d.box(x, 54, 215, 62, t, [l]); d.line((x + 107, 116), (x + 107, 148))
d.box(20, 150, 920, 62, "The router: hrouter", ["who calls, what they may do, and where it goes. One door for all"], True)
d.line((480, 212), (480, 260))
d.head(20, 232, "THE SERVICES, ONE FILE EACH")
d.frame(20, 262, 920, 176)
for i, (t, l) in enumerate((("To work with", ["mail, chat, calendar", "projects, documents"]), ("To create with", ["photos, drawings", "3D, film, music"]), ("Underneath", ["data, search, flows", "agents, repositories"]))):
    d.box(40 + i * 300, 280, 280, 82, t, l)
d.box(40, 376, 880, 46, "hproc starts them, and starts them again when one stops", red=True)
d.line((480, 438), (480, 462)); d.box(20, 464, 920, 62, "Your data", ["files in your home folder: a database for each service, and repositories"])
d.text(480, 566, "All of this is on one machine that is yours: Linux or a Mac", 14, middle=True); d.save()

d = Drawing("blood_home/docs/programs_manual/svg/parts.svg", 960, 400, "New code goes from the Forge to the build master, builders make the programs, and the proxy gives them to you")
d.head(20, 20, "WHO MAKES AN APP"); d.head(20, 224, "WHO WANTS AN APP")
d.box(20, 58, 200, 82, "The Forge", ["the source, and", "each new commit"]); d.box(280, 58, 340, 82, "Build master: hbuildmaster", ["what is built, and which build", "each branch serves"], True)
d.box(680, 58, 260, 82, "Builders: hbuilder", ["Linux: build and test", "a Mac: build"]); d.line((220, 99), (278, 99)); d.line((620, 84), (678, 84)); d.line((680, 116), (622, 116))
d.box(680, 262, 260, 82, "The store", ["the files, on more", "than one machine"]); d.line((560, 140), (560, 200), (810, 200), (810, 260))
d.box(20, 262, 200, 82, "You", ["curl, a browser,", "or a drive"]); d.box(280, 262, 340, 82, "builds.twin.tf: hproxy", ["web addresses that stay the same", "no account"], True)
d.line((400, 140), (400, 260)); d.line((280, 303), (222, 303)); d.save()

d = Drawing("blood_home/docs/blood_home_manual/svg/parts.svg", 960, 420, "A contract in a schema, the service made from it, and the callers that use it. All repos lie beside each other and share libraries")
d.head(20, 20, "ONE REPO, ONE SERVICE")
d.box(20, 58, 280, 102, "The contract", ["services/<name>/", "schemas, screens, flows", "often from the Rust repo"], True); d.line((300, 109), (338, 109))
d.box(340, 58, 280, 102, "hoschema", ["makes the types, the client", "and the list of methods"]); d.line((620, 109), (658, 109))
d.box(660, 58, 280, 102, "The service", ["server, commands, screens", "in one file"], True)
d.head(20, 190, "WHAT ALL REPOS SHARE")
d.box(20, 228, 280, 62, "blood_lib", ["the libraries"]); d.box(340, 228, 280, 62, "blood_skills", ["what an agent must know"]); d.box(660, 228, 280, 62, "blood_home", ["these manuals"])
d.line((300, 259), (320, 259), (320, 212), (800, 212), (800, 162))
d.box(20, 330, 920, 62, "~/hero/code", ["each repo is a folder here, and they find each other by their place"]); 
for x in (160, 480, 800): d.line((x, 290), (x, 328), red=False)
d.save()
