"""Download the six leaflets of the UK's Health and Safety Executive. python get_leaflets.py <folder>
They are free to use under the Open Government Licence v3.0. They are UK advice, not Malaysian rules."""
import os, sys, urllib.request
D = sys.argv[1]; os.makedirs(D, exist_ok=True)
for n, t in (("indg362", "Noise at work"), ("indg143", "Manual handling at work"), ("indg225", "Preventing slips and trips"), ("indg291", "Using work equipment safely"), ("indg199", "Workplace transport safety"), ("indg457", "Use lift trucks safely")):
    b = urllib.request.urlopen(urllib.request.Request("https://www.hse.gov.uk/pubns/%s.pdf" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read(); assert b[:4] == b"%PDF", n
    f = os.path.join(D, "%s %s.pdf" % (t, n.upper())); open(f, "wb").write(b); print(f, len(b))
