from manual_draw import Drawing
d = Drawing("blood_communicator/docs/blood_communicator_whatsapp_manual/svg/parts.svg", 960, 430, "Today a WhatsApp message can only reach the older program hero_communicator. The plan is a helper that brings it to hcommunicator and hchat")
d.head(20, 20, "TODAY: ONLY WITH THE OLDER PROGRAM")
d.box(20, 60, 170, 82, "Ann", ["writes in", "WhatsApp"]); d.box(240, 60, 190, 82, "WhatsApp", ["the company that", "carries it"], True)
d.box(480, 60, 460, 82, "hero_communicator, on your Hero", ["an older program in Rust, a linked device", "its chats do not show in hchat"])
d.line((190, 88), (238, 88)); d.line((430, 88), (478, 88)); d.line((480, 118), (432, 118)); d.line((240, 118), (192, 118))
d.head(20, 196, "A PLAN: NOTHING OF THIS IS MADE")
d.box(20, 236, 170, 82, "Ann", ["writes in", "WhatsApp"]); d.box(240, 236, 190, 82, "WhatsApp", ["the company that", "carries it"], True)
d.box(480, 236, 170, 82, "A helper", ["in Rust, on", "your Hero"]); d.box(700, 236, 240, 82, "hcommunicator", ["and you read it", "in hchat"])
for a, b in ((190, 238), (430, 478), (650, 698)):
    d.line((a, 264), (b, 264), red=False, dash=True); d.line((b + 2, 294), (a + 2, 294), red=False, dash=True)
d.text(480, 366, "In both, every message goes through WhatsApp, as it does now.", 14, middle=True)
d.text(480, 390, "WhatsApp gave no permission for either of them.", 14, middle=True); d.save()
