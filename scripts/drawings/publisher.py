from manual_draw import Drawing
S = "blood_publisher/docs/blood_publisher_manual/svg/"

d = Drawing(S + "parts.svg", 960, 508, "hpub finds the books in your repositories, lets hdocs make them, keeps the pages, and serves them to readers through a proxy")
d.head(20, 20, "WHERE BOOKS COME FROM"); d.head(650, 20, "WHO LOOKS AFTER IT")
d.box(20, 54, 290, 62, "The Forge", ["asked for new versions"]); d.box(335, 54, 290, 62, "Your repositories", ["folders with a booklet.toml"]); d.box(650, 54, 290, 62, "You", ["the app Publisher, or hpub"])
d.line((310, 85), (333, 85)); d.line((480, 116), (480, 156)); d.line((795, 116), (795, 156))
d.box(20, 158, 920, 62, "hpub", ["finds the books, sees what is old, and serves the pages"], True)
d.line((165, 220), (165, 264)); d.line((480, 220), (480, 264)); d.line((795, 220), (795, 264))
d.box(20, 266, 290, 82, "hdocs", ["makes the page and the PDF", "changes no source"]); d.box(335, 266, 290, 82, "Its own folder", ["finished pages and PDFs", "sites, links, views: SQLite"]); d.box(650, 266, 290, 82, "hproxy", ["the web address, and the", "certificate"])
d.line((310, 307), (333, 307), red=False)
d.line((795, 348), (795, 404))
d.head(20, 372, "WHO READS")
d.box(20, 406, 290, 82, "Everybody", ["a site that is open", "/my-site/"]); d.box(335, 406, 290, 82, "People with a login", ["a site that is closed", "/my-site/"]); d.box(650, 406, 290, 82, "Who has a secret link", ["one book or one site", "/v/.../"])
d.line((795, 376), (480, 376), (480, 404)); d.line((480, 376), (250, 376), (250, 404)); d.save()
