"""The report's measures and DAX functions, each with a description."""
FM = {"int": "#,0", "sec": "0 \"s\""}
COLOURS = [("Quiet", "ink"), ("Muted", "ink_2"), ("Bad", "accent")]
FUNCTIONS = [
    ("Local.FirstRound", "( versionName : STRING, markCode : STRING )", "CALCULATE ( COUNTROWS ( Answer ), KEEPFILTERS ( Answer[Asked] = \"First\" ), KEEPFILTERS ( Answer[Version] = versionName ), KEEPFILTERS ( Answer[Mark Code] = markCode ) )", "Answers of the first round with one mark. @param versionName Version 1 or Version 2. @param markCode the mark as stored."),
    ("Local.NumberRounds", "( versionName : STRING, markCode : STRING )", "CALCULATE ( COUNTROWS ( Answer ), KEEPFILTERS ( Question[Asks A Number] = 1 ), KEEPFILTERS ( Answer[Version] = versionName ), KEEPFILTERS ( Answer[Mark Code] = markCode ) ) + 0", "Answers to the number questions with one mark, all three rounds. @param versionName Version 1 or Version 2. @param markCode the mark as stored."),
    ("Local.Said", "( versionName : STRING, roundName : STRING )", "CALCULATE ( MAX ( Answer[In Short] ), KEEPFILTERS ( Question[Asks A Number] = 1 ), Answer[Version] = versionName, Answer[Asked] = roundName )", "What one version said to a number question in one round, in short. @param versionName Version 1 or Version 2. @param roundName First, Second or Third."),
    ("Local.SaidColour", "( versionName : STRING, roundName : STRING )", "SWITCH ( CALCULATE ( MAX ( Answer[Mark Code] ), Answer[Version] = versionName, Answer[Asked] = roundName ), \"WRONG\", [Colour Bad], \"NO ANSWER\", [Colour Muted], [Colour Quiet] )", "Orange for a wrong answer, grey for no answer. @param versionName Version 1 or Version 2. @param roundName First, Second or Third."),
    ("Local.Wait", "( versionName : STRING )", "CALCULATE ( MEDIAN ( Answer[Wait] ), KEEPFILTERS ( Answer[Asked] = \"First\" ), KEEPFILTERS ( Answer[Version] = versionName ) )", "Middle waiting time of the first round, seconds. @param versionName Version 1 or Version 2."),
]
M = []
def m(name, dax, fmt, folder, doc): M.append((name, dax, fmt, folder, doc))
m("Questions", "COUNTROWS ( Question )", "int", "The test", "Questions in the filter.")
NM = {"RIGHT": "Right", "NO ANSWER": "No Answer", "WRONG": "Wrong"}
for v in (1, 2):
    for c, n in NM.items():
        m(f"{n} V{v}", f'Local.FirstRound ( "Version {v}", "{c}" )', "int", "The test", f"Version {v}, first round: {n.lower()}. Blank when there is none, so a bar without a value has no label.")
        m(f"Card {n} V{v}", f"[{n} V{v}] + 0", "int", "The test", f"The same, with a 0, for the cards.")
        m(f"Numbers {n} V{v}", f'Local.NumberRounds ( "Version {v}", "{c}" )', "int", "Our numbers", f"Version {v}, seven number questions, three rounds: {n.lower()}.")
    m(f"Wait V{v}", f'Local.Wait ( "Version {v}" )', "sec", "Our numbers", f"Version {v}: half of the answers took longer, seconds.")
    for r, w in ((1, "First"), (2, "Second"), (3, "Third")):
        m(f"V{v} {w}", f'Local.Said ( "Version {v}", "{w}" )', "", "Our numbers", f"What version {v} said, {w.lower()} time.")
        m(f"Colour V{v} {w}", f'Local.SaidColour ( "Version {v}", "{w}" )', "", "Colours", f"Colour of what version {v} said, {w.lower()} time.")
