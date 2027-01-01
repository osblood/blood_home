from manual_draw import Drawing
S = "blood_navigator/docs/blood_navigator_manual/svg/"

d = Drawing(S + "parts.svg", 960, 540, "You use one window. It asks your router, and the router reaches the services of your Hero and of other Heroes. Each service brings its own screens")
d.head(20, 20, "YOUR COMPUTER")
d.box(20, 54, 600, 102, "The Navigator: hnav", ["desktop, apps in tabs, books, files, Markdown, settings", "Ask AI, which calls the same services as you", "draws every screen itself, without a web page inside"], True)
d.box(660, 54, 280, 102, "On your disk", ["your files and books", "your choices and your AI key,", "in ~/.config/hero-blood"])
d.line((620, 105), (658, 105), red=False)
d.line((175, 156), (175, 186)); d.line((480, 156), (480, 171), (800, 171), (800, 186), red=False)
d.box(20, 188, 600, 62, "hero_router", ["knows which services run, and reaches your other Heroes"], True)
d.box(660, 188, 280, 62, "The AI model you chose", ["OpenRouter, or one of your own"])
d.line((175, 250), (175, 308)); d.line((480, 250), (480, 270), (860, 270), (860, 308))
d.head(20, 276, "YOUR HERO"); d.head(660, 276, "ANOTHER HERO")
d.frame(20, 310, 600, 210)
d.box(40, 328, 270, 82, "Planner", ["its screens", "its data"]); d.box(330, 328, 270, 82, "Business", ["its screens", "its data"])
d.box(40, 424, 270, 82, "hero_proc", ["jobs, logs, a terminal", "starts the services"]); d.box(330, 424, 270, 82, "Any other service", ["brings its screens", "inside its program"], True)
d.box(660, 310, 280, 102, "When they let you in", ["its services, its screens", "and its data, in the same", "window"])
d.save()
