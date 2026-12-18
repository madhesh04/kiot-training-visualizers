"""Build day-09/fn.html and day-09/an.html (Java Strings) on the Day 8/7 Java engine.
Usage: python3 lb/java9/build_day09.py <repo_root> [fn|an|all]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "java8"))
import build_day08 as B

FN = dict(dir="day-09", file="fn.html", content="content9_fn", quiz="quiz9_fn", ls="kiot-j9fn-done", session="9:00–12:15",
 title="Day 9 · FN — Strings in Java: Immutability, Methods &amp; StringBuilder | KIOT Training",
 lesson="Day 9 · Forenoon · Java Strings", next="../index.html", next_title="All days",
 crumb="Day 9 · Forenoon · Java Strings", toc_title="Day 9 · Forenoon · Strings",
 jumps=[("../day-08/an.html", "← Day 8 · AN — Two pointers, prefix sum"), ("an.html", "Day 9 · AN — Strings: problem solving ▶"), ("../index.html", "All days")],
 demos=["../java9/jv9_fn_demos.js"],
 plan=[
  dict(k="immut", t="Immutability and the String pool", sub=["Literal vs new String", "== versus equals", "Why a String never changes", "Practice: 5 problems"], obj="Explain the String pool and choose equals instead of == for text.", m=40, pr="equals · equalsIgnoreCase · fix the ignored result"),
  dict(k="access", t="length · charAt · substring · indexOf", sub=["Index starts at 0", "substring end is excluded", "indexOf returns -1", "Loop over every character"], obj="Read, slice and search a String and loop over its characters.", m=35, pr="Vowel count · reverse with charAt · email split"),
  dict(k="more", t="Compare, convert, clean and split", sub=["equals, compareTo", "toUpperCase, trim, replace", "split and join", "Scanner: next vs nextLine"], obj="Clean and split a sentence and compare Strings correctly.", m=40, pr="Word count · reverse words · capitalise words"),
  dict(k="sb", t="StringBuilder", sub=["append, insert, delete, reverse", "setCharAt and toString", "Chaining", "Palindrome with reverse"], obj="Edit text in place with StringBuilder and convert back to a String.", m=35, pr="Reverse · remove vowels · join with commas"),
  dict(k="compare", t="String vs StringBuilder vs StringBuffer", sub=["Mutable or not", "Thread safety and speed", "Which class to choose"], obj="Choose the right class and justify it in one sentence.", m=30, pr="Star triangle · join words · same code on StringBuffer"),
 ])

AN = dict(dir="day-09", file="an.html", content="content9_an", quiz="quiz9_an", ls="kiot-j9an-done", session="1:15–4:30",
 title="Day 9 · AN — Strings: Problem Solving | KIOT Training",
 lesson="Day 9 · Afternoon · Strings Problem Solving", next="../index.html", next_title="All days",
 crumb="Day 9 · Afternoon · Problem Solving", toc_title="Day 9 · Afternoon · Strings",
 jumps=[("fn.html", "← Day 9 · FN — Strings in Java"), ("../index.html", "All days")],
 demos=["../java9/jv9_an_demos.js"],
 plan=[
  dict(k="charcls", t="Character class methods", sub=["isDigit, isLetter, isUpperCase", "ch - '0' and ch - 'a'", "Caesar shift", "Problem ladder (5 problems)"], obj="Classify and convert single characters with the Character class and char arithmetic.", m=35, pr="Count letters and digits · toggle case · Caesar · password check"),
  dict(k="freq", t="Frequency arrays", sub=["cnt[ch - 'a']++", "Anagram with +1 / -1", "First non-repeating letter", "Problem ladder (6 problems)"], obj="Count letters with a 26-cell array and solve anagram, most frequent and first-unique problems.", m=40, pr="Letter report · duplicate · first unique · anagram"),
  dict(k="sbmanip", t="StringBuilder manipulation", sub=["Builder pattern", "Reverse the words", "Run-length compression", "Problem ladder (6 problems)"], obj="Reverse, clean, compress and capitalise text with StringBuilder.", m=40, pr="Palindrome · remove vowels · reverse words · RLE · capitalise"),
  dict(k="window", t="Sliding window (intro)", sub=["Fixed window: sum of k", "Vowels in k letters", "Variable window: no repeats", "Problem ladder (5 problems)"], obj="Slide a window in one pass and explain why it is O(n).", m=40, pr="Max sum of k · window averages · longest no-repeat"),
  dict(k="pick", t="Choosing the technique", sub=["Clue words and the matching tool", "Edge cases", "Mixed practice"], obj="Choose Character methods, a counter array, StringBuilder or a window for a new problem.", m=25, pr="Which tool? · distinct letters · clean text"),
 ])

if __name__ == "__main__":
    if B.WHICH in ("fn", "all"): B.page(FN)
    if B.WHICH in ("an", "all"):
        B.page(AN)
