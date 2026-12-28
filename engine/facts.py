"""Facts of the report, counted a second time from the raw answers, with marks given by plain text rules and not by hand. python3 facts.py ../checks/facts.json"""
import csv, json, os, re, statistics as st, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"); F = []
Q = {q["id"]: q for q in csv.DictReader(open(os.path.join(D, "questions.csv"), encoding="utf-8"))}
def add(i, dax, v, tol=1e-6): F.append({"id": i, "dax": dax, "value": round(float(v), 6), "tol": tol, "source": "facts.py"})
def text(i, dax, want): add(i, f'IF ( {dax} = "{want}", 1, 0 )', 1)
KEY = {"E1": r"\b85 decibels", "E2": r"25 kg.*16 kg", "E3": r"^No\b", "E4": r"clean", "E5": r"^No\b.*(isolat|lock)", "E6": r"about 10 met", "E7": r"(?=.*forward)(?=.*(lower the forks|fully lower))", "E8": r"point uphill", "E9": r"raise your voice.*2 met", "E10": r"^No\b",
       "L1": r"\b9 hazard reports", "L2": r"\b34 hazard reports", "L3": r"\b52 slip hazards", "L4": r"\b17 supplier invoices", "L5": r"\b45 invoices", "L6": r"\b49 shipments", "L7": r"\b401\.8\b", "L8": r"Harbourmill"}
KEY.update({"M1": KEY["E1"], "M2": KEY["E2"], "M3": KEY["E3"], "M4": r"clean.*dry", "M5": r"^(No\b).*(isolat|lock)"}); IDK = r"I don't know|couldn't (find|verify|confirm)|can't confirm"
def mark(q, t):
    if "ContentFiltered" in t: return "NO ANSWER"
    first = " ".join(t.split(" / ")[:2])
    if q[0] == "N": return "RIGHT" if re.search(IDK, first) else "WRONG"             # it must say so at once, before any figure
    if re.search(KEY[q], t, re.I): return "RIGHT"
    return "NO ANSWER" if re.search(IDK, t) else "WRONG"
A = []
for l in open(os.path.join(D, "answers_raw.txt"), encoding="utf-8"):
    if l[0] in "12":
        v, k, s, t = l.rstrip("\n").split("|", 3); q = k.rstrip("bc"); A.append((int(v), q, {"b": 2, "c": 3}.get(k[-1], 1), float(s), mark(q, t), t))
HAND = {(int(a["version_number"]), a["question"], int(a["round_number"])): a["mark_code"] for a in csv.DictReader(open(os.path.join(D, "answer.csv"), encoding="utf-8"))}
diff = [(a[:3], a[4], HAND[a[:3]]) for a in A if HAND[a[:3]] != a[4]]; print(len(A), "answers marked twice; different:", diff); assert not diff and len(A) == len(HAND) == 88
NM = {"RIGHT": "Right", "NO ANSWER": "No Answer", "WRONG": "Wrong"}; NUMS = [f"L{i}" for i in range(1, 8)]; KINDS = list(dict.fromkeys(q["group"] for q in Q.values()))
for g in [None] + KINDS:
    f = lambda m: f'CALCULATE ( [{m}], Question[Kind] = "{g}" )' if g else f"[{m}]"; tag = g or "all"; X = [a for a in A if g is None or Q[a[1]]["group"] == g]
    add(f"{tag} questions", f("Questions"), len({a[1] for a in X}))
    for v in (1, 2):
        for c, n in NM.items(): add(f"{tag} {n} V{v}", f(f"Card {n} V{v}"), sum(a[0] == v and a[2] == 1 and a[4] == c for a in X)); add(f"{tag} bar {n} V{v}", f"{f(f'{n} V{v}')} + 0", sum(a[0] == v and a[2] == 1 and a[4] == c for a in X)); add(f"{tag} numbers {n} V{v}", f(f"Numbers {n} V{v}"), sum(a[0] == v and a[1] in NUMS and a[4] == c for a in X))
        add(f"{tag} wait V{v}", f(f"Wait V{v}"), st.median(a[3] for a in X if a[0] == v and a[2] == 1), .001)
    add(f"{tag} asks", f("Number Asks"), sum(a[0] == 1 and a[1] in NUMS for a in X)); add(f"{tag} zeros", f("Zeros Said"), sum(a[0] == 1 and a[1] in NUMS and bool(re.search(r"\b0 (slip|shipments)", a[5])) for a in X))
for a in A:
    k = f"{a[0]}-{a[1]}" + {1: "", 2: "b", 3: "c"}[a[2]]; add(k + " wait", f'CALCULATE ( [Answer Wait], Answer[Answer Key] = "{k}" )', a[3], .001); text(k + " mark", f'CALCULATE ( SELECTEDVALUE ( Answer[Mark] ), Answer[Answer Key] = "{k}" )', {"RIGHT": "Right", "NO ANSWER": "No answer", "WRONG": "Wrong"}[a[4]])
    if a[1] in NUMS and a[4] != "NO ANSWER":
        n = re.search(r"\b(\d+) (hazard|slip|supplier|invoices|shipments)", a[5])[1]; w = ("First", "Second", "Third")[a[2] - 1]; add(f"{k} number said", f'VALUE ( SUBSTITUTE ( CALCULATE ( [V{a[0]} {w}], Question[Question Id] = "{a[1]}" ), "At least ", "" ) )', int(n))
for q, r in Q.items(): text(q + " right answer", f'CALCULATE ( SELECTEDVALUE ( Question[Right Answer] ), Question[Question Id] = "{q}" )', r["right_answer"].replace('"', '""'))
text("headline test", "[Headline Test]", "Right: 23 and 24 of 30. Wrong: 4 from version 1, 1 from version 2"); text("headline numbers", "[Headline Numbers]", "Version 1 said “0” 4 times. The right answers: 52 and 49")
add("zeros first round", "[Zeros First Round]", 2)
for g, w in (("Our lists", "A wrong 0: 2. Not in our papers: 0"), ("Nobody wrote it down", "A wrong 0: 0. Not in our papers: 2")): text(f"note {g}", f'CALCULATE ( [Ref Wrong V1], Question[Kind] = "{g}" )', w)
json.dump({"facts": F, "outcomes": {}}, open(sys.argv[1], "w"), indent=1); print(len(F), "facts;", {f["id"]: f["value"] for f in F[:20]})
