# KIOT Training Visualizers

Animated, interactive learning pages for the **Knowledge Institute of Technology, Salem**: C & Java training, Batch 2028 (iamneo, Dec 2026).

Each topic follows the same flow: **Concept → Technical → Real-world (ECE/EEE) → Animation → Example → Predict-the-output**.

| Day | Forenoon | Afternoon |
|---|---|---|
| [Day 1](day-01/) | [C Basics](day-01/fn.html) | [Operators](day-01/an.html) |
| [Day 2](day-02/) | [Decision Making](day-02/fn.html) | [Loops &amp; Pattern Logic](day-02/an.html) |
| [Day 3](day-03/) | [Arrays](day-03/fn.html) | [Functions](day-03/an.html) |
| [Day 4](day-04/) | [Strings](day-04/fn.html) | [Pointers](day-04/an.html) |
| [Day 5](day-05/) | [Structures](day-05/fn.html) | [File Handling](day-05/an.html) |
| [Day 6](day-06/) | [Searching & Sorting](day-06/fn.html) | [Revision + Output Prediction](day-06/an.html) |
| [Day 7](day-07/) | [Java Fundamentals, Control Flow & Methods](day-07/fn.html) | C Cumulative Assessment (no page) |
| [Day 8](day-08/) | [Arrays in Java: 1D, Arrays class, 2D & Jagged](day-08/fn.html) | [Two Pointers, Prefix Sum & Frequency](day-08/an.html) |
| [Day 9](day-09/) | [Strings in Java: Immutability, Methods & StringBuilder](day-09/fn.html) | [Strings: Character Methods, Frequency, StringBuilder & Sliding Window](day-09/an.html) |
| [Day 10](day-10/) | [OOPs: Classes & Objects, this, static, Stack & Heap](day-10/fn.html) | [Constructors, this() Chaining, Encapsulation & Validation](day-10/an.html) |
| [Day 12](day-12/) | [Inheritance, super, constructor order](day-12/fn.html) | [Polymorphism, overriding, upcasting, final](day-12/an.html) |
| [Day 13](day-13/) | [Abstraction: abstract classes, constructors, template design](day-13/fn.html) | [Interface: implements, multiple inheritance, default & static, abstract vs interface](day-13/an.html) |

## Java cheat sheet

[Days 7–14, on screen](cheatsheet/) · [A4 PDF](cheatsheet/Java_Cheat_Sheet_Day_7_to_14.pdf). Built by `lb/cheatsheet/build.py`, which runs every snippet on real Java.

## Weekly assessments

| Week | Paper | Page |
|---|---|---|
| Week 1 (C, Days 1–6) | Easy ×2, Medium ×2, Hard ×1 | [Questions & solutions](assessments/week-1.html) |

Each assessment page has the problem, a step-by-step run you can drive with your own input, the full solution, a line-by-line explanation, every test case and the mistake each test catches. Source and verified C solutions are in `src-assess/`.

## Class game

**Java Hero League** is a comic-book projector team quiz on Java OOP, from classes and objects to abstraction and interfaces. It lives in [`game/`](game/). See [how to run it](game/HOW_TO_PLAY.md).

## Practice MCQs

| Quiz | Questions | Topics |
|---|---|---|
| [Java Arcade](practice/java-arcade.html) | 30 | Basics, operators, loops, strings, jagged arrays, two pointers |
| [OOP Arcade](practice/oop-arcade.html) | 20 | Objects, constructors, encapsulation, static |
| [Shonen Arena](practice/shonen-arena.html) | 20 | Inheritance, polymorphism, upcasting, downcasting, dynamic dispatch |

Every question shows the correct answer with an explanation.

Every page ends with a **Logic Building** topic: a six-step method, pattern cards, a step-by-step Pattern Lab and a six-problem ladder. See [LOGIC_BUILDING.md](LOGIC_BUILDING.md).

Open `index.html` in any browser. Each page is a single self-contained HTML file (styles and scripts inlined) with no build step, and it works offline. Use ← / → to step through the animation on screen.

Trainer: Madhesh P
