import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "Today is <b>Strings in Java</b>. Five topics: how a <b>String</b> is stored (immutability and the pool), the <b>common methods</b>, and the mutable alternatives <b>StringBuilder</b> and <b>StringBuffer</b>. Each topic has an animated visualizer, practice problems and a knowledge check. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>How to use each topic</b>Read the idea, run the visualizer step by step (▶ Play, ⏸ Pause, ◀ Previous, Next Step ▶, ⏮ Reset), change the inputs, predict the output, try the practice problems, then take the knowledge check.</div>'
  '<div class="callout ok"><b>Java vs C</b>In C a string is a <code>char</code> array ending with <code>\'\\0\'</code>. In Java <code>String</code> is a <b>class</b>: an object with methods such as <code>length()</code> and <code>substring()</code>. No <code>strlen</code>, no <code>strcpy</code>, no overflow.</div></div>',
]))

# ------------------------------------------------------------------ 1 immutability and pool
S.append(section("immut", 2, "String immutability and the String pool", "A <b>String</b> is an object that holds text. Once it is created its characters <b>can never change</b>: that is called <b>immutability</b>. To save memory, Java keeps one shared copy of every <b>literal</b> in the <b>String pool</b>.", [
  defs([("String", "An object that stores a sequence of characters. <code>String s = \"java\";</code>"),
        ("Immutable", "Cannot be changed after creation. Methods like <code>toUpperCase()</code> return a <b>new</b> String and leave the original alone."),
        ("Literal", "Text written in double quotes in the program: <code>\"java\"</code>."),
        ("String pool", "A special area in the heap where literals are stored once and <b>shared</b>."),
        ("intern()", "Returns the pooled copy of a String (adds it to the pool if it is not there).")]),
  real("printed receipt", "Once a receipt is printed you cannot edit it. To correct something you print a <b>new</b> receipt and throw the old one away. A String works the same way."),
  syntax("String a = \"java\";              // literal  → String pool (shared)\nString b = new String(\"java\");   // new object in the normal heap, always\n\na == b          // same OBJECT?  (compares addresses)\na.equals(b)     // same TEXT?    (compares characters)"),
  table(["", "<code>String a = \"java\";</code>", "<code>new String(\"java\")</code>"], [
    ["Where stored", "String pool", "Normal heap"],
    ["Same text twice", "One shared object", "Two separate objects"],
    ["Memory", "Saves memory", "Wastes memory"],
    ["Use it", "<b>Almost always</b>", "Rarely (only to force a new object)"],
  ]),
  demo("pool", "String pool: literals are shared, new String is not (change the word)"),
  jprog("== versus equals", '''
String a = "java";
String b = "java";
String c = new String("java");
System.out.println(a == b);
System.out.println(a == c);
System.out.println(a.equals(c));
System.out.println(a.equals("JAVA"));
System.out.println(a.equalsIgnoreCase("JAVA"));''', [("4", "Same pooled object → <code>true</code>."), ("5", "Different objects → <code>false</code>, although the text is equal."), ("6", "Same characters → <code>true</code>."), ("7–8", "<code>equals</code> is case sensitive; <code>equalsIgnoreCase</code> is not.")]),
  demo("immut", "Immutability: a String method never changes the original"),
  '<div class="grid2 rv"><div class="callout"><b>Why are Strings immutable?</b><br>• <b>Sharing is safe</b>: many variables can point to one pooled object, and nobody can change it behind your back.<br>• <b>Security</b>: file names, passwords and URLs cannot be altered after they are checked.<br>• <b>Speed</b>: the hash code can be saved, so Strings are fast keys in collections.</div>'
  '<div class="callout warn"><b>The price</b><br>Every "change" creates a new object. Building a long text with <code>+</code> in a loop creates many objects. That is why <b>StringBuilder</b> exists (topic 4).</div></div>',
  table(["Operator / method", "Compares", "Use for Strings?"], [
    ["<code>==</code>", "References (addresses)", "<b>No</b> (only to check the same object or <code>null</code>)"],
    ["<code>equals()</code>", "Characters, case sensitive", "<b>Yes</b>: the normal way"],
    ["<code>equalsIgnoreCase()</code>", "Characters, ignoring case", "Yes: for user input such as \"Yes\" / \"YES\""],
    ["<code>compareTo()</code>", "Dictionary order (number result)", "Yes: for sorting"],
  ]),
  mistakes([
    ["<code>if (name == \"admin\")</code> with input from the keyboard", "<code>false</code>: text read by Scanner is a new object, not the pooled literal", "<code>name.equals(\"admin\")</code>"],
    ["<code>s.toUpperCase();</code> and then using <code>s</code>", "<code>s</code> is unchanged: the new String was thrown away", "<code>s = s.toUpperCase();</code>"],
    ["<code>name.equals(\"admin\")</code> when <code>name</code> is <code>null</code>", "<code>NullPointerException</code>", "<code>\"admin\".equals(name)</code> never crashes"],
    ["Thinking <code>s.concat(\"x\")</code> changes <code>s</code>", "It returns a new String", "<code>s = s.concat(\"x\");</code>"],
  ]),
  jpredict("What is the output?", 'String s = "hello";\ns.toUpperCase();\ns.concat(" world");\nSystem.out.println(s);', ["HELLO", "hello", "hello world", "HELLO WORLD"], 1, "Both calls return new Strings that are not stored. <code>s</code> is still <b>hello</b>."),
  jpredict("What is the output?", 'String a = "kiot";\nString b = "ki" + "ot";\nString c = new String("kiot");\nSystem.out.println((a == b) + " " + (a == c) + " " + a.equals(c));', ["true false true", "true true true", "false false true", "false true false"], 0, "The compiler joins <code>\"ki\" + \"ot\"</code> into the literal <code>\"kiot\"</code>, so <code>a == b</code>. <code>new String</code> is a different object, but its text is equal."),
  '<h3><span class="lbl ex">Practice</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read two words. Print `Same` if they are equal, otherwise `Different` (case sensitive).", "equals", ["Read each word with `sc.next()`.", "Never use `==` for the comparison."], "Scanner sc = new Scanner(System.in);\nString a = sc.next();\nString b = sc.next();\nSystem.out.println(a.equals(b) ? \"Same\" : \"Different\");", "Java java"),
    ("Same as before, but ignore upper and lower case.", "equalsIgnoreCase", ["There is a ready-made method for it."], "Scanner sc = new Scanner(System.in);\nString a = sc.next();\nString b = sc.next();\nSystem.out.println(a.equalsIgnoreCase(b) ? \"Same\" : \"Different\");", "Java JAVA"),
    ("Read a word. Call `toUpperCase()` on it **without storing**, print the word, then store the result and print again.", "Immutability", ["First print shows the original.", "Second print shows the upper-case word."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\ns.toUpperCase();\nSystem.out.println(s);\ns = s.toUpperCase();\nSystem.out.println(s);", "kiot"),
    ("Read `n` words. Print how many of them equal `yes`, ignoring case.", "equalsIgnoreCase in a loop", ["Keep a counter.", "Compare each word inside the loop."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint count = 0;\nfor (int i = 0; i < n; i++) {\n    String w = sc.next();\n    if (w.equalsIgnoreCase(\"yes\"))\n        count++;\n}\nSystem.out.println(count);", "5\nYes no YES yes Maybe"),
    ("Read a password. Print `Access granted` if it equals `Admin@123`, else `Denied`. Write the comparison so that it never crashes, even for `null`.", "Literal first", ["Put the literal on the left: `\"Admin@123\".equals(p)`."], "Scanner sc = new Scanner(System.in);\nString p = sc.next();\nSystem.out.println(\"Admin@123\".equals(p) ? \"Access granted\" : \"Denied\");", "Admin@123"),
  ]),
  kc("immut"),
]))

# ------------------------------------------------------------------ 2 access methods
S.append(section("access", 3, "Common String methods: length, charAt, substring, indexOf", "The first group of methods <b>look inside</b> a String. All of them use the same <b>index</b> idea as arrays: the first character is at index <b>0</b>.", [
  defs([("length()", "The number of characters. A <b>method</b>, so it needs brackets: <code>s.length()</code>."),
        ("charAt(i)", "The character at index <code>i</code> (type <code>char</code>)."),
        ("substring(b, e)", "The part from index <code>b</code> up to <b>e - 1</b>. <code>substring(b)</code> goes to the end."),
        ("indexOf(x)", "Index of the <b>first</b> occurrence of a char or text, or <b>-1</b> if absent. <code>lastIndexOf</code> searches from the right."),
        ("contains(x)", "<code>true</code> if the text occurs inside.")]),
  real("train coaches", "A train with numbered coaches starting from 0: <code>charAt</code> goes to one coach, <code>substring</code> takes a group of coaches, <code>indexOf</code> asks which coach holds a person."),
  table(["Method", "Returns", "Example on <code>\"programming\"</code>"], [
    ["<code>length()</code>", "int", "11"],
    ["<code>charAt(3)</code>", "char", "'g'"],
    ["<code>substring(3, 7)</code>", "String", "\"gram\""],
    ["<code>substring(7)</code>", "String", "\"ming\""],
    ["<code>indexOf('g')</code>", "int", "3"],
    ["<code>lastIndexOf('g')</code>", "int", "10"],
    ["<code>indexOf(\"xyz\")</code>", "int", "-1"],
    ["<code>contains(\"gram\")</code>", "boolean", "true"],
    ["<code>startsWith(\"pro\")</code> / <code>endsWith(\"ing\")</code>", "boolean", "true / true"],
    ["<code>isEmpty()</code>", "boolean", "false (true only for <code>\"\"</code>)"],
  ]),
  jprog("The methods in action", '''
String s = "programming";
System.out.println(s.length());
System.out.println(s.charAt(3));
System.out.println(s.substring(3, 7));
System.out.println(s.substring(7));
System.out.println(s.indexOf('g'));
System.out.println(s.lastIndexOf('g'));
System.out.println(s.indexOf("xyz"));
System.out.println(s.contains("gram"));
System.out.println(s.startsWith("pro") + " " + s.endsWith("ing"));''', [("2", "11 characters, indexes 0 to 10."), ("4", "Indexes 3, 4, 5, 6. The end index 7 is excluded."), ("6–7", "First and last 'g'."), ("8", "-1 means not found.")]),
  demo("access", "Step through length, charAt, substring, indexOf and contains (change the word and the numbers)", "Explore"),
  '<h3><span class="lbl ex">Pattern</span> Visiting every character</h3>',
  jprog("Loop over a String", '''
String s = "banana";
int count = 0;
for (int i = 0; i < s.length(); i++) {
    char ch = s.charAt(i);
    if (ch == 'a')
        count++;
}
System.out.println(count);
for (char ch : s.toCharArray())
    System.out.print(ch + "-");''', [("3", "Same shape as an array loop, but with <code>length()</code>."), ("4", "<code>charAt(i)</code> replaces <code>a[i]</code>."), ("5", "Characters are compared with <code>==</code> (they are numbers)."), ("10–11", "<code>toCharArray()</code> gives a <code>char[]</code> that you can loop with for-each.")]),
  table(["Task", "Array", "String"], [
    ["Number of elements", "<code>a.length</code>", "<code>s.length()</code>"],
    ["Element at i", "<code>a[i]</code>", "<code>s.charAt(i)</code>"],
    ["Change element i", "<code>a[i] = x;</code>", "Not possible (immutable): use a <code>char[]</code> or StringBuilder"],
    ["Print everything", "<code>Arrays.toString(a)</code>", "<code>System.out.println(s)</code>"],
  ]),
  mistakes([
    ["<code>s.length</code> without brackets", "Compile error: for Strings <code>length</code> is a method", "<code>s.length()</code>"],
    ["<code>s[0]</code>", "Compile error: a String is not an array", "<code>s.charAt(0)</code>"],
    ["<code>s.charAt(s.length())</code>", "<code>StringIndexOutOfBoundsException</code>", "Last index is <code>length() - 1</code>"],
    ["<code>s.substring(2, 5)</code> expecting 4 characters", "Gives 3 characters: the end index is excluded", "Length = end − begin"],
    ["Comparing <code>s.charAt(i) == \"a\"</code>", "Compile error: char versus String", "Use single quotes: <code>== 'a'</code>"],
  ]),
  jpredict("What is the output?", 'String s = "kiot";\nSystem.out.println(s.charAt(1) + s.length());', ["i4", "109", "k4", "ki4"], 1, "<code>charAt(1)</code> is the char <b>'i'</b> (number 105). A char plus an int is <b>addition</b>: 105 + 4 = <b>109</b>, not text."),
  jpredict("What is the output?", 'String s = "welcome";\nSystem.out.println(s.substring(2, 5) + s.indexOf(\'o\'));', ["lco4", "elc4", "lco3", "elco4"], 0, "<code>substring(2, 5)</code> is indexes 2, 3, 4 = <b>lco</b>. The first 'o' is at index 4."),
  '<h3><span class="lbl ex">Practice</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read a word. Print its first and last character.", "charAt", ["First is index 0.", "Last is `length() - 1`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nSystem.out.println(s.charAt(0));\nSystem.out.println(s.charAt(s.length() - 1));", "kiot"),
    ("Read a word. Print each character on its own line.", "Loop with charAt", ["Loop `i` from 0 to `length() - 1`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nfor (int i = 0; i < s.length(); i++)\n    System.out.println(s.charAt(i));", "java"),
    ("Read a word. Count its vowels (`a e i o u`, lower case).", "Count with if", ["Test each character against the five vowels.", "A helper string works too: `\"aeiou\".indexOf(ch) >= 0`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint count = 0;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (\"aeiou\".indexOf(ch) >= 0)\n        count++;\n}\nSystem.out.println(count);", "education"),
    ("Read a word. Print it **reversed** using a loop and `charAt` (no StringBuilder).", "Loop backwards", ["Start `i` at `length() - 1` and go down to 0.", "Use `print`, not `println`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nfor (int i = s.length() - 1; i >= 0; i--)\n    System.out.print(s.charAt(i));", "kiot"),
    ("Read an email. Print the name before `@` and the domain after it, on two lines.", "indexOf + substring", ["`int at = e.indexOf('@');`", "Name is `substring(0, at)`; domain is `substring(at + 1)`."], "Scanner sc = new Scanner(System.in);\nString e = sc.next();\nint at = e.indexOf('@');\nSystem.out.println(e.substring(0, at));\nSystem.out.println(e.substring(at + 1));", "student@kiot.ac.in"),
    ("Read a word. Print `Palindrome` if it reads the same backwards, else `Not palindrome`. Use two indexes.", "Two ends", ["`i = 0`, `j = length() - 1`.", "Stop at the first mismatch."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint i = 0, j = s.length() - 1;\nboolean pal = true;\nwhile (i < j) {\n    if (s.charAt(i) != s.charAt(j)) {\n        pal = false;\n        break;\n    }\n    i++;\n    j--;\n}\nSystem.out.println(pal ? \"Palindrome\" : \"Not palindrome\");", "madam"),
  ]),
  kc("access"),
]))

# ------------------------------------------------------------------ 3 more methods
S.append(section("more", 4, "Common String methods: compare, convert, clean and split", "The second group of methods <b>compares</b> Strings, <b>changes case</b>, <b>cleans</b> spaces, <b>replaces</b> text and <b>splits</b> a sentence into words. Remember: every one of them returns a <b>new</b> value.", [
  table(["Method", "What it does", "Returns"], [
    ["<code>equals(x)</code> / <code>equalsIgnoreCase(x)</code>", "Same text?", "boolean"],
    ["<code>compareTo(x)</code>", "Dictionary order: negative, 0 or positive", "int"],
    ["<code>toUpperCase()</code> / <code>toLowerCase()</code>", "Change the case of every letter", "String"],
    ["<code>trim()</code>", "Remove spaces at the start and end", "String"],
    ["<code>replace(old, new)</code>", "Replace every occurrence", "String"],
    ["<code>split(\" \")</code>", "Cut at the separator into pieces", "String[]"],
    ["<code>String.join(sep, arr)</code>", "Glue the pieces together", "String"],
    ["<code>toCharArray()</code>", "Copy the characters into a <code>char[]</code>", "char[]"],
    ["<code>String.valueOf(x)</code>", "Turn a number or char into a String", "String"],
    ["<code>Integer.parseInt(s)</code>", "Turn digits in a String into an int", "int"],
    ["<code>isEmpty()</code> / <code>isBlank()</code>", "Length 0? / only spaces?", "boolean"],
    ["<code>repeat(n)</code>", "The text <code>n</code> times", "String"],
  ]),
  '<h3><span class="lbl ex">Part A</span> Comparing</h3>',
  '<p><code>compareTo</code> finds the <b>first position where the characters differ</b> and returns <code>first − second</code> (their numbers, from the ASCII table). If one text is the start of the other, the answer is the <b>difference in length</b>. A negative result means "comes <b>before</b>"; 0 means equal; positive means "comes <b>after</b>".</p>',
  demo("cmp", "equals, equalsIgnoreCase and compareTo (try Apple / apple, cat / car, hi / high)", "Explore"),
  table(["Compare", "Result", "Meaning"], [
    ["<code>\"apple\".compareTo(\"banana\")</code>", "-1", "'a' − 'b' = −1: apple comes first"],
    ["<code>\"Apple\".compareTo(\"apple\")</code>", "-32", "capital letters come <b>before</b> small letters in ASCII"],
    ["<code>\"hi\".compareTo(\"high\")</code>", "-2", "same start, length 2 − 4"],
    ["<code>\"java\".compareTo(\"java\")</code>", "0", "equal"],
  ]),
  '<h3><span class="lbl ex">Part B</span> Case, trim, replace, split, join</h3>',
  demo("transform", "A cleaning pipeline: trim → upper case → replace → split → join", "Explore"),
  jprog("More methods", '''
String s = "Hello World";
System.out.println(s.toLowerCase());
System.out.println(s.replace("l", "L"));
System.out.println("  hi  ".trim().length());
System.out.println("ha".repeat(3));
System.out.println("".isEmpty() + " " + "   ".isBlank());
int n = Integer.parseInt("42") + 1;
System.out.println(n);
String t = String.valueOf(7) + 8;
System.out.println(t);
char[] c = "dcba".toCharArray();
Arrays.sort(c);
System.out.println(new String(c));''', [("3", "Every <code>l</code> becomes <code>L</code>."), ("4", "Trim first, then <code>length()</code>."), ("7–8", "<code>parseInt</code> converts text to a number: 42 + 1 = 43."), ("9–10", "<code>valueOf</code> makes text, so <code>+ 8</code> joins: \"78\"."), ("11–13", "A common trick: sort the characters of a word.")]),
  '<h3><span class="lbl ex">Reading Strings with Scanner</span></h3>',
  table(["Method", "Reads", "Stops at"], [
    ["<code>sc.next()</code>", "One <b>word</b>", "The next space or newline"],
    ["<code>sc.nextLine()</code>", "A whole <b>line</b> (with spaces)", "The end of the line"],
    ["<code>sc.nextInt()</code>", "One number", "The next space or newline (the newline is left behind!)"],
  ]),
  jprog("The nextInt + nextLine trap", '''
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
String a = sc.nextLine();
String b = sc.nextLine();
System.out.println("[" + a + "]");
System.out.println("[" + b + "]");''', [("2", "Reads <code>3</code> and leaves the Enter key (newline) in the input."), ("3", "<code>nextLine()</code> reads the rest of the <b>first</b> line, which is empty."), ("4", "Only now do we get the real text.")], stdin="3\nhello world"),
  '<div class="callout warn rv"><b>Fix</b>After <code>nextInt()</code>, call <code>sc.nextLine();</code> once to throw away the leftover newline, or read the words with <code>next()</code>.</div>',
  mistakes([
    ["<code>String[] w = s.split(\"\");</code> to get words", "Splits into single characters", "<code>s.split(\" \")</code>"],
    ["<code>s.trim()</code> to remove spaces in the middle", "Only the ends are trimmed", "<code>s.replace(\" \", \"\")</code>"],
    ["<code>s.replace(\"a\", \"b\");</code> not stored", "The original is unchanged", "<code>s = s.replace(\"a\", \"b\");</code>"],
    ["<code>\"a\" &lt; \"b\"</code>", "Compile error: no <code>&lt;</code> for objects", "<code>\"a\".compareTo(\"b\") &lt; 0</code>"],
    ["<code>Integer.parseInt(\"12a\")</code>", "<code>NumberFormatException</code>", "Check the input first"],
  ]),
  jpredict("What is the output?", 'String s = "a-b-c";\nString[] p = s.split("-");\nSystem.out.println(p.length + p[1]);', ["3b", "2b", "3-", "b3"], 0, "Three pieces: a, b, c. <code>p.length</code> is 3, <code>p[1]</code> is \"b\". int + String gives the text <b>3b</b>."),
  jpredict("What is the output?", 'String x = "Java";\nString y = x.toUpperCase().toLowerCase();\nSystem.out.println(x.equals(y) + " " + x.equalsIgnoreCase(y));', ["true true", "false true", "true false", "false false"], 1, "<code>y</code> is \"java\". Case sensitive <code>equals</code> with \"Java\" is false; ignoring case it is true. Methods can be <b>chained</b>."),
  '<h3><span class="lbl ex">Practice</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read a word. Print it in upper case and then in lower case.", "toUpperCase / toLowerCase", ["Two prints, two methods."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nSystem.out.println(s.toUpperCase());\nSystem.out.println(s.toLowerCase());", "KiOt"),
    ("Read a sentence (one line). Print the number of words.", "nextLine + split", ["Use `nextLine()` to read spaces.", "`split(\" \").length`."], "Scanner sc = new Scanner(System.in);\nString line = sc.nextLine();\nString[] w = line.split(\" \");\nSystem.out.println(w.length);", "Java is a fun language"),
    ("Read a sentence. Print its words in **reverse order**, separated by spaces.", "split + loop backwards", ["Split into an array first.", "Loop from the last word to the first."], "Scanner sc = new Scanner(System.in);\nString line = sc.nextLine();\nString[] w = line.split(\" \");\nfor (int i = w.length - 1; i >= 0; i--)\n    System.out.print(w[i] + (i > 0 ? \" \" : \"\"));", "I love Java"),
    ("Read a word. Print `Yes` if it starts with `ja` and ends with `va`, ignoring case, otherwise `No`.", "toLowerCase + startsWith", ["Lower-case first, then test both ends."], "Scanner sc = new Scanner(System.in);\nString s = sc.next().toLowerCase();\nSystem.out.println(s.startsWith(\"ja\") && s.endsWith(\"va\") ? \"Yes\" : \"No\");", "JavaScript"),
    ("Read two words. Print the one that comes first in dictionary order.", "compareTo", ["`a.compareTo(b) < 0` means a comes first."], "Scanner sc = new Scanner(System.in);\nString a = sc.next(), b = sc.next();\nSystem.out.println(a.compareTo(b) < 0 ? a : b);", "mango apple"),
    ("Read a sentence. Capitalise the first letter of every word (`i love java` → `I Love Java`).", "split + substring + toUpperCase", ["For each word: first letter upper case + the rest.", "`w.substring(0, 1).toUpperCase() + w.substring(1)`."], "Scanner sc = new Scanner(System.in);\nString line = sc.nextLine();\nString[] w = line.split(\" \");\nfor (int i = 0; i < w.length; i++) {\n    System.out.print(w[i].substring(0, 1).toUpperCase() + w[i].substring(1));\n    if (i < w.length - 1)\n        System.out.print(\" \");\n}", "i love java"),
  ]),
  kc("more"),
]))

# ------------------------------------------------------------------ 4 StringBuilder
S.append(section("sb", 5, "StringBuilder: a String you can change", "<b>StringBuilder</b> holds text in a <b>mutable</b> object. You can add, insert, delete and reverse the characters <b>in place</b>, without creating a new object each time.", [
  defs([("Mutable", "Can be changed after creation."),
        ("StringBuilder", "A class for building and editing text. Not thread-safe, so it is <b>fast</b>."),
        ("append(x)", "Adds <code>x</code> at the end. It returns the same object, so calls can be <b>chained</b>: <code>sb.append(1).append(\"a\")</code>."),
        ("toString()", "Converts the StringBuilder back to a normal String.")]),
  real("whiteboard", "A String is a printed page: no changes allowed. A StringBuilder is a whiteboard: write at the end, insert a word in the middle, rub out a letter, and it is still the same board."),
  table(["Method", "What it does", "Example (<code>sb</code> holds <code>\"Java\"</code>)"], [
    ["<code>append(x)</code>", "Add at the end", "<code>append(\"!\")</code> → Java!"],
    ["<code>insert(i, x)</code>", "Insert at index i", "<code>insert(0, \"Hi \")</code> → Hi Java"],
    ["<code>setCharAt(i, c)</code>", "Change one character", "<code>setCharAt(0, 'L')</code> → Lava"],
    ["<code>deleteCharAt(i)</code>", "Remove one character", "<code>deleteCharAt(1)</code> → Jva"],
    ["<code>delete(b, e)</code>", "Remove b up to e − 1", "<code>delete(1, 3)</code> → Ja"],
    ["<code>replace(b, e, s)</code>", "Replace a part with text", "<code>replace(0, 2, \"ZZ\")</code> → ZZva"],
    ["<code>reverse()</code>", "Reverse in place", "avaJ"],
    ["<code>charAt(i)</code>, <code>length()</code>, <code>indexOf(x)</code>", "Same as String", ""],
    ["<code>toString()</code>", "Get a String", ""],
  ]),
  demo("sbuild", "StringBuilder step by step: append, insert, setCharAt, deleteCharAt, reverse", "Explore"),
  jprog("Methods on one object", '''
StringBuilder sb = new StringBuilder("Java");
sb.append("!");
sb.insert(0, "Hi ");
sb.setCharAt(3, 'L');
sb.deleteCharAt(sb.length() - 1);
System.out.println(sb);
sb.reverse();
System.out.println(sb);
String s = sb.toString();
System.out.println(s.length());
StringBuilder t = new StringBuilder();
t.append(1).append("+").append(2).append('=').append(1 + 2);
System.out.println(t);''', [("1", "Start with \"Java\"."), ("2–3", "\"Hi Java!\"."), ("4", "Index 3 is 'J' → 'L': \"Hi Lava!\"."), ("5", "Remove the last '!'."), ("8–9", "<code>toString()</code> gives an ordinary String."), ("11–12", "Chaining: each <code>append</code> returns the same builder.")]),
  jprog("Reverse and compare", '''
String s = "madam";
String r = new StringBuilder(s).reverse().toString();
System.out.println(r);
System.out.println(s.equals(r) ? "Palindrome" : "Not palindrome");
StringBuilder a = new StringBuilder("x");
StringBuilder b = new StringBuilder("x");
System.out.println(a.equals(b));
System.out.println(a.toString().equals(b.toString()));''', [("2", "Wrap the String, reverse, convert back: a one-line reverse."), ("7", "<code>equals</code> on StringBuilder compares <b>addresses</b>, not text."), ("8", "Convert to String first, then <code>equals</code>.")]),
  mistakes([
    ["<code>String s = sb;</code>", "Compile error: a StringBuilder is not a String", "<code>String s = sb.toString();</code>"],
    ["<code>sb1.equals(sb2)</code>", "<code>false</code> even for the same text", "<code>sb1.toString().equals(sb2.toString())</code>"],
    ["<code>sb.reverse();</code> expecting a String back", "It changes <code>sb</code> and returns the builder", "<code>String r = sb.reverse().toString();</code>"],
    ["<code>sb.deleteCharAt(sb.length());</code>", "<code>StringIndexOutOfBoundsException</code>", "Last index is <code>length() - 1</code>"],
    ["Adding a trailing separator: <code>\"1,2,3,\"</code>", "Extra comma at the end", "Add the separator <b>before</b> each item except the first, or call <code>setLength(sb.length() - 1)</code>"],
  ]),
  jpredict("What is the output?", 'StringBuilder sb = new StringBuilder("abc");\nsb.append("de").insert(1, "X");\nSystem.out.println(sb);', ["aXbcde", "Xabcde", "abXcde", "abcdeX"], 0, "After append: abcde. <code>insert(1, \"X\")</code> puts X at index 1: <b>aXbcde</b>."),
  jpredict("What is the output?", 'StringBuilder sb = new StringBuilder("hello");\nsb.reverse();\nsb.setCharAt(0, \'O\');\nSystem.out.println(sb + " " + sb.length());', ["Olleh 5", "olleh 5", "Oello 5", "hello 5"], 0, "Reverse gives <b>olleh</b>; changing index 0 gives <b>Olleh</b>. The length is 5."),
  '<h3><span class="lbl ex">Practice</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read a word. Print it reversed using StringBuilder.", "reverse()", ["`new StringBuilder(s).reverse()`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nSystem.out.println(new StringBuilder(s).reverse());", "kiot"),
    ("Read a word. Print `Palindrome` or `Not palindrome` using StringBuilder.", "reverse + equals", ["Reverse, convert with `toString()`, compare with `equals`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nString r = new StringBuilder(s).reverse().toString();\nSystem.out.println(s.equals(r) ? \"Palindrome\" : \"Not palindrome\");", "level"),
    ("Read a word. Print it with a `-` between the characters (`abc` → `a-b-c`).", "append in a loop", ["Add the `-` before every character except the first."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    if (i > 0)\n        sb.append('-');\n    sb.append(s.charAt(i));\n}\nSystem.out.println(sb);", "abcd"),
    ("Read `n`. Print `1,2,3,...,n` with no comma at the end.", "append numbers", ["Use the same separator trick."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 1; i <= n; i++) {\n    if (i > 1)\n        sb.append(',');\n    sb.append(i);\n}\nSystem.out.println(sb);", "6"),
    ("Read a word. Remove all the vowels and print the rest.", "Build a new result", ["Append a character only when it is **not** a vowel."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nStringBuilder sb = new StringBuilder();\nfor (char ch : s.toCharArray())\n    if (\"aeiou\".indexOf(ch) < 0)\n        sb.append(ch);\nSystem.out.println(sb);", "education"),
    ("Read a word of at least 3 letters. Print it without its first and last character.", "deleteCharAt", ["Delete the last one first, then index 0."], "Scanner sc = new Scanner(System.in);\nStringBuilder sb = new StringBuilder(sc.next());\nsb.deleteCharAt(sb.length() - 1);\nsb.deleteCharAt(0);\nSystem.out.println(sb);", "program"),
  ]),
  kc("sb"),
]))

# ------------------------------------------------------------------ 5 String vs StringBuilder vs StringBuffer
S.append(section("compare", 6, "String vs StringBuilder vs StringBuffer", "Three classes hold text. Choosing the right one is a classic interview question and a real performance decision.", [
  table(["", "String", "StringBuilder", "StringBuffer"], [
    ["Mutable?", "<b>No</b> (immutable)", "<b>Yes</b>", "<b>Yes</b>"],
    ["Thread-safe?", "Yes (nobody can change it)", "<b>No</b>", "<b>Yes</b> (methods are <code>synchronized</code>)"],
    ["Speed for many changes", "Slow: a new object every time", "<b>Fastest</b>", "Slower than StringBuilder (lock overhead)"],
    ["Stored", "String pool or heap", "Heap", "Heap"],
    ["Since", "Java 1.0", "Java 5", "Java 1.0"],
    ["<code>equals()</code>", "Compares text", "Compares <b>addresses</b>", "Compares <b>addresses</b>"],
    ["Use it for", "Fixed text, keys, constants", "<b>Building text in one thread</b> (most programs)", "Text shared by several threads"],
  ]),
  demo("concatcost", "Building \"1234…\": how many objects does each approach create?", "Explore"),
  '<div class="grid2 rv"><div class="callout ok"><b>Rule of thumb</b><br>1. Text that does not change → <code>String</code>.<br>2. Building or editing text, especially in a <b>loop</b> → <code>StringBuilder</code>.<br>3. One text object shared by <b>several threads</b> → <code>StringBuffer</code>.</div>'
  '<div class="callout"><b>Same methods</b>StringBuilder and StringBuffer have the <b>same</b> methods (<code>append</code>, <code>insert</code>, <code>reverse</code>, …). The only difference is the safety lock, so changing between them means changing just the class name.</div></div>',
  jprog("Same code, two classes", '''
StringBuilder a = new StringBuilder("ab");
StringBuffer b = new StringBuffer("ab");
a.append("cd").reverse();
b.append("cd").reverse();
System.out.println(a);
System.out.println(b);
System.out.println(a.toString().equals(b.toString()));''', [("3–4", "Identical calls."), ("7", "Same result: they differ in safety, not in behaviour.")]),
  jprog("A few + are fine, a loop is not", '''
String name = "Asha";
int marks = 90;
String msg = "Student " + name + " scored " + marks;
System.out.println(msg);
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 5; i++)
    sb.append("*");
System.out.println(sb);''', [("3", "A fixed number of <code>+</code> in one statement is fine: the compiler handles it efficiently."), ("5–7", "A loop that grows a text should use a StringBuilder.")]),
  '<div class="callout warn rv"><b>Interview answer in one line</b>String is immutable; StringBuilder is mutable and fast but not thread-safe; StringBuffer is mutable and thread-safe because its methods are synchronized, which makes it slower.</div>',
  mistakes([
    ["Using <code>String +=</code> inside a big loop", "Thousands of objects and a lot of copying", "<code>StringBuilder</code>"],
    ["Choosing StringBuffer \"to be safe\" in a single-thread program", "Pays for locks that nobody needs", "<code>StringBuilder</code>"],
    ["Comparing two builders with <code>equals</code>", "Compares addresses", "Convert with <code>toString()</code> first"],
    ["Passing a StringBuilder where a String is required", "Compile error", "<code>sb.toString()</code>"],
  ]),
  jpredict("What is the output?", 'StringBuilder sb1 = new StringBuilder("hi");\nStringBuilder sb2 = sb1;\nsb2.append("!");\nSystem.out.println(sb1);', ["hi", "hi!", "hi!!", "Compile error"], 1, "<code>sb2 = sb1</code> copies the <b>reference</b>, not the object. Both names point to the <b>same</b> builder, so the change is seen through <code>sb1</code>."),
  jpredict("What is the output?", 'String s1 = "hi";\nString s2 = s1;\ns2 = s2 + "!";\nSystem.out.println(s1 + " " + s2);', ["hi! hi!", "hi hi!", "hi hi", "hi! hi"], 1, "Strings are immutable. <code>s2 + \"!\"</code> creates a <b>new</b> String and <code>s2</code> points to it; <code>s1</code> is untouched."),
  '<h3><span class="lbl ex">Practice</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read `n`. Print a row of `n` stars built with a StringBuilder.", "append in a loop", ["Loop `n` times appending `*`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < n; i++)\n    sb.append('*');\nSystem.out.println(sb);", "5"),
    ("Read `n`. Print a right-angled star triangle of `n` rows. Build each row with a StringBuilder.", "Nested building", ["Row `i` has `i` stars.", "Print the builder, then start a new one (or `setLength(0)`)."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 1; i <= n; i++) {\n    sb.append('*');\n    System.out.println(sb);\n}", "4"),
    ("Read `n` words. Join them with `-` using a StringBuilder (no `-` at the end).", "Join", ["Separator before every word except the first."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < n; i++) {\n    if (i > 0)\n        sb.append('-');\n    sb.append(sc.next());\n}\nSystem.out.println(sb);", "3\nred green blue"),
    ("Do the same as the previous problem with a **StringBuffer**. Change only the class name. Is the output the same?", "Same API", ["Replace `StringBuilder` by `StringBuffer` in two places."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuffer sb = new StringBuffer();\nfor (int i = 0; i < n; i++) {\n    if (i > 0)\n        sb.append('-');\n    sb.append(sc.next());\n}\nSystem.out.println(sb);", "3\nred green blue"),
    ("Read two words. Build `word1` + `word2` reversed as one result: print the reverse of the joined text.", "append + reverse", ["`new StringBuilder(a).append(b).reverse()`."], "Scanner sc = new Scanner(System.in);\nString a = sc.next(), b = sc.next();\nSystem.out.println(new StringBuilder(a).append(b).reverse());", "ki ot"),
  ]),
  kc("compare"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 09 · Forenoon · 9:00 AM – 12:15 PM · Java Strings</div>
  <h1>Strings in Java — <span class="g">Immutability, Methods &amp; StringBuilder</span></h1>
  <p>How a <b>String</b> lives in memory: <b>immutability</b> and the <b>String pool</b>. Then the <b>common methods</b> to inspect, compare, clean and split text, and the mutable classes <b>StringBuilder</b> and <b>StringBuffer</b>. Every topic has a step-by-step visualizer, practice problems and a knowledge check.</p>
  <div class="chips"><span class="chip">immutability</span><span class="chip">String pool</span><span class="chip">== vs equals</span><span class="chip">length · charAt · substring</span><span class="chip">indexOf · contains</span><span class="chip">compareTo</span><span class="chip">trim · replace · split · join</span><span class="chip">StringBuilder</span><span class="chip">StringBuffer</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("immut", "Immutability & String pool"), ("access", "length · charAt · substring"), ("more", "Compare · convert · split"), ("sb", "StringBuilder"), ("compare", "String vs Builder vs Buffer")]
