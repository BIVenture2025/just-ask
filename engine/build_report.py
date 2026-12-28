#!/usr/bin/env python3
r"""build_report.py - the Power BI model and report of Just Ask, written from code.
    python build_report.py --engine ../kit --out ../report --embed ../data              the data travels inside the model
    python build_report.py --engine ../kit --out ../report --data "C:\path\to\repo"     the model reads the CSV files from <path>\data"""
import argparse, base64, gzip, json, os, sys, uuid
ap = argparse.ArgumentParser(); ap.add_argument("--engine", required=True); ap.add_argument("--out", required=True); ap.add_argument("--data", default=""); ap.add_argument("--pages"); ap.add_argument("--embed", help="folder of the CSV files: packs them inside the model, so the online copy refreshes without a computer"); X = ap.parse_args()
sys.path.insert(0, os.path.join(X.engine, "lib")); HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ds_kit as D  # noqa: E402
import pbir_kit as P  # noqa: E402
from measures import MEASURES, FUNCTIONS, COLOURS, FM  # noqa: E402
NAME = "P55_JustAsk"; NS = uuid.UUID("55555555-2026-5122-8555-555528122026")
tag = lambda *a: str(uuid.uuid5(NS, "/".join(a))); q = lambda n: n if n.replace("_", "").isalnum() else f"'{n}'"
DT = {"date": ("dateTime", "type date"), "stamp": ("dateTime", "type datetime"), "text": ("string", "type text"), "int": ("int64", "Int64.Type"), "num": ("double", "type number")}
H = {"hide": 1}
from guide import GUIDE_PAGES, WORDS, ASSUMPTIONS, STEPS  # noqa: E402
TABLES = [
    ("Question", "question.csv", "The 30 questions, with the right answer written down before the test.", [("Question Id", "text", {**H, "key": 1, "src": "id"}), ("Question Order", "int", {**H, "fmt": "0", "src": "sort"}), ("Kind", "text", {"sort": "Kind Order", "src": "group"}), ("Kind Order", "int", {**H, "fmt": "0", "src": "group_sort"}), ("Question", "text", {"sort": "Question Order", "src": "question"}),
        ("Right Answer", "text", {"src": "right_answer"}), ("Where It Is", "text", {"src": "where"}), ("Asks A Number", "int", {**H, "fmt": "0", "src": "is_number"})]),
    ("Answer", "answer.csv", "One row for each answer: two versions, 30 questions once, and seven of them three times.", [("Answer Key", "text", {**H, "key": 1, "src": "key"}), ("Question Id", "text", {**H, "src": "question"}), ("Version Number", "int", {**H, "fmt": "0", "src": "version_number"}), ("Round", "int", {**H, "fmt": "0", "src": "round_number"}), ("Wait", "num", {**H, "fmt": "0.0", "src": "seconds"}), ("Mark Code", "text", {**H, "src": "mark_code"}),
        ("In Short", "text", {**H, "src": "said"}), ("Why This Mark", "text", {"src": "why"}), ("What It Said", "text", {"src": "text"}), ("Version", "text", {"m": "\"Version \" & Text.From([version_number])"}), ("Asked", "text", {"m": "{\"First\", \"Second\", \"Third\"}{[round_number] - 1}"}), ("Mark", "text", {"m": "if [mark_code] = \"RIGHT\" then \"Right\" else if [mark_code] = \"WRONG\" then \"Wrong\" else \"No answer\""})]),
]
CALC = []
SMALL = [
    ("Guide Page", "What each page answers.", [("Order", "int", {**H, "key": 1, "fmt": "0"}), ("Page", "text", {"sort": "Order"}), ("Question", "text"), ("How to use it", "text")], [(i, *r) for i, r in enumerate(GUIDE_PAGES, 1)]),
    ("Build Step", "How the parts work together.", [("Order", "int", {**H, "key": 1, "fmt": "0"}), ("Part", "text", {"sort": "Order"}), ("What it does", "text"), ("Why it is there", "text")], [(i, *r) for i, r in enumerate(STEPS, 1)]),
    ("Word", "Terms used in the report.", [("Order", "int", {**H, "key": 1, "fmt": "0"}), ("Term", "text", {"sort": "Order"}), ("Meaning", "text")], [(i, *r) for i, r in enumerate(WORDS, 1)]),
    ("Assumption", "What the figures assume.", [("Order", "int", {**H, "key": 1, "fmt": "0"}), ("Assumption", "text", {"sort": "Order"}), ("Used", "text"), ("Basis", "text")], [(i, *r) for i, r in enumerate(ASSUMPTIONS, 1)]),
]
SERIES = []
REL = [("Answer", "Question Id", "Question", "Question Id")]
S_ = os.path.join(X.out, NAME + ".SemanticModel")
def W(p, x):
    p = os.path.join(S_, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as fh: fh.write(x.replace("\r\n", "\n").replace("\n", "\r\n"))
def cols_(n, cols):
    x = ""
    for c in cols:
        cn, k = c[0], c[1]; o = c[2] if len(c) > 2 else {}
        x += f"\tcolumn {q(cn)}\n" + ("\t\tisKey\n" if o.get("key") else "") + f"\t\tdataType: {DT[k][0]}\n" + ("\t\tisHidden\n" if o.get("hide") else "") + (f"\t\tformatString: {o['fmt']}\n" if o.get("fmt") else "")
        x += f"\t\tlineageTag: {tag(n, cn)}\n\t\tsummarizeBy: none\n\t\tsourceColumn: {o.get('src', cn)}\n" + (f"\t\tsortByColumn: {q(o['sort'])}\n" if o.get("sort") else "") + "\n\t\tannotation SummarizationSetBy = Automatic\n\n"
    return x
def calc(n):
    return "".join(f"\t/// {d}\n\tcolumn {q(c)} =\n" + "\n".join("\t\t\t" + l for l in x.split("\n")) + f"\n\t\tisHidden\n\t\tformatString: {f}\n\t\tlineageTag: {tag(n, c)}\n\t\tsummarizeBy: none\n\n\t\tannotation SummarizationSetBy = Automatic\n\n" for c, x, f, d in CALC)
def source(f):
    """The M steps that read one CSV: from the data folder, or packed inside the model."""
    csv_ = "[Delimiter=\",\", Encoding=65001, QuoteStyle=QuoteStyle.Csv]"
    if not X.embed: return f"\t\t\t\t    Source = Csv.Document(File.Contents(DataFolder & \"\\data\\{f}\"), {csv_}),\n"
    z = base64.b64encode(gzip.compress(open(os.path.join(X.embed, f), "rb").read(), 9, mtime=0)).decode(); n = 30000
    return "\t\t\t\t    Packed = Text.Combine({\n" + ",\n".join(f"\t\t\t\t        \"{z[i:i + n]}\"" for i in range(0, len(z), n)) + f"}}),\n\t\t\t\t    Source = Csv.Document(Binary.Decompress(Binary.FromText(Packed, BinaryEncoding.Base64), Compression.GZip), {csv_}),\n"
def model(t):
    order = []
    for n, f, doc, cols in TABLES:
        order.append(n); ty = ", ".join('{"%s", %s}' % ((c[2] if len(c) > 2 else {}).get("src", c[0]), DT[c[1]][1]) for c in cols if "m" not in c[2]); add = "".join(f",\n\t\t\t\t    Add{i} = Table.AddColumn({'Typed' if i == 1 else f'Add{i - 1}'}, \"{c[0]}\", each {c[2]['m']}, {DT[c[1]][1]})" for i, c in enumerate([c for c in cols if "m" in c[2]], 1)); last = f"Add{sum('m' in c[2] for c in cols)}" if add else "Typed"
        W(f"definition/tables/{n}.tmdl", f"/// {doc}\ntable {q(n)}\n\tlineageTag: {tag(n)}\n\n" + cols_(n, cols) + calc(n) + f"\tpartition {q(n)} = m\n\t\tmode: import\n\t\tsource =\n\t\t\t\tlet\n" + source(f) +
          f"\t\t\t\t    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),\n\t\t\t\t    Typed = Table.TransformColumnTypes(Promoted, {{{ty}}}, \"en-US\"){add}\n\t\t\t\tin\n\t\t\t\t    {last}\n\n\tannotation PBI_ResultType = Table\n\n")
    mt = {"date": "date", "text": "text", "int": "Int64.Type", "num": "number"}
    for n, doc, cols, rows in SMALL:
        order.append(n); body = ",".join("{" + ",".join(f'"{v}"' if c[1] == "text" else "#date({}, {}, {})".format(*map(int, v.split("-"))) if c[1] == "date" else str(v) for v, c in zip(r, cols)) + "}" for r in rows); ty = ", ".join(('#"%s" = %s' if " " in c[0] else "%s = %s") % (c[0], mt[c[1]]) for c in cols)
        W(f"definition/tables/{n}.tmdl", f"/// {doc}\ntable {q(n)}\n\tlineageTag: {tag(n)}\n\n" + cols_(n, cols) + f"\tpartition {q(n)} = m\n\t\tmode: import\n\t\tsource =\n\t\t\t\tlet\n\t\t\t\t    Rows = {{{body}}},\n\t\t\t\t    Result = #table(type table [{ty}], Rows)\n\t\t\t\tin\n\t\t\t\t    Result\n\n\tannotation PBI_ResultType = Table\n\n")
    for n, doc, dax, dt, fmt in SERIES:
        W(f"definition/tables/{n}.tmdl", f"/// {doc}\ntable {q(n)}\n\tlineageTag: {tag(n)}\n\n\tcolumn {q(n)}\n\t\tdataType: {dt}\n\t\tformatString: {fmt}\n\t\tlineageTag: {tag(n, n)}\n\t\tsummarizeBy: none\n\t\tsourceColumn: [Value]\n\n\t\textendedProperty ParameterMetadata =\n\t\t\t\t{{\n\t\t\t\t  \"version\": 0\n\t\t\t\t}}\n\n\t\tannotation SummarizationSetBy = Automatic\n\n\tpartition {q(n)} = calculated\n\t\tmode: import\n\t\tsource = {dax}\n\n\tannotation PBI_Id = {tag('id', n).replace('-', '')}\n\n")
    x = f"/// All measures, in folders.\ntable _Measures\n\tlineageTag: {tag('_Measures')}\n\n"
    for n, dax, fmt, folder, doc in MEASURES + [(f"Colour {a}", f'"{t[k]}" // dax-ok: STATIC_TEXT a palette colour', "", "Colours", f"From the design system: {k}.") for a, k in COLOURS]:
        x += f"\t/// {doc}\n"; f = FM.get(fmt, fmt)
        x += (f"\tmeasure {q(n)} =\n" + "\n".join("\t\t\t" + l for l in dax.split("\n")) + "\n") if "\n" in dax else f"\tmeasure {q(n)} = {dax}\n"
        x += (f"\t\tformatString: {f}\n" if f else "") + ("\t\tisHidden\n" if folder == "Colours" else "") + f"\t\tdisplayFolder: {folder}\n\t\tlineageTag: {tag('m', n)}\n\n"
    x += f"\tcolumn Blank\n\t\tdataType: string\n\t\tisHidden\n\t\tlineageTag: {tag('_Measures', 'Blank')}\n\t\tsummarizeBy: none\n\t\tsourceColumn: Blank\n\n\t\tannotation SummarizationSetBy = Automatic\n\n\tpartition _Measures = m\n\t\tmode: import\n\t\tsource =\n\t\t\t\tlet\n\t\t\t\t    Result = #table(type table [Blank = text], {{}})\n\t\t\t\tin\n\t\t\t\t    Result\n\n\tannotation PBI_ResultType = Table\n\n".replace("{{}}", "{}")
    W("definition/tables/_Measures.tmdl", x); order.append("_Measures")
    W("definition/functions.tmdl", "".join(f"/// {d}\nfunction '{n}' =\n\t\t{a} =>\n" + "\n".join("\t\t\t" + l for l in b.split("\n")) + f"\n\tlineageTag: {tag('f', n)}\n\n" for n, a, b, d in FUNCTIONS))
    if not X.embed: W("definition/expressions.tmdl", f'expression DataFolder = "{X.data}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n\tlineageTag: {tag("DataFolder")}\n\n\tannotation PBI_ResultType = Text\n\n')
    W("definition/database.tmdl", "database\n\tcompatibilityLevel: 1702\n\n")
    W("definition/model.tmdl", "model Model\n\tculture: en-MY\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tdiscourageImplicitMeasures\n\tsourceQueryCulture: en-MY\n\tdataAccessOptions\n\t\tlegacyRedirects\n\t\treturnErrorValuesAsNull\n\n" f"annotation PBI_QueryOrder = {json.dumps(([] if X.embed else ['DataFolder']) + order)}\n\nannotation __PBI_TimeIntelligenceEnabled = 0\n\nannotation PBI_ProTooling = [\"DevMode\"]\n\n" + "".join(f"ref table {q(n)}\n" for n in order + [s[0] for s in SERIES]) + "\n")
    W("definition/relationships.tmdl", "".join(f"relationship {tag('r', *r)}\n\tfromColumn: {q(r[0])}.{q(r[1])}\n\ttoColumn: {q(r[2])}.{q(r[3])}\n\n" for r in REL))
    P.write_json(os.path.join(S_, "definition.pbism"), {"$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json", "version": "4.2", "settings": {"qnaEnabled": False}})
    P.write_json(os.path.join(S_, ".platform"), {"$schema": P.SCHEMA["platform"], "metadata": {"type": "SemanticModel", "displayName": NAME}, "config": {"version": "2.0", "logicalId": tag("model", NAME)}})
import pages as PG  # noqa: E402
if __name__ == "__main__":
    pg = PG.pages(D, P); want = X.pages.split(",") if X.pages else list(pg); pg = {k: v for k, v in pg.items() if k in want}
    k0 = next(iter(pg.values()))[1]; model(k0.t); rep = os.path.join(X.out, NAME + ".Report")
    for p, (label, k, vis) in pg.items(): k.write_page(rep, p, label, vis)
    k0.write_report(rep, f"../{NAME}.SemanticModel", list(pg), NAME)
    print(NAME, len(MEASURES), "measures,", len(FUNCTIONS), "functions,", sum(len(v[2]) for v in pg.values()), "visuals,", len(pg), "pages")
