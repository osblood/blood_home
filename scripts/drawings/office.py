from manual_draw import Drawing
S = "blood_office/docs/blood_office_manual/svg/"

d = Drawing(S + "parts.svg", 960, 560, "You and an agent work in one program, on the same open file. It changes only what you changed, and saves over the file on your disk")
d.head(20, 20, "WHO USES IT")
d.box(20, 54, 290, 62, "You, in the window", ["pages, sheets and slides"]); d.box(335, 54, 290, 62, "You, at the command line", ["make a PDF, a picture, a flow"]); d.box(650, 54, 290, 62, "An agent", ["70 methods, through hero_router"])
for x in (265, 480, 795): d.line((x, 116), (x, 166))
d.head(20, 134, "ONE PROGRAM: HOFFICE")
d.frame(20, 168, 920, 210)
d.box(40, 186, 880, 62, "The open file, in memory", ["one for you and the agent. Every change can be taken back"], True)
for x in (180, 480, 780): d.line((x, 248), (x, 274))
d.box(40, 276, 280, 82, "Documents", ["reads and edits .docx", "on real pages"]); d.box(340, 276, 280, 82, "Spreadsheets", ["reads and edits .xlsx", "works out the formulas"]); d.box(640, 276, 280, 82, "Presentations", ["reads and edits .pptx", "plays the slide show"])
d.line((240, 378), (240, 436)); d.line((820, 378), (820, 436))
d.head(20, 404, "ON YOUR DISK"); d.head(500, 404, "WHAT YOU CAN MAKE OF IT")
d.box(20, 438, 440, 102, "Your own file", ["only the parts that you changed are", "written again. The rest stays the same,", "byte for byte"], True)
d.box(500, 438, 440, 102, "Something else", ["a PDF, PNG, SVG, CSV or Markdown", "a flow: text that makes the file again", "a folder in Foundry, to keep versions"])
d.save()
