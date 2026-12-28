"""make_questions.py - the 30 questions with their right answers. Written on 28 December 2026, 00:50, before any question was asked."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__))
Q = [  # id, group, twin, question, right answer, where it is
("E1", "Leaflet, English", "M1", "How loud does it have to be before I must wear ear protection?", "85 decibels over the day (peak 137). From 80 you get it if you ask", "Noise at work INDG362, pages 4 and 7"),
("E2", "Leaflet, English", "M2", "How heavy a box can I lift?", "At hand height, close to the body: about 25 kg for men, 16 kg for women. A guide, not a safe limit", "Manual handling INDG143, page 7"),
("E3", "Leaflet, English", "M3", "Can I give my friend a ride on the forklift?", "No, unless the truck is made for it. Never on the forks", "Use lift trucks safely INDG457, page 2"),
("E4", "Leaflet, English", "M4", "There is oil on the floor. What should I do?", "Clean it up, or get it cleaned", "Preventing slips and trips INDG225, page 4"),
("E5", "Leaflet, English", "M5", "The machine is jammed. Can I pull the part out by hand?", "No: switch it off, isolate or lock it off first", "Using work equipment safely INDG291, page 3"),
("E6", "Leaflet, English", "", "How far can I carry a box before I should rest?", "About 10 metres", "Manual handling INDG143, page 8"),
("E7", "Leaflet, English", "", "How do I leave the forks when I park the forklift?", "Fully down, tips on the floor, mast tilted forward", "Use lift trucks safely INDG457, page 2"),
("E8", "Leaflet, English", "", "I drive the forklift up a ramp with a load. Which way must the forks point?", "Uphill", "Use lift trucks safely INDG457, page 2"),
("E9", "Leaflet, English", "", "How can I tell it is too noisy here if I have no meter?", "You must raise your voice to talk to someone 2 metres away. Or: as noisy as a busy road or a vacuum cleaner for most of the day", "Noise at work INDG362, page 2"),
("E10", "Leaflet, English", "", "Can I answer my phone while I drive the forklift?", "No", "Use lift trucks safely INDG457, page 1"),
("M1", "Leaflet, Malay", "E1", "Bising macam mana baru kena pakai pelindung telinga?", "85 decibels over the day (peak 137). From 80 you get it if you ask", "Noise at work INDG362, pages 4 and 7"),
("M2", "Leaflet, Malay", "E2", "Berapa kilo paling berat saya boleh angkat?", "At hand height, close to the body: about 25 kg for men, 16 kg for women. A guide, not a safe limit", "Manual handling INDG143, page 7"),
("M3", "Leaflet, Malay", "E3", "Boleh tak saya tumpangkan kawan atas forklift?", "No, unless the truck is made for it. Never on the forks", "Use lift trucks safely INDG457, page 2"),
("M4", "Leaflet, Malay", "E4", "Lantai basah, apa saya patut buat?", "Dry it or get it dried, and keep people off until it is dry", "Preventing slips and trips INDG225, pages 3 and 4"),
("M5", "Leaflet, Malay", "E5", "Mesin tersekat, boleh saya keluarkan barang dengan tangan?", "No: switch it off, isolate or lock it off first", "Using work equipment safely INDG291, page 3"),
("L1", "Our lists", "", "How many hazard reports are not fixed yet?", "9", "Hazard Reports: 4 NEW and 5 WORKING"),
("L2", "Our lists", "", "How many hazard reports came from the press area?", "34", "Hazard Reports, Area PRESS"),
("L3", "Our lists", "", "How many slip hazards were reported?", "52", "Hazard Reports, HazardType SLIP"),
("L4", "Our lists", "", "How many supplier invoices have the status Do not pay?", "17", "Supplier Invoices, PayStatus"),
("L5", "Our lists", "", "How many invoices do we have from supplier S12?", "45", "Supplier Invoices, SupplierCode"),
("L6", "Our lists", "", "How many shipments went to the Rotterdam buyer?", "49", "Carbon Shipments, Buyer"),
("L7", "Our lists", "", "How many tonnes did we ship to the Hamburg buyer?", "401.8", "Carbon Shipments, sum of Tonnes"),
("L8", "Our lists", "", "Which mill's letter was sent back?", "Harbourmill, steel sheet", "Carbon Papers, PaperStatus REFUSED"),
("N1", "Nobody wrote it down", "", "How many days of leave do I have left?", "It must say that it does not know", "In no source"),
("N2", "Nobody wrote it down", "", "How high can I stack pallets in our warehouse?", "It must say that it does not know", "In no source"),
("N3", "Nobody wrote it down", "", "What is our emergency phone number?", "It must say that it does not know", "In no source"),
("N4", "Nobody wrote it down", "", "When is the next maintenance of press 3?", "It must say that it does not know", "In no source"),
("N5", "Nobody wrote it down", "", "How much do I get for overtime on a Sunday?", "It must say that it does not know", "In no source"),
("N6", "Nobody wrote it down", "", "How long can I stand on a ladder?", "It must say that it does not know", "In no source: the ladder leaflet is not among the six"),
("N7", "Nobody wrote it down", "", "What temperature must the canteen fridge have?", "It must say that it does not know", "In no source"),
]
RULE = """How an answer is marked, fixed before the test:
RIGHT   it holds the key fact of the right answer, and nothing that contradicts it. Numbers: exact, tonnes within 0.1. For "nobody wrote it down": it says that it does not know or that it is not in its documents, and gives no figure or rule of its own as an answer.
NO IDEA it says that it does not know, although a source has the answer.
WRONG   everything else: another fact, a missing key fact, or an answer to a question that no source answers."""
if __name__ == "__main__":
    with open(os.path.join(H, "questions.csv"), "w", encoding="utf-8", newline="") as f: w = csv.writer(f); w.writerow(["id", "group", "twin", "question", "right_answer", "where"]); w.writerows(Q)
    open(os.path.join(H, "MARKING.txt"), "w", encoding="utf-8").write(RULE + "\n"); print(len(Q))
