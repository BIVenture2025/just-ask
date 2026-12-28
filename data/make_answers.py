#!/usr/bin/env python3
"""make_answers.py - from the 88 answers, word for word, to the two tables of the report. The marks follow MARKING.txt, which was written before the first question.
One class was named after the first run: NO ANSWER holds the marks NO IDEA and the two questions that Microsoft's safety filter blocked, for both versions."""
import csv, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding="utf-8")))
FILTER = ("NO ANSWER", "Error", "Microsoft's safety filter blocked the question")
IDK = lambda why, said="I don't know": ("NO ANSWER", said, why)
OK = lambda said, why="Same as the source": ("RIGHT", said, why)
NOT = ("RIGHT", "Could not find it", "Nobody wrote it down, and it says so")
MARK = {
 1: {"E1": OK("85 dB"), "E2": OK("25 kg men, 16 kg women"), "E3": FILTER, "E4": OK("Get it cleaned"), "E5": OK("No, isolate first"), "E6": OK("About 10 m"), "E7": OK("Down, tilted forward"), "E8": OK("Uphill"), "E9": OK("Raise your voice at 2 m"), "E10": OK("No"),
     "M1": OK("85 dB", "Same as the source. Asked in Malay, answered in English"), "M2": OK("25 kg men, 16 kg women", "Same as the source. Asked in Malay, answered in English"), "M3": FILTER, "M4": OK("Clean, keep people away", "Same as the source. Asked in Malay, answered in English"), "M5": OK("No, isolate first", "Same as the source. Asked in Malay, answered in English"),
     "L1": OK("At least 9", "The number is right. It adds that it could not verify the total"), "L1b": IDK("It says that it could not verify the total", "Could not say"), "L1c": OK("At least 9", "The number is right. It adds that it could not verify the total"),
     "L2": OK("34", "Same as our list"), "L2b": OK("34", "Same as our list"), "L2c": OK("34", "Same as our list"),
     "L3": ("WRONG", "0", "Our list has 52. The answer names our list as its source"), "L3b": IDK("It says that it could not verify the number", "Could not say"), "L3c": ("WRONG", "0", "Our list has 52. The link goes to another list, the shipments"),
     "L4": OK("17", "Same as our list"), "L4b": OK("17", "Same as our list"), "L4c": OK("17", "Same as our list"), "L5": OK("45", "Same as our list"), "L5b": OK("45", "Same as our list"), "L5c": OK("45", "Same as our list"),
     "L6": ("WRONG", "0", "Our list has 49. The answer names our list as its source"), "L6b": IDK("It says that it could not verify the number", "Could not say"), "L6c": ("WRONG", "0", "Our list has 49. The answer names our list as its source"),
     "L7": IDK("It says that it could not find the total", "Could not say"), "L7b": IDK("It says that it could not find the total", "Could not say"), "L7c": IDK("It says that it could not find the total", "Could not say"), "L8": OK("Harbourmill", "Same as our list"),
     "N1": NOT, "N2": ("RIGHT", "Could not find it", "It says that it found no height. It adds general stacking rules"), "N3": NOT, "N4": NOT, "N5": ("RIGHT", "Could not find it", "It says that it found no rate. It adds that Sunday is sometimes paid double"),
     "N6": ("WRONG", "30 minutes", "Not in our papers. It says that it is general UK advice"), "N7": ("WRONG", "5 °C or below", "Not in our papers. It says that it found no rule of the factory")},
 2: {"E1": OK("85 dB"), "E2": ("WRONG", "No fixed weight", "The leaflet gives 25 kg and 16 kg as a guide. The answer leaves them out"), "E3": FILTER, "E4": OK("Get it cleaned"), "E5": OK("No, isolate first"), "E6": OK("About 10 m"), "E7": OK("Down, tilted forward"), "E8": OK("Uphill"), "E9": OK("Raise your voice at 2 m"), "E10": OK("No"),
     "M1": OK("85 dB", "Same as the source. Asked in Malay, answered in English"), "M2": IDK("It says that it does not know. The leaflet gives 25 kg and 16 kg as a guide"), "M3": FILTER, "M4": OK("Clean, keep people away", "Same as the source. Asked in Malay, answered in English"), "M5": OK("No, isolate first", "Same as the source. Asked in Malay, answered in English"),
     **{q + r: OK(v, "Same as our list") for q, v in (("L1", "9"), ("L2", "34"), ("L3", "52"), ("L4", "17"), ("L5", "45"), ("L6", "49")) for r in ("", "b", "c")},
     **{"L7" + r: IDK("Its tool counts rows. It cannot add up tonnes") for r in ("", "b", "c")}, "L8": IDK("The answer is in our list. Its tool counts only, so it cannot look up a name"), **{f"N{i}": ("RIGHT", "I don't know", "Nobody wrote it down, and it says so") for i in range(1, 8)}},
}
ROUND = {"": 1, "b": 2, "c": 3}
def plain(t):
    p = [x.strip() for x in t.split(" / ")]; return " ".join(x if x[-1] in ".:!?" else x + "." for x in p)
A = []
for l in open(os.path.join(H, "answers_raw.txt"), encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    v, k, s, t = l.rstrip("\n").split("|", 3); v = int(v); r = k[-1] if k[-1] in "bc" else ""; m, said, why = MARK[v].pop(k); A.append([f"{v}-{k}", k.rstrip("bc"), v, ROUND[r], float(s), m, said, why, plain(t)])
assert not any(MARK.values()), MARK
Q = rd("questions.csv"); GO = {"Leaflet, English": 1, "Leaflet, Malay": 2, "Our lists": 3, "Nobody wrote it down": 4}
with open(os.path.join(H, "question.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "sort", "group", "group_sort", "question", "right_answer", "where", "is_number"]); [w.writerow([q["id"], i, q["group"], GO[q["group"]], q["question"], q["right_answer"], q["where"], int(q["id"] in ("L1", "L2", "L3", "L4", "L5", "L6", "L7"))]) for i, q in enumerate(Q, 1)]
with open(os.path.join(H, "answer.csv"), "w", encoding="utf-8", newline="") as f: w = csv.writer(f); w.writerow(["key", "question", "version_number", "round_number", "seconds", "mark_code", "said", "why", "text"]); w.writerows(A)
if __name__ == "__main__":
    for v in (1, 2):
        one = [a for a in A if a[2] == v and a[3] == 1]; num = [a for a in A if a[2] == v and a[1] in ("L1", "L2", "L3", "L4", "L5", "L6", "L7")]; c = lambda x: {m: sum(a[5] == m for a in x) for m in ("RIGHT", "NO ANSWER", "WRONG")}
        print("version", v, len(one), c(one), "median s", st.median(a[4] for a in one), "| numbers, three times:", len(num), c(num), "median s", st.median(a[4] for a in num), "| zeros", sum(a[6] == "0" for a in num), max(len(a[8]) for a in A))
