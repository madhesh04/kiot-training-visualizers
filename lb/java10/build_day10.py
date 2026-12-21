"""Build day-10/fn.html and day-10/an.html (OOP) on the Day 8/9 Java engine.
Usage: python3 lb/java10/build_day10.py <repo_root> [fn|an|all]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "java8"))
import build_day08 as B

FN = dict(dir="day-10", file="fn.html", content="content10_fn", quiz="quiz10_fn", ls="kiot-j10fn-done", session="9:00–12:15",
 title="Day 10 · FN — OOPs: Classes &amp; Objects | KIOT Training",
 lesson="Day 10 · Forenoon · Classes & Objects", next="../index.html", next_title="All days",
 crumb="Day 10 · Forenoon · Classes & Objects", toc_title="Day 10 · Forenoon · Classes & Objects",
 jumps=[("../day-09/an.html", "← Day 9 · AN — Strings: problem solving"), ("an.html", "Day 10 · AN — Constructors & Encapsulation ▶"), ("../index.html", "All days")],
 demos=["../java10/jv10_fn_demos.js"],
 plan=[
  dict(k="classobj", t="Class, object, attributes and methods", sub=["Blueprint vs real object", "Fields, methods and the dot operator", "Default values", "Practice: 5 problems"], obj="Write a class, create objects with new and call their methods.", m=50, pr="Book · Rectangle · Student average · BankAccount · array of objects"),
  dict(k="thiskw", t="The this keyword", sub=["this = the current object", "Shadowing and this.field", "return this (chaining)", "Practice: 4 problems"], obj="Explain what this refers to and fix the shadowing bug.", m=35, pr="Point · fix the bug · chaining counter · compare two boxes"),
  dict(k="static", t="Static members", sub=["One copy for the whole class", "Static methods and static final", "Why main is static", "Practice: 4 problems"], obj="Decide when a member should be static and use it through the class name.", m=45, pr="Object counter · utility class · constants · auto id"),
  dict(k="memory", t="Object memory: stack and heap", sub=["Variables on the stack, objects on the heap", "Aliases and pass by value", "null and garbage collection", "Practice: 4 problems"], obj="Draw stack and heap for a small program and predict its output.", m=50, pr="Alias · pass an object · pass an int · array of objects"),
 ])

if __name__ == "__main__":
    if B.WHICH in ("fn", "all"): B.page(FN)
    if B.WHICH in ("an", "all"):
        from build_an10 import AN
        B.page(AN)
