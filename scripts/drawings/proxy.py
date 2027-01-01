from manual_draw import Drawing

d = Drawing("blood_proxy/docs/blood_proxy_manual/svg/parts.svg", 960, 470, "A visitor comes to hproxy, which finds the door for the name and passes the request on. The doors are in a SQLite file, the certificates in a folder")
d.head(20, 20, "FROM OUTSIDE"); d.head(350, 20, "THE PROXY"); d.head(700, 20, "WHERE A DOOR LEADS")
d.box(20, 54, 250, 62, "A visitor", ["a browser, http or https"]); d.box(20, 136, 250, 62, "Another Hero", ["over Mycelium"]); d.box(20, 218, 250, 62, "Let's Encrypt", ["gives the certificates"])
d.box(350, 54, 270, 226, "hproxy", ["1 takes away what they say", "about who they are", "2 finds the door for the name", "3 says: this is a stranger", "4 passes the request on,", "and the answer back", "", "no door: 404"], True)
for y in (85, 167): d.line((270, y), (348, y))
d.line((270, 249), (348, 249), red=False)
for y, a, b in [(54, "A service", "its pages, or its files"), (136, "A folder, a web server", "here or elsewhere"), (218, "Your router", "to any service you name")]:
    d.box(700, y, 240, 62, a, [b]); d.line((620, y + 31), (698, y + 31))
d.head(20, 326, "YOU"); d.head(350, 326, "ITS DATA")
d.box(20, 360, 250, 82, "You", ["hproxy on the command line,", "or the Navigator"]); d.line((270, 380), (310, 380), (310, 268), (348, 268))
d.box(350, 360, 270, 82, "One SQLite file", ["doors, addresses where it", "listens, settings"]); d.box(700, 360, 240, 82, "A folder", ["certificates and keys,", "only you can read them"])
d.line((485, 280), (485, 358)); d.line((600, 280), (600, 310), (820, 310), (820, 358))
d.save()
