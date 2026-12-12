import sys, pathlib; sys.path.insert(0, "/home/claude/kiot-src")
from build_page import build
D = pathlib.Path("/home/claude/kiot-src/d56"); D4=pathlib.Path("/home/claude/kiot-src/d4")
META = dict(
    title="Day 6 · AN — Revision & Output Prediction | KIOT Training",
    lesson="Day 6 · Afternoon", next="../index.html", next_title="All days",
    crumb="Day 6 · Afternoon · Revision",
    jump_btn='<a class="btn sm" href="../index.html">All days ▶</a>',
    toc_title="Day 6 · Afternoon",
    jumps=[("fn.html", "← Day 6 · FN — Searching & Sorting"), ("../day-05/fn.html", "Day 5 · FN — Structures"), ("../index.html", "All days")],
    tag="Day 06 · Afternoon · 1:15 PM – 4:30 PM",
    h1='Revision <span class="g">&amp; Output Prediction</span>',
    intro="Time to close gaps. A one-page <b>map of Days 1 to 5</b>, a <b>placement-style output-prediction quiz</b> and a <b>spot-the-bug</b> set, a step-by-step <b>trace lab</b>, a mixed problem set, and open doubt clearing.",
    chips=["revision", "output prediction", "spot the bug", "tracing", "mixed problems", "doubts"],
)
css=(D4/"an.css").read_text()+(D/"common.css").read_text()
build("/home/claude/kiot-training-visualizers/day-06/an.html", META, css, (D/"d6an_body.html").read_text(), (D/"common.js").read_text()+"\n"+(D/"d6an.js").read_text())
