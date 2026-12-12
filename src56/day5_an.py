import sys, pathlib; sys.path.insert(0, "/home/claude/kiot-src")
from build_page import build
D = pathlib.Path("/home/claude/kiot-src/d56"); D4=pathlib.Path("/home/claude/kiot-src/d4")
META = dict(
    title="Day 5 · AN — C File Handling | KIOT Training",
    lesson="Day 5 · Afternoon", next="../day-06/fn.html", next_title="Day 6 · Forenoon: Searching & Sorting",
    crumb="Day 5 · Afternoon · C File Handling",
    jump_btn='<a class="btn sm" href="../day-06/fn.html">Day 6 ▶</a>',
    toc_title="Day 5 · Afternoon",
    jumps=[("fn.html", "← Day 5 · FN — Structures"), ("../day-06/fn.html", "Day 6 · FN — Searching & Sorting →"), ("../index.html", "All days")],
    tag="Day 05 · Afternoon · 1:15 PM – 4:30 PM",
    h1='C Programming — <span class="g">File Handling</span>',
    intro="Variables vanish when the program ends; files stay. You'll learn the four steps of every file program, the <b>fopen modes</b>, text and binary reading and writing, and how to fail safely. The <b>Hands-on File Lab</b> lets you run file statements yourself and watch the disk, the buffer and the position, then copy the C program it writes.",
    chips=["FILE *", "fopen modes", "buffer & position", "fprintf / fscanf", "fgets / fputs", "fread / fwrite", "errors", "argc / argv"],
)
css=(D4/"an.css").read_text()+(D/"common.css").read_text()
build("/home/claude/kiot-training-visualizers/day-05/an.html", META, css, (D/"d5an_body.html").read_text(), (D/"common.js").read_text()+"\n"+(D/"d5an.js").read_text())
