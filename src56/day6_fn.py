import sys, pathlib; sys.path.insert(0, "/home/claude/kiot-src")
from build_page import build
D = pathlib.Path("/home/claude/kiot-src/d56"); D4=pathlib.Path("/home/claude/kiot-src/d4")
META = dict(
    title="Day 6 · FN — Searching & Sorting | KIOT Training",
    lesson="Day 6 · Forenoon", next="an.html", next_title="Day 6 · Afternoon: Revision & Output Prediction",
    crumb="Day 6 · Forenoon · Searching & Sorting",
    jump_btn='<a class="btn sm" href="an.html">AN: Revision ▶</a>',
    toc_title="Day 6 · Forenoon",
    jumps=[("an.html", "Day 6 · AN — Revision →"), ("../day-05/an.html", "← Day 5 · AN — File Handling"), ("../index.html", "All days")],
    tag="Day 06 · Forenoon · 9:00 AM – 12:15 PM",
    h1='C Programming — <span class="g">Searching &amp; Sorting</span>',
    intro="Finding a value and putting values in order are everyday jobs. You'll watch <b>linear and binary search</b>, then <b>bubble, selection and insertion sort</b> step by step, count their comparisons in a race, and meet <b>Big-O</b> to see why some methods scale and others do not.",
    chips=["linear search", "binary search", "bubble sort", "selection sort", "insertion sort", "Big-O"],
)
css=(D4/"an.css").read_text()+(D/"common.css").read_text()
build("/home/claude/kiot-training-visualizers/day-06/fn.html", META, css, (D/"d6fn_body.html").read_text(), (D/"common.js").read_text()+"\n"+(D/"d6fn.js").read_text())
