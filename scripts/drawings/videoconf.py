from manual_draw import Drawing
d = Drawing("blood_videoconf/docs/blood_videoconf_manual/svg/parts.svg", 960, 540, "Each person runs hmeet. Sound, camera and screen go directly when there is a way, or sealed over the nodes of Mycelium when both switch that on")
d.head(20, 20, "YOU"); d.head(660, 20, "THE OTHER ONE")
for x, who in ((20, "Your computer"), (660, "Their computer")):
    d.box(x, 54, 280, 82, who, ["microphone and speaker", "camera on a Mac, and screen"])
d.line((120, 136), (120, 174)); d.line((200, 176), (200, 138)); d.line((760, 136), (760, 174)); d.line((840, 176), (840, 138))
d.box(20, 176, 280, 142, "hmeet", ["the window, and the call", "takes out echo and noise", "seals it for the other one", "a node of Mycelium inside,", "off until you want it"], True)
d.box(660, 176, 280, 142, "hmeet", ["the same program", "opens what was sealed", "waits a moment for what", "comes late, and plays it", "no account anywhere"], True)
d.line((300, 200), (658, 200)); d.line((660, 220), (302, 220)); d.text(480, 190, "the same network: directly", middle=True)
d.line((300, 276), (348, 276), red=False, dash=True); d.line((610, 276), (658, 276), red=False, dash=True); d.line((660, 300), (612, 300), red=False, dash=True); d.line((350, 300), (302, 300), red=False, dash=True)
d.box(350, 246, 260, 82, "Nodes of Mycelium", ["for other networks, if both", "want it. They cannot read it"])
d.line((160, 318), (160, 366)); d.line((800, 318), (800, 366))
d.box(20, 368, 280, 82, "On your disk", ["your key", "your contacts"]); d.box(660, 368, 280, 82, "On their disk", ["their key", "their contacts"])
d.box(350, 368, 260, 82, "What is not there", ["a meeting server", "a list of people"])
d.text(480, 502, "Two people in a call, for now.", 14, middle=True); d.save()

S = "blood_videoconf/docs/blood_videoconf_manual/svg/"
d = Drawing(S + "02_find.svg", 960, 400, "On the same network the copies find each other. On another network both switch on Mycelium, and one sends a link")
d.head(20, 20, "SAME NETWORK")
d.box(20, 56, 350, 102, "You: hmeet", ["calls out every second: here I am", "with your name, handle and key", "open to all on this network"], True)
d.box(590, 56, 350, 102, "They: hmeet", ["hears it, and puts you", "under People", "nothing to type"], True)
d.line((370, 96), (588, 96)); d.line((590, 126), (372, 126)); d.text(480, 84, "directly", middle=True)
d.head(20, 202, "ANOTHER NETWORK")
d.box(20, 238, 270, 102, "You: hmeet", ["Mycelium is on", "you start a meeting,", "and send the link"], True)
d.box(345, 238, 270, 102, "Nodes of Mycelium", ["pass on what is sealed", "they cannot read it", "you need no address"])
d.box(670, 238, 270, 102, "They: hmeet", ["Mycelium is on", "they paste the link", "and press the button"], True)
d.line((290, 272), (343, 272)); d.line((615, 272), (668, 272)); d.line((670, 306), (617, 306)); d.line((345, 306), (292, 306))
d.text(480, 380, "The link has the key of who sent it, and the code of the meeting.", 14, middle=True); d.save()

d = Drawing(S + "03_what_goes.svg", 960, 470, "Voice, camera, screen, chat and the state of a call go to the other one. Mute All, the numbers and the quality buttons stay with you")
d.head(20, 20, "GOES TO THE OTHER"); d.head(510, 20, "STAYS WITH YOU")
for i, (a, b) in enumerate([("Your voice", "unless you press Mute"), ("Your camera, on a Mac", "about 15 pictures a second"), ("Your shared screen", "one picture a second"), ("Chat", "when somebody is there"), ("Ring, accept, decline, leave", "with your name")]):
    d.box(20, 56 + i * 76, 430, 62, a, [b], True)
for i, (a, b) in enumerate([("Mute All, and the speaker at a name", "the other still talks, and you hear it"), ("How you look at it", "Gallery, Speaker, Screen, Pin"), ("The quality buttons and Relay", "they change nothing that is sent"), ("Your contacts, and who is checked", "a file on your own disk"), ("Your camera in the lobby", "nobody sees it before a call")]):
    d.box(510, 56 + i * 76, 430, 62, a, [b])
d.save()

d = Drawing(S + "04_call.svg", 960, 430, "You press Call. It rings there. They accept, and only then you hear and see each other. When one leaves, both are back in the lobby")
d.head(20, 20, "YOU"); d.head(590, 20, "THE OTHER")
for y, a, b, back in [(56, ("1  Press Call", ["you see: Calling"]), ("2  It rings", ["Accept or Decline, on top"]), False), (146, ("3  You see: Ringing", ["for 45 seconds at most"]), ("4  They press Accept", ["a Decline is told to you too"]), True), (236, ("5  Connected", ["you hear and see each other"]), ("5  Connected", ["not before this"]), True), (326, ("6  Press Leave", ["you are back in the lobby"]), ("7  They are told", ["and are back in the lobby too"]), False)]:
    d.box(20, y, 350, 62, a[0], a[1], y == 236); d.box(590, y, 350, 62, b[0], b[1], y == 236)
    d.line((590, y + 31), (372, y + 31)) if back else d.line((370, y + 31), (588, y + 31))
d.text(480, 416, "When nobody answers, or they are in another call, you see that as well.", 14, middle=True); d.save()
