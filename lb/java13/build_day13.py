"""Build day-13/fn.html and day-13/an.html (Abstraction, Interface) on the Day 8/9/10 Java engine.
Usage: python3 lb/java13/build_day13.py <repo_root> [fn|an|all]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "java8"))
import build_day08 as B

FN = dict(dir="day-13", file="fn.html", content="content13_fn", quiz="quiz13_fn", ls="kiot-j13fn-done", session="9:00–12:15",
 title="Day 13 · FN — Abstraction | KIOT Training",
 lesson="Day 13 · Forenoon · Abstraction", next="../index.html", next_title="All days",
 crumb="Day 13 · Forenoon · Abstraction", toc_title="Day 13 · Forenoon · Abstraction",
 jumps=[("../day-12/an.html", "← Day 12 · AN — Polymorphism"), ("an.html", "Day 13 · AN — Interface ▶"), ("../index.html", "All days")],
 demos=["../java13/jv13_fn_demos.js"],
 plan=[
  dict(k="abstract", t="Abstract classes and methods", sub=["abstract class and abstract method", "Concrete methods inside it", "Why you cannot use new", "Practice: 4 problems"], obj="Declare an abstract class, fill its gaps in children and use it as a reference type.", m=70, pr="Animal sounds · Shape areas · Staff bonus · Vehicle wheels"),
  dict(k="absctor", t="Constructors in abstract classes", sub=["super(...) from the child", "Parent-first order", "Shared fields and counters", "Practice: 4 problems"], obj="Initialise shared state through an abstract parent's constructor and predict the order.", m=50, pr="Person and role · Machine order · Calc two numbers · Ticket counter"),
  dict(k="template", t="Template-style design", sub=["Fixed order, open steps", "final template and hooks", "Reducing repeated code", "Practice: 4 problems"], obj="Write a template method whose varying steps are abstract.", m=60, pr="Greeter · Counter loop · Game turns · Result with hook"),
 ])

if __name__ == "__main__":
    if B.WHICH in ("fn", "all"): B.page(FN)
    if B.WHICH in ("an", "all"):
        from build_an13 import AN
        B.page(AN)
