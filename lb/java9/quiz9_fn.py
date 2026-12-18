# Knowledge-check banks for Day 9 FN. Predictions and solutions are RUN as real Java at build time.
Q = {}
Q["immut"] = dict(
 mcq=[
  dict(q="What does it mean that a `String` is **immutable**?", o=["It cannot be declared `final`", "Its characters cannot be changed after it is created", "It can only hold letters", "It cannot be compared"], a=1, e="Immutable means unchangeable. Methods such as `toUpperCase()` return a **new** String and leave the original as it was."),
  dict(q="Where are String **literals** such as `\"java\"` stored?", o=["On the stack", "In the String pool inside the heap", "In a file", "In the CPU cache"], a=1, e="Literals go to the String pool, where identical text is stored once and shared."),
  dict(q="Which statement **always** creates a new object, even if the same text is already in the pool?", o=["`String s = \"hi\";`", "`String s = new String(\"hi\");`", "`String s = s2;`", "`String s = \"h\" + \"i\";`"], a=1, e="`new` always builds a fresh object in the normal heap. The others reuse the pooled literal or an existing reference."),
  dict(q="What does `==` compare when used on two Strings?", o=["The characters", "The lengths", "The references (addresses)", "The hash codes"], a=2, e="`==` asks \"are these the very same object?\". To compare the text use `equals`."),
  dict(q="Which is the safest way to test a String read from the keyboard against `\"admin\"`?", o=["`name == \"admin\"`", "`\"admin\".equals(name)`", "`name = \"admin\"`", "`name.compareTo(\"admin\")`"], a=1, e="`equals` compares text. Putting the literal first also avoids a `NullPointerException` when `name` is `null`."),
 ],
 pred=[
  dict(q="What is the output?", src='String s = "hello";\ns.toUpperCase();\nSystem.out.println(s);', o=["HELLO", "hello", "Hello", "Compile error"], a=1, e="The new upper-case String is thrown away. `s` is unchanged."),
  dict(q="What is the output?", src='String a = "java";\nString b = new String("java");\nSystem.out.println((a == b) + " " + a.equals(b));', o=["true true", "false true", "true false", "false false"], a=1, e="Different objects (`==` false) with the same characters (`equals` true)."),
 ],
 code=[
  dict(t="Read two words. Print `Same` if they are equal ignoring case, otherwise `Different`.", inp="Java JAVA", out="Same", h="Use `equalsIgnoreCase`.", sol="Scanner sc = new Scanner(System.in);\nString a = sc.next();\nString b = sc.next();\nSystem.out.println(a.equalsIgnoreCase(b) ? \"Same\" : \"Different\");"),
  dict(t="This program should print `JAVA` but prints `java`. Fix it.", lab="BROKEN PROGRAM", inp='String s = "java";\ns.toUpperCase();\nSystem.out.println(s);', out="JAVA", h="The result of `toUpperCase()` is lost.", sol='String s = "java";\ns = s.toUpperCase();\nSystem.out.println(s);', why="Strings are immutable: `toUpperCase()` returns a **new** String. Store it with `s = s.toUpperCase();`."),
 ],
 con=dict(q="Explain why `a == b` can be `false` for two Strings that hold the same text, and how you should compare them instead.", a="`==` compares **references**. A String made with `new String(...)` (or read with `Scanner`) is a separate object from a pooled literal, so the addresses differ even if the characters are equal. Compare text with **`equals`** (case sensitive) or **`equalsIgnoreCase`**. Strings are immutable and literals are shared through the **String pool**, which is why `==` sometimes looks like it works for literals."),
)
Q["access"] = dict(
 mcq=[
  dict(q="Which expression gives the number of characters in a String `s`?", o=["`s.length`", "`s.length()`", "`s.size()`", "`length(s)`"], a=1, e="For Strings `length()` is a method. (`a.length` without brackets is for arrays.)"),
  dict(q="What is the index of the **last** character of `s`?", o=["`s.length()`", "`s.length() - 1`", "`s.length() + 1`", "`1`"], a=1, e="Indexes run from 0 to `length() - 1`."),
  dict(q="What does `\"computer\".substring(3, 6)` return?", o=["\"put\"", "\"mput\"", "\"pute\"", "\"omp\""], a=0, e="Indexes 3, 4, 5 are `p`, `u`, `t`. The end index 6 is excluded."),
  dict(q="`\"hello\".indexOf('z')` returns…", o=["0", "`-1`", "`null`", "An exception"], a=1, e="-1 is the 'not found' value."),
  dict(q="What does `s.charAt(s.length())` do?", o=["Returns the last character", "Returns `' '`", "Throws `StringIndexOutOfBoundsException`", "Returns -1"], a=2, e="The valid indexes stop at `length() - 1`, so `length()` is one past the end."),
 ],
 pred=[
  dict(q="What is the output?", src='String s = "welcome";\nSystem.out.println(s.substring(2, 5) + s.indexOf(\'o\'));', o=["lco4", "elc4", "lco3", "elco4"], a=0, e="`substring(2, 5)` = indexes 2, 3, 4 = `lco`. The first `o` is at index 4."),
  dict(q="What is the output?", src='String s = "banana";\nSystem.out.println(s.indexOf("an") + " " + s.lastIndexOf("an"));', o=["1 3", "1 4", "0 3", "2 4"], a=0, e="\"an\" starts at index 1 and again at index 3; there is no later one."),
 ],
 code=[
  dict(t="Read a word. Print the number of times the letter `a` occurs in it.", inp="banana", out="3", h="Loop with `charAt` and count.", sol="Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint count = 0;\nfor (int i = 0; i < s.length(); i++)\n    if (s.charAt(i) == 'a')\n        count++;\nSystem.out.println(count);"),
  dict(t="Read a word. Print its **middle part**: everything except the first and the last character.", inp="program", out="rogra", h="`substring(1, length() - 1)`.", sol="Scanner sc = new Scanner(System.in);\nString s = sc.next();\nSystem.out.println(s.substring(1, s.length() - 1));"),
 ],
 con=dict(q="Compare reading characters from an array `a` and from a String `s`. Name the length, the access and why you cannot write `s[2] = 'x'`.", a="For an array the length is the field `a.length`; for a String it is the **method** `s.length()`. An array element is read with `a[i]`; a String character with `s.charAt(i)`. A String is **immutable**, so there is no way to assign to one of its characters: you would build a new String (or use a `char[]` or a `StringBuilder` with `setCharAt`)."),
)
Q["more"] = dict(
 mcq=[
  dict(q="`\"apple\".compareTo(\"banana\")` is…", o=["Positive", "Zero", "Negative", "An exception"], a=2, e="'a' comes before 'b', so the result is negative (-1)."),
  dict(q="Which call removes the spaces at the beginning and the end only?", o=["`s.replace(\" \", \"\")`", "`s.trim()`", "`s.split(\" \")`", "`s.strip(' ')`"], a=1, e="`trim()` removes leading and trailing spaces. Spaces in the middle stay."),
  dict(q="`\"a,b,c\".split(\",\")` returns…", o=["A String with 3 characters", "An array of 3 Strings", "An array of 5 characters", "An `int`"], a=1, e="`split` returns a `String[]`: {\"a\", \"b\", \"c\"}."),
  dict(q="Why does `sc.nextInt()` followed by `sc.nextLine()` often return an empty line?", o=["`nextLine` is broken", "`nextInt` leaves the newline in the input", "`nextInt` reads the whole line", "Scanner cannot read text"], a=1, e="`nextInt` stops right after the digits and leaves the Enter key (newline). The next `nextLine` reads the rest of that line, which is empty."),
  dict(q="Which statement turns the text `\"42\"` into the number 42?", o=["`String.valueOf(\"42\")`", "`Integer.parseInt(\"42\")`", "`\"42\".toInt()`", "`(int) \"42\"`"], a=1, e="`Integer.parseInt` converts digits in a String to an `int`. `String.valueOf` goes the other way."),
 ],
 pred=[
  dict(q="What is the output?", src='String s = "a-b-c";\nString[] p = s.split("-");\nSystem.out.println(p.length + p[1]);', o=["3b", "2b", "3-", "b3"], a=0, e="Three pieces: a, b and c. `p.length` is 3 and `p[1]` is \"b\"; int + String gives `3b`."),
  dict(q="What is the output?", src='String x = "Apple";\nString y = "apple";\nSystem.out.println(x.compareTo(y));', o=["0", "1", "-32", "32"], a=2, e="'A' is 65 and 'a' is 97: 65 − 97 = −32."),
 ],
 code=[
  dict(t="Read a sentence (one line). Print the number of words.", inp="Java is a fun language", out="5", h="`nextLine()`, then `split(\" \")`.", sol="Scanner sc = new Scanner(System.in);\nString line = sc.nextLine();\nSystem.out.println(line.split(\" \").length);"),
  dict(t="Read a word. Print `Yes` if it starts with `ja` ignoring case, otherwise `No`.", inp="JavaScript", out="Yes", h="Convert to lower case first, then `startsWith`.", sol="Scanner sc = new Scanner(System.in);\nString s = sc.next().toLowerCase();\nSystem.out.println(s.startsWith(\"ja\") ? \"Yes\" : \"No\");"),
 ],
 con=dict(q="`s.toUpperCase()`, `s.trim()` and `s.replace('a', 'b')` all exist. What do they have in common, and what mistake do beginners make with them?", a="They all return a **new** String and never modify `s`, because Strings are immutable. The common mistake is calling the method and **ignoring the result** (`s.trim();`), so `s` is unchanged. The fix is to store the result: `s = s.trim();`. Since each returns a String, the calls can also be **chained**: `s.trim().toLowerCase()`."),
)
Q["sb"] = dict(
 mcq=[
  dict(q="What is the main difference between a `String` and a `StringBuilder`?", o=["StringBuilder is immutable", "StringBuilder can be changed in place", "String is faster to edit", "They are the same"], a=1, e="A StringBuilder is **mutable**: append, insert, delete and reverse change the same object."),
  dict(q="Which method adds text at the **end** of a StringBuilder?", o=["`add()`", "`append()`", "`push()`", "`concat()`"], a=1, e="`append` adds at the end and returns the same builder, so calls can be chained."),
  dict(q="How do you convert a StringBuilder `sb` into a String?", o=["`(String) sb`", "`sb.toString()`", "`String.sb()`", "`sb.string`"], a=1, e="`toString()` returns the content as an ordinary String."),
  dict(q="After `sb.reverse();` what happens to `sb`?", o=["A new reversed object is returned and `sb` is unchanged", "`sb` itself is now reversed", "Nothing", "Compile error"], a=1, e="`reverse()` works **in place** on the same object (and also returns it)."),
  dict(q="`new StringBuilder(\"hi\").equals(new StringBuilder(\"hi\"))` is…", o=["`true`", "`false`", "A compile error", "`null`"], a=1, e="StringBuilder does not override `equals`, so it compares addresses. Compare `toString()` values instead."),
 ],
 pred=[
  dict(q="What is the output?", src='StringBuilder sb = new StringBuilder("abc");\nsb.append("de").insert(1, "X");\nSystem.out.println(sb);', o=["aXbcde", "Xabcde", "abXcde", "abcdeX"], a=0, e="After append: abcde. `insert(1, \"X\")` puts X at index 1."),
  dict(q="What is the output?", src='StringBuilder sb = new StringBuilder("hello");\nsb.reverse();\nsb.setCharAt(0, \'O\');\nSystem.out.println(sb + " " + sb.length());', o=["Olleh 5", "olleh 5", "Oello 5", "hello 5"], a=0, e="`reverse()` gives olleh; changing index 0 to 'O' gives Olleh. The length is 5."),
 ],
 code=[
  dict(t="Read a word. Print it **reversed** using a StringBuilder.", inp="kiot", out="toik", h="`new StringBuilder(s).reverse()`.", sol="Scanner sc = new Scanner(System.in);\nString s = sc.next();\nSystem.out.println(new StringBuilder(s).reverse());"),
  dict(t="Read `n`. Print `1,2,...,n` with no comma at the end.", inp="5", out="1,2,3,4,5", h="Append the comma only before items after the first.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 1; i <= n; i++) {\n    if (i > 1)\n        sb.append(',');\n    sb.append(i);\n}\nSystem.out.println(sb);"),
 ],
 con=dict(q="Why is `s += x` inside a loop of 10 000 rounds a poor idea, and what do you use instead?", a="A String cannot change, so every `s += x` builds a **new** String and copies all the old characters into it: 10 000 objects and a growing amount of copying, which makes the loop slow. A **StringBuilder** keeps one mutable object and `append` adds at the end without copying the old text. Create it before the loop, call `sb.append(x)` inside, and call `sb.toString()` once at the end."),
)
Q["compare"] = dict(
 mcq=[
  dict(q="Which of these classes is **thread-safe** and mutable?", o=["`String`", "`StringBuilder`", "`StringBuffer`", "`Scanner`"], a=2, e="StringBuffer's methods are `synchronized`, so several threads can use one object safely."),
  dict(q="Which class is the usual best choice for building text in a **single-threaded** loop?", o=["`String`", "`StringBuilder`", "`StringBuffer`", "`char`"], a=1, e="StringBuilder has no locking overhead, so it is the fastest mutable choice."),
  dict(q="Why is `StringBuffer` slower than `StringBuilder`?", o=["It stores more text", "Its methods are synchronized (locking)", "It is immutable", "It uses the pool"], a=1, e="Each StringBuffer method acquires and releases a lock, which costs time."),
  dict(q="Which statement about StringBuilder and StringBuffer methods is true?", o=["They have completely different methods", "They have the same methods", "Only StringBuffer has `append`", "Only StringBuilder has `reverse`"], a=1, e="The API is the same: `append`, `insert`, `delete`, `reverse`, …"),
  dict(q="`String s1 = \"hi\"; String s2 = s1; s2 = s2 + \"!\";` What is `s1` now?", o=["\"hi!\"", "\"hi\"", "\"!\"", "`null`"], a=1, e="`s2 + \"!\"` creates a new String; `s1` still points to the old one."),
 ],
 pred=[
  dict(q="What is the output?", src='StringBuilder sb1 = new StringBuilder("hi");\nStringBuilder sb2 = sb1;\nsb2.append("!");\nSystem.out.println(sb1);', o=["hi", "hi!", "hi!!", "Compile error"], a=1, e="`sb2 = sb1` copies the reference, so both names point to the same builder."),
  dict(q="What is the output?", src='StringBuffer a = new StringBuffer("ab");\na.append("cd").reverse();\nSystem.out.println(a);', o=["abcd", "dcba", "cdab", "badc"], a=1, e="Append gives abcd, reverse gives dcba. StringBuffer behaves exactly like StringBuilder."),
 ],
 code=[
  dict(t="Read `n` words. Print them joined with `-` using a StringBuilder (no `-` at the end).", inp="3\nred green blue", out="red-green-blue", h="Add `-` before every word except the first.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < n; i++) {\n    if (i > 0)\n        sb.append('-');\n    sb.append(sc.next());\n}\nSystem.out.println(sb);"),
  dict(t="Read `n`. Print a right-angled triangle of stars with `n` rows, building each row with a StringBuilder.", inp="3", out="*\n**\n***", h="Append one `*` per row and print the builder.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 1; i <= n; i++) {\n    sb.append('*');\n    System.out.println(sb);\n}"),
 ],
 con=dict(q="Choose a class for each task and give one reason: (a) a constant error message, (b) building a report line by line in a loop, (c) a log buffer shared by several threads.", a="(a) **String**: fixed text; immutable and shared through the pool. (b) **StringBuilder**: many appends in one thread, mutable and fastest, with no new object per append. (c) **StringBuffer**: several threads change the same object, and its synchronized methods keep it consistent."),
)
