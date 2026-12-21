AN = dict(dir="day-10", file="an.html", content="content10_an", quiz="quiz10_an", ls="kiot-j10an-done", session="1:15–4:30",
 title="Day 10 · AN — Constructors &amp; Encapsulation | KIOT Training",
 lesson="Day 10 · Afternoon · Constructors & Encapsulation", next="../index.html", next_title="All days",
 crumb="Day 10 · Afternoon · Constructors & Encapsulation", toc_title="Day 10 · Afternoon · Constructors & Encapsulation",
 jumps=[("fn.html", "← Day 10 · FN — Classes & Objects"), ("../index.html", "All days")],
 demos=["../java10/jv10_an_demos.js"],
 plan=[
  dict(k="ctor", t="Constructors: default, parameterised, overloaded", sub=["Same name as the class, no return type", "Default constructor and when it disappears", "Overloading", "Problem ladder (5 problems)"], obj="Write constructors and predict which one new will run.", m=40, pr="Book · Student · Rectangle · validation in constructor · array from constructor"),
  dict(k="chain", t="this() chaining and the copy constructor", sub=["this(...) must be first", "Order of execution", "Copy constructor vs alias", "Problem ladder (4 problems)"], obj="Chain constructors and explain the difference between a copy and an alias.", m=40, pr="Account · three-level chain · copy Student · alias vs copy"),
  dict(k="encap", t="Access modifiers, getters and setters", sub=["private, default, protected, public", "Getters and setters", "Read-only classes", "Problem ladder (4 problems)"], obj="Hide the fields of a class and expose them through getters and setters.", m=40, pr="Employee · read-only Circle · BankAccount · constructor + getters"),
  dict(k="valid", t="Data validation in setters", sub=["Range, positive, not-empty checks", "Reject or clamp", "Validate in the constructor too", "Problem ladder (5 problems)"], obj="Protect an object so it can never hold an invalid value.", m=35, pr="Marks 0–100 · price · age clamp · name · BankAccount"),
  dict(k="build", t="Putting it together", sub=["Class design checklist", "Complete Student example", "Static id generator"], obj="Design a complete class using every idea of the day.", m=25, pr="Book with discount · Ticket ids"),
 ])
