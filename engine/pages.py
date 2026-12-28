"""The four pages, built with kit/lib/ds_kit.py. All pages use the Finance profile, palette Ink."""
FOOT = "Tested on 28 December 2026. Factory, lists and questions are made up. Leaflets: UK Health and Safety Executive, OGL v3.0. Weekend Project 8 of 10, Yeong Wai Son"
def pages(D, P):
    s, b, num = P.s, P.b, P.num
    K = lambda **k: D.Kit("ink", "finance", base_profile="finance", **k)
    NAV = 480; out = {}
    def pick(k, box):
        t = k.t
        return k._v("slQuestion", "slicer", box, {"queryState": {"Values": {"projections": [{**k.col("Question", "Question"), "active": True}]}}},
                 {"data": [{"properties": {"mode": s("Basic")}}], "selection": [{"properties": {"singleSelect": b(True), "strictSingleSelect": b(True)}}],
                  "general": [{"properties": {"orientation": num(0), "filter": {"filter": {"Version": 2, "From": [{"Name": "q", "Entity": "Question", "Type": 0}], "Where": [{"Condition": {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "q"}}, "Property": "Question"}}], "Values": [[{"Literal": {"Value": "'How many slip hazards were reported?'"}}]]}}}]}}}}],
                  "header": [{"properties": {"show": b(True), "text": s("The 30 questions"), "textSize": num(t["size"]["title"]), "fontFamily": s(t["strong"]), "fontColor": P.color(t["ink"])}}],
                  "items": [{"properties": {"textSize": num(t["size"]["body"]), "fontFamily": s(t["text"]), "fontColor": P.color(t["ink"])}}]}, alt="Pick one of the 30 questions.")
    def white(v):
        """White figures inside the dark parts of a stacked bar."""
        v["visual"]["objects"]["labels"][0]["properties"].update({"labelPosition": s("InsideCenter"), "color": P.color("#FFFFFF")}); return v
    def fixed(v, widths):
        """Long sentences: fixed column widths and wrapped text."""
        o = v["visual"]["objects"]; o["columnHeaders"] = [{"properties": {"autoSizeColumnWidth": b(False), "wordWrap": b(True)}}]; o.setdefault("values", []).append({"properties": {"wordWrap": b(True)}})
        o["columnWidth"] = [{"properties": {"value": num(w)}, "selector": {"metadata": f}} for f, w in widths.items()]; return v
    # ------------------------------------------------ 1 The test
    k = K(header=48); g = k.grid; g.row("cards", k.t["card_px"], section=False); g.row("main", None)
    bars = lambda n, box, v, sub: white(k.chart(n, "barChart", box, k.col("Question", "Kind"), [k.m(f"Right V{v}", "Right"), k.m(f"No Answer V{v}", "No answer"), k.m(f"Wrong V{v}", "Wrong")], ("text", f"Version {v}: answers by kind of question"), ("text", sub), f"Stacked bar chart of version {v}: right, no answer and wrong by kind of question.", colours=["anchor", "ink_3", "accent"], legend=True, labels=True, units=1, precision=0, sort=P.by_column("Question", "Kind")))
    out["PageTest"] = ("The test", k, k.shell("Headline Test", ("text", FOOT), nav_width=NAV) + [
        k.card("kpis", g.at("cards", 0, 12), [("Card Right V1", "Right, version 1", "Ref Right V1"), ("Card Right V2", "Right, version 2", "Ref Right V2"), ("Card Wrong V1", "Wrong, version 1", "Ref Wrong V1"), ("Card Wrong V2", "Wrong, version 2", "Ref Wrong V2")],
               "Four figures: right and wrong answers of both versions."),
        bars("v1", g.at("main", 0, 6), 1, "It has the leaflets and the lists, and one simple instruction"),
        bars("v2", g.at("main", 6, 6), 2, "It must name its leaflet, count with a flow, or say that it does not know")])
    # ------------------------------------------------ 2 Our numbers
    k = K(header=48); g = k.grid; g.row("cards", k.t["card_px"], section=False); g.row("table", 240); g.row("main", None, section=False)
    said = [(v, w) for v in (1, 2) for w in ("First", "Second", "Third")]
    out["PageNumbers"] = ("Our numbers", k, k.shell("Headline Numbers", ("text", FOOT), nav_width=NAV) + [
        k.card("kpis", g.at("cards", 0, 12), [("Numbers Right V1", "Right numbers, version 1", "Ref Numbers V1"), ("Numbers Right V2", "Right numbers, version 2", "Ref Numbers V2"), ("Zeros Said", "“0”, when it was not 0", "Ref Zeros"), ("Wait V1", "Usual wait, version 1", "Ref Wait")],
               "Four figures: right numbers of both versions, wrong zeros, and the usual wait."),
        k.table("numbers", g.at("table", 0, 12), [k.col("Question", "Question"), k.col("Question", "Right Answer", "Our list says")] + [k.m(f"V{v} {w}", f"Version {v}, {w.lower()}") for v, w in said], ("text", "Seven questions about our lists, each asked three times"), ("text", "Orange: wrong. Grey: it could not say"),
                "Table of seven number questions with the right answer and what both versions said three times.", sort=P.by_column("Question", "Question"), text_colour={f"V{v} {w}": f"Colour V{v} {w}" for v, w in said}, words=tuple(f"V{v} {w}" for v, w in said)),
        k.chart("wait", "clusteredColumnChart", g.at("main", 0, 12), k.col("Question", "Kind"), [k.m("Wait V1", "Version 1"), k.m("Wait V2", "Version 2")], ("text", "Usual wait for an answer, seconds"), ("text", "Half of the answers took longer. Measured in the test window"), "Column chart of the usual wait by kind of question and version.", colours=["ink_3", "anchor"], legend=True, labels=True, units=1, precision=0, sort=P.by_column("Question", "Kind"))])
    # ------------------------------------------------ 3 Every answer
    k = K(header=48); g = k.grid; g.row("line", 40, section=False); g.row("main", None)
    out["PageAnswers"] = ("Every answer", k, k.shell("Headline Answer", ("text", FOOT), nav_width=NAV) + [
        k.text("right", g.at("line", 0, 7), "Right Answer Line", "title", strong=True, alt="The right answer, written down before the test."),
        k.text("where", g.at("line", 7, 5), "Where Line", "body", colour="ink_2", alt="Where the right answer is."),
        pick(k, g.at("main", 0, 4)),
        fixed(k.table("answers", g.at("main", 4, 8), [k.col("Answer", "Version"), k.col("Answer", "Asked"), k.col("Answer", "Mark"), k.m("Answer Wait", "Wait"), k.col("Answer", "What It Said", "What it said, word for word"), k.col("Answer", "Why This Mark", "Why this mark")], ("text", "The answers"), ("text", "Links and error numbers are left out"),
                "Table of the answers of both versions to the picked question, word for word, with the mark and the reason.", sort=P.by_column("Answer", "Version")),
              {"Answer.Version": 64, "Answer.Asked": 56, "Answer.Mark": 68, "_Measures.Answer Wait": 44, "Answer.What It Said": 400, "Answer.Why This Mark": 160})])
    # ------------------------------------------------ 4 Guide
    k = K(header=48); g = k.grid; g.row("top", 160); g.row("low", 208, section=False); g.row("made", None, section=False)
    out["PageGuide"] = ("Guide", k, k.shell(("text", "Weekend Project 8 of 10. How to read this report, and what is made up"), ("text", FOOT + ". Not safety advice"), nav_width=NAV) + [
        k.table("pages", g.at("top", 0, 12), [k.col("Guide Page", "Page"), k.col("Guide Page", "Question", "Question it answers"), k.col("Guide Page", "How to use it")], ("text", "Pages"), None, "Table of the pages and the question each one answers.", sort=P.by_column("Guide Page", "Page")),
        k.table("words", g.at("low", 0, 5), [k.col("Word", "Term"), k.col("Word", "Meaning")], ("text", "Words"), None, "Table of terms and what they mean.", sort=P.by_column("Word", "Term")),
        k.table("assume", g.at("low", 5, 7), [k.col("Assumption", "Assumption"), k.col("Assumption", "Used"), k.col("Assumption", "Basis", "What it means")], ("text", "What is made up, what is real, and what I assumed"), None, "Table of the assumptions and what they mean.", sort=P.by_column("Assumption", "Assumption")),
        k.table("made", g.at("made", 0, 12), [k.col("Build Step", "Part"), k.col("Build Step", "What it does"), k.col("Build Step", "Why it is there")], ("text", "How it works"), None, "Table of the parts and why each one is there.", sort=P.by_column("Build Step", "Part"))])
    return out
