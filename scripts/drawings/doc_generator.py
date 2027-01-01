from manual_draw import Drawing
S = "blood_doc_generator/docs/blood_doc_generator_manual/svg/"

d = Drawing(S + "parts.svg", 960, 520, "A folder of Markdown goes into one engine, and six kinds of files or a window come out")
d.head(20, 20, "WHO USES IT")
for i, (a, b) in enumerate([("You", "in a terminal"), ("hpub", "publishes books"), ("Apps and agents", "through hrouter"), ("A reader", "at the same machine")]):
    d.box(20 + i * 235, 54, 215, 62, a, [b]); d.line((127 + i * 235, 116), (127 + i * 235, 146))
d.box(20, 148, 685, 82, "hdocs", ["the command that makes a book,", "and the service blood_doc_generator"], True); d.box(725, 148, 215, 82, "hdocs_ui", ["a window to read in,", "without a browser"], True)
d.line((362, 230), (362, 266)); d.line((832, 230), (832, 266))
d.box(20, 268, 920, 62, "The engine: the library docgen", ["reads the pages, runs the macros, draws charts and diagrams"], True)
d.line((362, 396), (362, 332)); d.line((725, 330), (725, 396))
d.head(20, 362, "WHAT GOES IN"); d.head(510, 362, "WHAT COMES OUT")
d.box(20, 398, 440, 102, "Your folder", ["pages in Markdown, pictures, booklet.toml", "and what macros name: schemas, flows,", "pages of other repos"]); d.box(510, 398, 430, 102, "Files", ["web page, ebook, EPUB, Word, PDF,", "Markdown", "your folder stays as it was"]); d.save()