m("Number Asks", "CALCULATE ( COUNTROWS ( Answer ), KEEPFILTERS ( Question[Asks A Number] = 1 ), KEEPFILTERS ( Answer[Version] = \"Version 1\" ) ) + 0", "int", "Our numbers", "Number questions asked to each version, all rounds.")
m("Zeros Said", "CALCULATE ( COUNTROWS ( Answer ), KEEPFILTERS ( Question[Asks A Number] = 1 ), KEEPFILTERS ( Answer[Version] = \"Version 1\" ), KEEPFILTERS ( Answer[In Short] = \"0\" ) ) + 0", "int", "Our numbers", "How often version 1 said 0. None of the right answers is 0.")
m("Answer Wait", "SUM ( Answer[Wait] )", "sec", "Every answer", "Seconds until the answer stood still. For one answer.")
m("Colour Mark", "SWITCH ( SELECTEDVALUE ( Answer[Mark Code] ), \"WRONG\", [Colour Bad], \"NO ANSWER\", [Colour Muted], [Colour Quiet] )", "", "Colours", "Orange for a wrong answer.")
m("Headline Test", "\"Right: \" & [Card Right V1] & \" and \" & [Card Right V2] & \" of \" & [Questions] & \". Wrong: \" & [Card Wrong V1] & \" from version 1, \" & [Card Wrong V2] & \" from version 2\"", "", "Headlines", "Headline of the test page.")
m("Headline Numbers", "VAR ZeroAnswers = CALCULATETABLE ( VALUES ( Question[Right Answer] ), KEEPFILTERS ( Answer[Version] = \"Version 1\" ), KEEPFILTERS ( Answer[In Short] = \"0\" ), KEEPFILTERS ( Question[Asks A Number] = 1 ), CROSSFILTER ( Answer[Question Id], Question[Question Id], BOTH ) )\nRETURN\n\tIF ( [Zeros Said] > 0, \"Version 1 said “0” \" & [Zeros Said] & \" times. The right answers: \" & CONCATENATEX ( ZeroAnswers, Question[Right Answer], \" and \", Question[Right Answer], DESC ), \"No wrong 0 here\" )", "", "Headlines", "Headline of the numbers page.")
m("Headline Answer", "SELECTEDVALUE ( Question[Question], \"Pick one question\" )", "", "Headlines", "The picked question.")
m("Right Answer Line", "\"Right answer: \" & SELECTEDVALUE ( Question[Right Answer], \"pick one question\" )", "", "Every answer", "The answer written down before the test.")
m("Where Line", "\"Where: \" & SELECTEDVALUE ( Question[Where It Is], \"pick one question\" )", "", "Every answer", "The page or the list that holds it.")
for v in (1, 2):
    m(f"Ref Right V{v}", f"\"Of \" & [Questions] & \". No answer: \" & [Card No Answer V{v}]", "", "Card notes", "Of how many, and how often no answer.")
    m(f"Ref Numbers V{v}", f"\"Of \" & [Number Asks] & \". No answer: \" & [Numbers No Answer V{v}] & \", wrong: \" & [Numbers Wrong V{v}]", "", "Card notes", "Of how many, and the rest.")
m("Zeros First Round", "CALCULATE ( COUNTROWS ( Answer ), KEEPFILTERS ( Answer[Asked] = \"First\" ), KEEPFILTERS ( Answer[Version] = \"Version 1\" ), KEEPFILTERS ( Answer[In Short] = \"0\" ) ) + 0", "int", "The test", "Wrong 0 from version 1 in the first round.")
m("Ref Wrong V1", "\"A wrong 0: \" & [Zeros First Round] & \". Not in our papers: \" & [Card Wrong V1] - [Zeros First Round]", "", "Card notes", "What went wrong.")
m("Ref Wrong V2", "IF ( [Card Wrong V2] = 0, \"None here\", \"It left out the figure in the leaflet\" )", "", "Card notes", "What went wrong.")
m("Ref Zeros", "IF ( [Zeros Said] = 0, \"None here\", \"Each time with a link to a list\" )", "", "Card notes", "How it looked.")
m("Ref Wait", "\"Version 2: \" & FORMAT ( [Wait V2], \"0\" ) & \" s\"", "", "Card notes", "The other version.")
MEASURES = M
