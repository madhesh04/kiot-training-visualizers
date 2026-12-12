import sys, pathlib; sys.path.insert(0, "/home/claude/kiot-src")
from build_page import build
D = pathlib.Path("/home/claude/kiot-src/d56"); D4=pathlib.Path("/home/claude/kiot-src/d4")
META = dict(
    title="Day 5 · FN — C Structures | KIOT Training",
    lesson="Day 5 · Forenoon", next="an.html", next_title="Day 5 · Afternoon: File Handling",
    crumb="Day 5 · Forenoon · C Structures",
    jump_btn='<a class="btn sm" href="an.html">AN: File Handling ▶</a>',
    toc_title="Day 5 · Forenoon",
    jumps=[("an.html", "Day 5 · AN — File Handling →"), ("../day-04/an.html", "← Day 4 · AN — Pointers"), ("../index.html", "All days")],
    tag="Day 05 · Forenoon · 9:00 AM – 12:15 PM",
    h1='C Programming — <span class="g">Structures</span>',
    intro="A student is a number, a name and marks, all travelling together. A <b>structure</b> packs different types into one record. You'll see how it sits in memory, nest one inside another, build arrays of records, change them through a <b>pointer and the arrow</b>, and meet <b>union, typedef and enum</b>.",
    chips=["struct", "padding", "nested", "array of structures", "pointer ->", "union", "typedef", "enum"],
)
css=(D4/"an.css").read_text()+(D/"common.css").read_text()+(D/"d5fn.css").read_text()
build("/home/claude/kiot-training-visualizers/day-05/fn.html", META, css, (D/"d5fn_body.html").read_text(), (D/"common.js").read_text()+"\n"+(D/"d5fn.js").read_text())
