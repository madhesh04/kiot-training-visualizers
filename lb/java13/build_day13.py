"""Build day-13/fn.html and day-13/an.html (Inheritance, Polymorphism) on the Day 8/9/10 Java engine.
Usage: python3 lb/java13/build_day13.py <repo_root> [fn|an|all]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "java8"))
import build_day08 as B

FN = dict(dir="day-13", file="fn.html", content="content13_fn", quiz="quiz13_fn", ls="kiot-j13fn-done", session="9:00–12:15",
 title="Day 13 · FN — Inheritance | KIOT Training",
 lesson="Day 13 · Forenoon · Inheritance", next="../index.html", next_title="All days",
 crumb="Day 13 · Forenoon · Inheritance", toc_title="Day 13 · Forenoon · Inheritance",
 jumps=[("../day-10/an.html", "← Day 10 · AN — Constructors & Encapsulation"), ("an.html", "Day 13 · AN — Polymorphism ▶"), ("../index.html", "All days")],
 demos=["../java13/jv13_fn_demos.js"],
 plan=[
  dict(k="inherit", t="Inheritance: extends and its kinds", sub=["is-a and the extends keyword", "Single, multilevel, hierarchical", "private / protected and Object", "Practice: 4 problems"], obj="Write a child class that reuses a parent and tell the three kinds of inheritance apart.", m=55, pr="Vehicle and Bike · Person chain · Shape children · Savings account"),
  dict(k="superkw", t="The super keyword", sub=["super(...) for constructors", "super.method() and super.field", "The no-matching-constructor error", "Practice: 4 problems"], obj="Use super to pass data up and to reuse the parent's method.", m=45, pr="Person/Employee · Bank rate · hidden field · Box volume"),
  dict(k="order", t="Constructor execution order", sub=["Parent first, always", "Implicit super()", "Field initialisers", "Practice: 4 problems"], obj="Predict the exact order in which a chain of constructors prints.", m=45, pr="Three-level chain · arguments up the chain · object counter · computed super"),
  dict(k="nomulti", t="Why no multiple inheritance with classes", sub=["Ambiguity and the diamond", "Multilevel is fine", "Interfaces as the alternative", "Practice: 4 problems"], obj="Explain why a class has one parent and choose a design that avoids the problem.", m=35, pr="Animal chain · Person to Manager · School siblings · Calculator chain"),
 ])

if __name__ == "__main__":
    if B.WHICH in ("fn", "all"): B.page(FN)
    if B.WHICH in ("an", "all"):
        from build_an13 import AN
        B.page(AN)
