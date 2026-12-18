import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "This afternoon you solve <b>problems on Strings</b>. Four tools: the <b>Character class</b> to test one letter, <b>frequency arrays</b> to count letters, <b>StringBuilder</b> to build and reshape text, and the <b>sliding window</b> to scan a String in one pass. Each topic has animated visualizers, a problem ladder and a knowledge check. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>The big idea</b>A String is a row of characters, and a character is a number. Once you see that, counting letters, shifting letters and testing letters become small array and loop problems you already know from yesterday.</div>'
  '<div class="callout ok"><b>Before you start</b>You need this morning\'s String methods (<code>charAt</code>, <code>length</code>, <code>substring</code>, <code>split</code>) and yesterday\'s counter array and two-pointer ideas. Run each visualizer step by step and watch the counters and the window move.</div></div>',
]))

# ------------------------------------------------------------------ 1 Character class
S.append(section("charcls", 2, "Character class methods", "A <code>char</code> is a single character stored as a number. The <b>Character</b> class has ready-made <b>static methods</b> that answer one question about one <code>char</code>: is it a digit? a letter? upper case? Use them instead of writing range checks by hand.", [
  defs([("char", "One 16-bit character in single quotes: <code>'A'</code>, <code>'7'</code>. It behaves like a number: <code>'a' + 1</code> is 98."),
        ("Character", "A class (not the same as <code>char</code>) with static helper methods such as <code>Character.isDigit(ch)</code>."),
        ("Unicode code", "The number behind a character: <code>'A'</code> = 65, <code>'a'</code> = 97, <code>'0'</code> = 48, space = 32."),
        ("Cast", "<code>(char) 98</code> turns a number back into the character <code>'b'</code>.")]),
  real("airport scanner", "A scanner at the airport sorts each bag into a lane: liquids, electronics, normal. The <b>Character</b> methods are the same: you hand over <b>one</b> character and get a yes or no answer."),
  table(["Method", "True when the character is…", "Example"], [
    ["<code>Character.isDigit(ch)</code>", "0 to 9", "<code>'7'</code> → true"],
    ["<code>Character.isLetter(ch)</code>", "a letter, upper or lower case", "<code>'k'</code> → true"],
    ["<code>Character.isLetterOrDigit(ch)</code>", "a letter or a digit", "<code>'_'</code> → false"],
    ["<code>Character.isUpperCase(ch)</code>", "A to Z", "<code>'a'</code> → false"],
    ["<code>Character.isLowerCase(ch)</code>", "a to z", "<code>'a'</code> → true"],
    ["<code>Character.isWhitespace(ch)</code>", "space, tab or new line", "<code>' '</code> → true"],
    ["<code>Character.toUpperCase(ch)</code>", "returns the upper case <code>char</code>", "<code>'q'</code> → <code>'Q'</code>"],
    ["<code>Character.toLowerCase(ch)</code>", "returns the lower case <code>char</code>", "<code>'Q'</code> → <code>'q'</code>"],
    ["<code>Character.getNumericValue(ch)</code>", "the number a digit stands for", "<code>'7'</code> → 7"],
  ]),
  jprog("Testing single characters", '''
char c1 = 'G', c2 = '5', c3 = ' ', c4 = '#';
System.out.println(Character.isLetter(c1));
System.out.println(Character.isDigit(c2));
System.out.println(Character.isWhitespace(c3));
System.out.println(Character.isLetterOrDigit(c4));
System.out.println(Character.toLowerCase(c1));
System.out.println(Character.getNumericValue(c2) + 1);
System.out.println(c2 + 1);''', [("2", "<code>'G'</code> is a letter."), ("3", "<code>'5'</code> is a digit."), ("5", "<code>'#'</code> is neither letter nor digit → <code>false</code>."), ("7", "<code>getNumericValue('5')</code> is the <b>number</b> 5, plus 1 = 6."), ("8", "<code>c2 + 1</code> is <b>char code 53 + 1 = 54</b>. A <code>char</code> in arithmetic becomes an <code>int</code>, so this is not 6.")]),
  demo("charclass", "Sort every character into upper, lower, digit, space or other"),
  '<div class="grid2 rv"><div class="callout"><b>Digit character to number</b><br><code>ch - \'0\'</code> gives the digit\'s value: <code>\'7\' - \'0\'</code> = 7. This works because the digits are stored in order, 48 to 57.<br>Same idea for letters: <code>ch - \'a\'</code> gives 0 to 25.</div>'
  '<div class="callout warn"><b>Char arithmetic trap</b><br><code>char c = \'a\'; c + 1</code> is an <b>int</b> (98), not a char. To get <code>\'b\'</code> write <code>(char) (c + 1)</code>, or use <code>c++</code>.</div></div>',
  demo("charmath", "char is a number: ch - 'a' and the Caesar shift"),
  jprog("Digit sum and case swap", '''
String s = "Java2026Rocks";
int sum = 0;
StringBuilder t = new StringBuilder();
for (int i = 0; i < s.length(); i++) {
    char ch = s.charAt(i);
    if (Character.isDigit(ch))
        sum += ch - '0';
    if (Character.isUpperCase(ch))
        t.append(Character.toLowerCase(ch));
    else if (Character.isLowerCase(ch))
        t.append(Character.toUpperCase(ch));
    else
        t.append(ch);
}
System.out.println(sum);
System.out.println(t);''', [("7–8", "<code>'2' - '0'</code> = 2: add the digit's value, not its code."), ("9–12", "Upper becomes lower and the other way round."), ("13–14", "Digits and others are copied unchanged.")]),
  jpredict("What is the output?", "char c = 'c';\nc++;\nSystem.out.println(c);\nSystem.out.println(c + 1);\nSystem.out.println((char) (c + 1));", ["d\n101\ne", "d\n100\ne", "c\n100\nd", "d\nd\nd"], 0, "<code>c++</code> turns <code>'c'</code> into <code>'d'</code>. <code>c + 1</code> is an <b>int</b>: 100 + 1 = 101. The cast gives <code>'e'</code>."),
  mistakes([
    ["<code>Character.isDigit(s)</code> with a whole String", "Compile error: the method takes one <code>char</code>", "<code>Character.isDigit(s.charAt(i))</code>"],
    ["<code>sum += ch;</code> for a digit character", "Adds the code (e.g. 53), not the digit", "<code>sum += ch - '0';</code>"],
    ["<code>ch = Character.toUpperCase(ch)</code> forgotten: <code>Character.toUpperCase(ch);</code>", "The result is thrown away, like String methods", "Store or print the returned value"],
    ["<code>\"a\"</code> instead of <code>'a'</code> when comparing a char", "Double quotes make a String: <code>ch == \"a\"</code> will not compile", "<code>ch == 'a'</code>"],
  ]),
  ladder([
    ("Read a line of text. Print how many **letters**, **digits** and **spaces** it has.", "Character tests in a loop", ["Use `nextLine()` to read spaces.", "Three counters; `isLetter`, `isDigit`, `isWhitespace`."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nint letters = 0, digits = 0, spaces = 0;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isLetter(ch))\n        letters++;\n    else if (Character.isDigit(ch))\n        digits++;\n    else if (Character.isWhitespace(ch))\n        spaces++;\n}\nSystem.out.println(\"Letters: \" + letters);\nSystem.out.println(\"Digits: \" + digits);\nSystem.out.println(\"Spaces: \" + spaces);", "Room 42 is on floor 4"),
    ("Print the **sum of the digits** that appear inside a word or sentence.", "ch - '0'", ["Only add when `isDigit` is true.", "`ch - '0'` gives the value."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nint sum = 0;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isDigit(ch))\n        sum += ch - '0';\n}\nSystem.out.println(sum);", "abc12x9"),
    ("**Toggle the case** of every letter. Other characters stay as they are.", "isUpperCase / isLowerCase + StringBuilder", ["Build the result in a `StringBuilder`.", "Upper → `toLowerCase`, lower → `toUpperCase`, else copy."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isUpperCase(ch))\n        sb.append(Character.toLowerCase(ch));\n    else if (Character.isLowerCase(ch))\n        sb.append(Character.toUpperCase(ch));\n    else\n        sb.append(ch);\n}\nSystem.out.println(sb);", "Hello World 2026"),
    ("**Caesar cipher**: shift every lower case letter forward by `k` (wrap after z). Print the result.", "(ch - 'a' + k) % 26", ["Index = `ch - 'a'`.", "New letter = `(char) ('a' + (index + k) % 26)`.", "Keep non-letters unchanged."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint k = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isLowerCase(ch))\n        sb.append((char) ('a' + (ch - 'a' + k) % 26));\n    else\n        sb.append(ch);\n}\nSystem.out.println(sb);", "xyz-abc 3"),
    ("Check whether a password is **strong**: at least 8 characters with an upper case letter, a lower case letter and a digit. Print `Strong` or `Weak`.", "Three flags", ["Three booleans, all start false.", "Set each one inside the loop.", "Also test `s.length() >= 8`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nboolean up = false, low = false, dig = false;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isUpperCase(ch)) up = true;\n    else if (Character.isLowerCase(ch)) low = true;\n    else if (Character.isDigit(ch)) dig = true;\n}\nSystem.out.println(s.length() >= 8 && up && low && dig ? \"Strong\" : \"Weak\");", "Kiot2026x"),
  ]),
  kc("charcls"),
]))

# ------------------------------------------------------------------ 2 Frequency arrays
S.append(section("freq", 3, "Frequency arrays on Strings", "Yesterday you counted digits with <code>cnt[x]++</code>. For text the trick is the same: a <b>counter array of size 26</b>, one cell per letter, and <code>ch - 'a'</code> turns the letter into its cell number. One pass counts every letter; no nested loop needed.", [
  defs([("Frequency array", "An <code>int[26]</code> where <code>cnt[0]</code> counts <code>'a'</code>, <code>cnt[1]</code> counts <code>'b'</code> … <code>cnt[25]</code> counts <code>'z'</code>."),
        ("Index of a letter", "<code>ch - 'a'</code>. For example <code>'d' - 'a'</code> = 3."),
        ("Anagram", "Two words made from exactly the same letters with the same counts: <i>listen</i> and <i>silent</i>."),
        ("Pass", "One complete walk over the data. Counting first and answering in a second pass is a very common plan.")]),
  real("pigeon holes", "A post office has 26 pigeon holes labelled a to z. For every letter in a word you drop a token into its hole. At the end, each hole's token count is the letter's frequency."),
  syntax("int[] cnt = new int[26];\nfor (int i = 0; i < s.length(); i++)\n    cnt[s.charAt(i) - 'a']++;          // count\n\nfor (int k = 0; k < 26; k++)\n    if (cnt[k] > 0)\n        System.out.println((char) ('a' + k) + \" \" + cnt[k]);   // report"),
  table(["Task", "Plan with a counter array", "Cost"], [
    ["Count each letter", "One pass, <code>cnt[ch - 'a']++</code>", "O(n)"],
    ["Most frequent letter", "Count, then scan the 26 cells for the biggest", "O(n + 26)"],
    ["Anagram check", "<code>+1</code> for word 1, <code>-1</code> for word 2; all cells must be 0", "O(n)"],
    ["First non-repeating letter", "Count first, then walk the word again and stop at the first cell equal to 1", "O(n)"],
    ["Has a duplicate letter?", "Stop as soon as a cell becomes 2", "O(n)"],
  ]),
  demo("anagram", "Anagram check with +1 and −1 on the counter array"),
  demo("firstuniq", "First non-repeating character: count, then scan in the original order"),
  jprog("Most frequent letter", '''
String s = "mississippi";
int[] cnt = new int[26];
for (int i = 0; i < s.length(); i++)
    cnt[s.charAt(i) - 'a']++;
int best = 0;
for (int k = 1; k < 26; k++)
    if (cnt[k] > cnt[best])
        best = k;
System.out.println((char) ('a' + best) + " " + cnt[best]);''', [("3–5", "Count every letter in one pass."), ("6–9", "Scan the 26 cells. <code>&gt;</code> (not <code>&gt;=</code>) keeps the <b>smaller letter</b> when two letters tie."), ("10", "Turn the winning cell number back into a letter with <code>(char) ('a' + best)</code>.")]),
  jprog("Frequency of characters of any kind (size 128)", '''
String s = "Hello, Java 9!";
int[] cnt = new int[128];
for (int i = 0; i < s.length(); i++)
    cnt[s.charAt(i)]++;
for (int c = 0; c < 128; c++)
    if (cnt[c] > 0)
        System.out.println("'" + (char) c + "' = " + cnt[c]);''', [("3", "For text with capitals, digits and symbols use size <b>128</b> (all ASCII codes)."), ("4–5", "The char itself is the index: no <code>- 'a'</code> needed."), ("6–8", "Print only the characters that occurred.")]),
  jpredict("What is the output?", "String s = \"banana\";\nint[] cnt = new int[26];\nfor (char ch : s.toCharArray())\n    cnt[ch - 'a']++;\nSystem.out.println(cnt[0] + \" \" + cnt[1] + \" \" + cnt['n' - 'a']);", ["3 1 2", "1 3 2", "3 1 3", "2 1 3"], 0, "<code>a</code> appears 3 times, <code>b</code> once and <code>n</code> twice."),
  mistakes([
    ["<code>cnt[ch]++</code> with <code>new int[26]</code>", "<code>ch</code> is 97 to 122: <code>ArrayIndexOutOfBoundsException</code>", "<code>cnt[ch - 'a']++</code>"],
    ["Counting a String with capital letters in a size-26 array", "<code>'A' - 'a'</code> is −32: negative index", "<code>toLowerCase()</code> first, or use size 128"],
    ["Looping over the <b>counter array</b> to find the first non-repeating letter", "You get the alphabetically first one, not the first in the word", "Loop over the <b>word</b> and look up its counter"],
    ["Printing <code>cnt[k]</code> instead of the letter", "Prints a number only", "<code>(char) ('a' + k)</code>"],
  ]),
  ladder([
    ("Read a lowercase word. Print each letter that appears and how many times, in alphabetical order.", "cnt[26] and a report loop", ["Count with `cnt[ch - 'a']++`.", "Print only cells above 0, using `(char) ('a' + k)`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint[] cnt = new int[26];\nfor (int i = 0; i < s.length(); i++)\n    cnt[s.charAt(i) - 'a']++;\nfor (int k = 0; k < 26; k++)\n    if (cnt[k] > 0)\n        System.out.println((char) ('a' + k) + \" \" + cnt[k]);", "programming"),
    ("Count the **vowels** and **consonants** in a lowercase word.", "Frequency, then add up", ["Count all letters first.", "Add the five vowel cells; the rest are consonants.", "Or skip the array and test with `\"aeiou\".indexOf(ch) >= 0`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint v = 0;\nfor (int i = 0; i < s.length(); i++)\n    if (\"aeiou\".indexOf(s.charAt(i)) >= 0)\n        v++;\nSystem.out.println(\"Vowels: \" + v);\nSystem.out.println(\"Consonants: \" + (s.length() - v));", "education"),
    ("Print `Duplicate` if any letter repeats in the word, otherwise `Unique`.", "Stop when a counter hits 2", ["Increment, then test the same cell.", "Use a flag and `break`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint[] cnt = new int[26];\nboolean dup = false;\nfor (int i = 0; i < s.length(); i++) {\n    if (++cnt[s.charAt(i) - 'a'] == 2) {\n        dup = true;\n        break;\n    }\n}\nSystem.out.println(dup ? \"Duplicate\" : \"Unique\");", "keyboard"),
    ("Print the **first non-repeating** character of a word, or `None`.", "Count, then scan the word", ["Pass 1 counts.", "Pass 2 walks the word and stops at the first count of 1."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint[] cnt = new int[26];\nfor (int i = 0; i < s.length(); i++)\n    cnt[s.charAt(i) - 'a']++;\nchar ans = '-';\nfor (int i = 0; i < s.length(); i++)\n    if (cnt[s.charAt(i) - 'a'] == 1) {\n        ans = s.charAt(i);\n        break;\n    }\nSystem.out.println(ans == '-' ? \"None\" : String.valueOf(ans));", "statistics"),
    ("Two lowercase words: print `Anagram` or `Not anagram`.", "+1 for word 1, −1 for word 2", ["Different lengths can never be anagrams.", "All 26 cells must end at 0."], "Scanner sc = new Scanner(System.in);\nString a = sc.next(), b = sc.next();\nint[] cnt = new int[26];\nfor (int i = 0; i < a.length(); i++)\n    cnt[a.charAt(i) - 'a']++;\nfor (int i = 0; i < b.length(); i++)\n    cnt[b.charAt(i) - 'a']--;\nboolean ok = true;\nfor (int c : cnt)\n    if (c != 0)\n        ok = false;\nSystem.out.println(ok ? \"Anagram\" : \"Not anagram\");", "listen silent"),
    ("Print the letters that are in the first word but **not** in the second (each once, alphabetical).", "Two counter arrays or one seen array", ["Mark every letter of word 2 as present.", "Walk the 26 cells: in word 1 and not in word 2."], "Scanner sc = new Scanner(System.in);\nString a = sc.next(), b = sc.next();\nboolean[] inA = new boolean[26], inB = new boolean[26];\nfor (int i = 0; i < a.length(); i++)\n    inA[a.charAt(i) - 'a'] = true;\nfor (int i = 0; i < b.length(); i++)\n    inB[b.charAt(i) - 'a'] = true;\nStringBuilder sb = new StringBuilder();\nfor (int k = 0; k < 26; k++)\n    if (inA[k] && !inB[k])\n        sb.append((char) ('a' + k));\nSystem.out.println(sb.length() == 0 ? \"None\" : sb.toString());", "programming ring"),
  ]),
  kc("freq"),
]))

# ------------------------------------------------------------------ 3 StringBuilder manipulation
S.append(section("sbmanip", 4, "StringBuilder manipulation", "This morning you met <code>StringBuilder</code>. Now you use it for real text jobs: reverse, clean, compress and rebuild. The pattern is always the same: <b>read the String, decide what to keep, append it to a StringBuilder, print it</b>.", [
  defs([("append", "Adds text or a <code>char</code> at the end. Returns the same builder, so calls can be chained."),
        ("reverse()", "Reverses the builder in place: a one-line reverse for text."),
        ("insert / deleteCharAt / setCharAt", "Edit in the middle without creating new Strings."),
        ("Builder pattern", "Loop over the input, <code>append</code> what you keep, finish with <code>toString()</code>.")]),
  real("assembly line", "The loop is a conveyor belt that brings letters one by one. At the end of the belt a worker (the StringBuilder) picks the letters worth keeping and places them in a box in order."),
  table(["Job", "Idea", "Key code"], [
    ["Reverse a String", "Let the builder do it", "<code>new StringBuilder(s).reverse().toString()</code>"],
    ["Palindrome check", "Compare with its own reverse", "<code>s.equals(rev)</code>"],
    ["Remove vowels / spaces", "Append only what you keep", "<code>if (keep) sb.append(ch)</code>"],
    ["Reverse the words", "Split, then append from the last word", "<code>split(\" \")</code> + loop backwards"],
    ["Compress letters", "Measure each run, append letter and count", "<code>sb.append(ch).append(len)</code>"],
    ["Capitalise each word", "Upper-case the letter after a space", "<code>Character.toUpperCase</code>"],
  ]),
  demo("revwords", "Reverse the order of the words with split and StringBuilder"),
  demo("rle", "Run-length compression: aaabbc → a3b2c1"),
  jprog("Reverse, palindrome and vowel removal", '''
String s = "Madam Arora";
String clean = s.replace(" ", "").toLowerCase();
String rev = new StringBuilder(clean).reverse().toString();
System.out.println(rev);
System.out.println(clean.equals(rev));
StringBuilder sb = new StringBuilder();
for (int i = 0; i < s.length(); i++) {
    char ch = s.charAt(i);
    if ("aeiouAEIOU".indexOf(ch) < 0)
        sb.append(ch);
}
System.out.println(sb);''', [("2", "Remove spaces and ignore case first."), ("3", "<code>reverse()</code> changes the <b>builder</b>; <code>toString()</code> gives a String back."), ("4", "A palindrome equals its reverse: use <code>equals</code>, never <code>==</code>."), ("6–11", "Keep a letter only if it is <b>not</b> found in the vowel string (<code>indexOf</code> is −1).")]),
  jprog("Capitalise the first letter of each word", '''
String s = "learn java with kiot";
StringBuilder sb = new StringBuilder();
boolean start = true;
for (int i = 0; i < s.length(); i++) {
    char ch = s.charAt(i);
    if (ch == ' ') {
        start = true;
        sb.append(ch);
    } else if (start) {
        sb.append(Character.toUpperCase(ch));
        start = false;
    } else {
        sb.append(ch);
    }
}
System.out.println(sb);''', [("3", "<code>start</code> is true while we are at the first letter of a word."), ("5–8", "A space means the next letter starts a new word."), ("9–11", "Upper-case the first letter, then switch the flag off.")]),
  jpredict("What is the output?", "StringBuilder sb = new StringBuilder(\"abc\");\nsb.append(\"de\").reverse();\nsb.insert(0, '-');\nsb.deleteCharAt(sb.length() - 1);\nSystem.out.println(sb);", ["-edcb", "-edcba", "edcb", "-abcd"], 0, "<code>abcde</code> reversed is <code>edcba</code>; insert gives <code>-edcba</code>; deleting the last character leaves <code>-edcb</code>."),
  mistakes([
    ["<code>String r = sb.reverse();</code>", "Compile error: <code>reverse()</code> returns a StringBuilder", "<code>String r = sb.reverse().toString();</code>"],
    ["<code>new StringBuilder(s).reverse() == s</code>", "Compares a builder with a String: always false", "Compare <code>.toString()</code> with <code>equals</code>"],
    ["<code>sb.append(a + b)</code> with two chars", "<code>'a' + 'b'</code> adds the codes (195)", "<code>sb.append(a).append(b)</code>"],
    ["Printing a builder after changing the String it was made from", "The builder holds a <b>copy</b>; later changes to <code>s</code> are not seen", "Build the builder from the final String"],
  ]),
  ladder([
    ("Read a word. Print it **reversed**, and `Palindrome` or `Not palindrome`.", "StringBuilder.reverse()", ["`new StringBuilder(s).reverse().toString()`.", "Compare with `equals`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nString rev = new StringBuilder(s).reverse().toString();\nSystem.out.println(rev);\nSystem.out.println(s.equals(rev) ? \"Palindrome\" : \"Not palindrome\");", "level"),
    ("Remove all **vowels** from a sentence and print what is left.", "Builder pattern with a filter", ["Use `nextLine()`.", "Keep a character when `\"aeiouAEIOU\".indexOf(ch) < 0`."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (\"aeiouAEIOU\".indexOf(ch) < 0)\n        sb.append(ch);\n}\nSystem.out.println(sb);", "Welcome to Salem"),
    ("**Reverse the order of the words** in a sentence.", "split + loop backwards", ["`s.split(\" \")` gives the words.", "Append from the last word to the first; add a space except after the last."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nString[] w = s.split(\" \");\nStringBuilder sb = new StringBuilder();\nfor (int i = w.length - 1; i >= 0; i--) {\n    sb.append(w[i]);\n    if (i > 0)\n        sb.append(\" \");\n}\nSystem.out.println(sb);", "I love Java"),
    ("**Reverse each word** but keep the word order.", "split + reverse each word", ["For every word: `new StringBuilder(word).reverse()`.", "Join with spaces."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nString[] w = s.split(\" \");\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < w.length; i++) {\n    sb.append(new StringBuilder(w[i]).reverse());\n    if (i < w.length - 1)\n        sb.append(\" \");\n}\nSystem.out.println(sb);", "I love Java"),
    ("**Run-length encode** a lowercase word: `aaabbc` → `a3b2c1`.", "Measure each run", ["Inner loop moves `j` while the letter repeats.", "Append the letter and `j - i`, then set `i = j`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nStringBuilder sb = new StringBuilder();\nint i = 0;\nwhile (i < s.length()) {\n    char ch = s.charAt(i);\n    int j = i;\n    while (j < s.length() && s.charAt(j) == ch)\n        j++;\n    sb.append(ch).append(j - i);\n    i = j;\n}\nSystem.out.println(sb);", "aaabbc"),
    ("**Capitalise** the first letter of every word in a sentence.", "A flag for the word start", ["`start` is true at the beginning and after each space.", "Upper-case the letter when `start` is true."], "Scanner sc = new Scanner(System.in);\nString s = sc.nextLine();\nStringBuilder sb = new StringBuilder();\nboolean start = true;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (ch == ' ') {\n        start = true;\n        sb.append(ch);\n    } else if (start) {\n        sb.append(Character.toUpperCase(ch));\n        start = false;\n    } else {\n        sb.append(ch);\n    }\n}\nSystem.out.println(sb);", "learn java with kiot"),
  ]),
  kc("sbmanip"),
]))

# ------------------------------------------------------------------ 4 Sliding window
S.append(section("window", 5, "Sliding window (introduction)", "A <b>window</b> is a block of neighbouring items. Instead of recomputing the answer for every block, you <b>slide</b> the block one step: add the item that enters, remove the item that leaves. One pass, no nested loop.", [
  defs([("Window", "A run of consecutive positions <code>left..right</code> in an array or String."),
        ("Fixed window", "The size <code>k</code> never changes. Both ends move one step together."),
        ("Variable window", "The size changes. <code>right</code> grows the window; <code>left</code> shrinks it when a rule is broken."),
        ("Slide", "Move the window one step: <code>sum += new item - old item</code>.")]),
  real("train window", "You look at the countryside through a train window. The view shifts a little at a time: one new tree appears on the right, one disappears on the left. You never re-draw the whole picture."),
  table(["", "Brute force", "Sliding window"], [
    ["Idea", "Recompute each block from scratch", "Update the previous block's answer"],
    ["Work per block", "k steps", "2 steps (add one, drop one)"],
    ["Total (n items, size k)", "about n × k", "about n"],
    ["n = 100 000, k = 1 000", "about 100 million steps", "about 100 thousand steps"],
  ]),
  demo("window", "Fixed window: maximum sum of k numbers, or most vowels in k letters"),
  jprog("Brute force versus sliding window (same answer)", '''
int[] a = {2, 1, 5, 1, 3, 2};
int k = 3;
int best1 = Integer.MIN_VALUE;
for (int i = 0; i + k <= a.length; i++) {
    int s = 0;
    for (int j = i; j < i + k; j++)
        s += a[j];
    best1 = Math.max(best1, s);
}
int sum = 0;
for (int i = 0; i < k; i++)
    sum += a[i];
int best2 = sum;
for (int i = k; i < a.length; i++) {
    sum += a[i] - a[i - k];
    best2 = Math.max(best2, sum);
}
System.out.println(best1 + " " + best2);''', [("4–9", "Brute force: an inner loop adds <code>k</code> numbers for <b>every</b> start position."), ("10–12", "Sliding window: compute the first window once."), ("14–17", "Each slide adds <code>a[i]</code> and subtracts <code>a[i - k]</code>: two operations.")]),
  demo("varwin", "Variable window: longest substring without a repeated letter"),
  table(["Window type", "Typical question", "When the window moves"], [
    ["Fixed size k", "Maximum sum of k numbers; most vowels in k letters; average of every k", "Both ends move one step each round"],
    ["Variable size", "Longest substring without repeats; smallest block with sum ≥ target", "<code>right</code> always moves; <code>left</code> moves while a rule is broken"],
  ]),
  jpredict("What is the output?", "int[] a = {4, 1, 7, 2, 9, 3};\nint k = 2, sum = 0;\nfor (int i = 0; i < k; i++)\n    sum += a[i];\nint best = sum;\nfor (int i = k; i < a.length; i++) {\n    sum += a[i] - a[i - k];\n    best = Math.max(best, sum);\n}\nSystem.out.println(best);", ["11", "9", "12", "10"], 2, "Windows of 2: (4,1)=5, (1,7)=8, (7,2)=9, (2,9)=11, (9,3)=12. The best is <b>12</b>."),
  mistakes([
    ["Loop <code>for (int i = k; ...)</code> but never computing the <b>first</b> window", "The first block is missing; wrong answer", "Compute the first window before the sliding loop"],
    ["<code>a[i - k + 1]</code> instead of <code>a[i - k]</code> as the leaving item", "Off by one: removes the wrong item", "The item leaving is <code>a[i - k]</code>"],
    ["<code>k</code> larger than the array length", "<code>ArrayIndexOutOfBoundsException</code> in the first loop", "Check <code>k &lt;= n</code> first"],
    ["Forgetting to update <code>best</code> inside the sliding loop", "Only the last window is compared", "<code>best = Math.max(best, sum)</code> every round"],
  ]),
  ladder([
    ("Read `n` numbers and `k`. Print the **maximum sum of k consecutive** numbers.", "Fixed window", ["Sum the first k numbers.", "Slide: add `a[i]`, subtract `a[i - k]`.", "Keep the maximum."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nint k = sc.nextInt();\nint sum = 0;\nfor (int i = 0; i < k; i++)\n    sum += a[i];\nint best = sum;\nfor (int i = k; i < n; i++) {\n    sum += a[i] - a[i - k];\n    best = Math.max(best, sum);\n}\nSystem.out.println(best);", "6\n2 1 5 1 3 2\n3"),
    ("Print the **average of every window** of size k (one decimal place).", "Fixed window, print each time", ["Print `sum / (double) k` after the first window and after each slide.", "Use `printf(\"%.1f\", ...)`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nint k = sc.nextInt();\nint sum = 0;\nfor (int i = 0; i < k; i++)\n    sum += a[i];\nSystem.out.printf(\"%.1f \", sum / (double) k);\nfor (int i = k; i < n; i++) {\n    sum += a[i] - a[i - k];\n    System.out.printf(\"%.1f \", sum / (double) k);\n}\nSystem.out.println();", "5\n1 3 2 6 4\n2"),
    ("Print the **largest number of vowels** in any block of k letters of a lowercase word.", "Fixed window on a String", ["Count vowels of the first k letters.", "On each slide: +1 if the new letter is a vowel, −1 if the old one was."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint k = sc.nextInt();\nint cnt = 0;\nfor (int i = 0; i < k; i++)\n    if (\"aeiou\".indexOf(s.charAt(i)) >= 0)\n        cnt++;\nint best = cnt;\nfor (int i = k; i < s.length(); i++) {\n    if (\"aeiou\".indexOf(s.charAt(i)) >= 0)\n        cnt++;\n    if (\"aeiou\".indexOf(s.charAt(i - k)) >= 0)\n        cnt--;\n    best = Math.max(best, cnt);\n}\nSystem.out.println(best);", "abciiidef\n3"),
    ("Print the **length of the longest block of 1s** in a 0/1 array.", "Variable window (or a running counter)", ["`run` counts the current block of 1s.", "A 0 resets it to 0. Keep the maximum."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint run = 0, best = 0;\nfor (int i = 0; i < n; i++) {\n    int x = sc.nextInt();\n    run = x == 1 ? run + 1 : 0;\n    best = Math.max(best, run);\n}\nSystem.out.println(best);", "10\n1 1 0 1 1 1 0 1 1 0"),
    ("Print the **length of the longest substring without repeating letters**.", "Variable window with a seen array", ["Grow `right` one letter at a time.", "While the letter is already seen, remove `s[left]` and move `left`."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nboolean[] seen = new boolean[26];\nint left = 0, best = 0;\nfor (int right = 0; right < s.length(); right++) {\n    while (seen[s.charAt(right) - 'a']) {\n        seen[s.charAt(left) - 'a'] = false;\n        left++;\n    }\n    seen[s.charAt(right) - 'a'] = true;\n    best = Math.max(best, right - left + 1);\n}\nSystem.out.println(best);", "abcabcbb"),
  ]),
  kc("window"),
]))

# ------------------------------------------------------------------ 5 choosing the tool
S.append(section("pick", 6, "Choosing the technique", "Before you write a loop, read the problem and look for the <b>clue words</b>. The right tool often decides the whole solution.", [
  table(["Clue in the problem", "Tool", "Time"], [
    ["Is it a digit / letter / upper case? Count letters, digits, spaces", "<b>Character</b> methods + counters", "O(n)"],
    ["How many times? Most frequent? Anagram? First non-repeating? Duplicate?", "<b>Frequency array</b> (<code>cnt[ch - 'a']</code>)", "O(n)"],
    ["Reverse, remove, compress, capitalise, rebuild text", "<b>StringBuilder</b> (append what you keep)", "O(n)"],
    ["Palindrome or symmetry", "Two pointers, or compare with the reverse", "O(n)"],
    ["k in a row; longest / shortest block with a rule", "<b>Sliding window</b>", "O(n)"],
    ["Building a long text with <code>+</code> in a loop", "Replace <code>+</code> by <b>StringBuilder</b>", "O(n) not O(n²)"],
  ]),
  '<div class="grid2 rv"><div class="callout"><b>Before you code</b><br>1. What is asked: a count, a new String, a yes/no, a best block?<br>2. Which characters can appear: only a–z, or anything?<br>3. Does the order of the answer matter?<br>4. Write the brute force in words, then ask what it repeats.</div>'
  '<div class="callout ok"><b>Edge cases to test</b><br>• empty or one-letter word<br>• all letters equal (<code>aaaa</code>)<br>• capital letters and spaces<br>• k equal to the length<br>• no answer (print the right message)</div></div>',
  jpredict("What is the output?", "String s = \"abcabcbb\";\nint[] cnt = new int[26];\nint best = 0;\nfor (int i = 0; i < s.length(); i++) {\n    cnt[s.charAt(i) - 'a']++;\n    best = Math.max(best, cnt[s.charAt(i) - 'a']);\n}\nSystem.out.println(best);", ["3", "4", "2", "8"], 1, "The letter <code>b</code> appears 4 times (positions 1, 4, 6, 7), the highest count."),
  jpredict("What is the output?", "String s = \"Hello World\";\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isUpperCase(ch))\n        sb.append(ch);\n}\nSystem.out.println(sb.reverse());", ["WH", "HW", "Hello", "dlroW olleH"], 0, "The capital letters are H and W in that order: <code>HW</code>. Reversed: <code>WH</code>."),
  mistakes([
    ["Using a nested loop to count each letter", "O(n²), slow for long text", "One pass with a counter array"],
    ["Using <code>s = s + ch</code> inside a loop of 100 000 steps", "Creates 100 000 objects", "<code>StringBuilder.append</code>"],
    ["Using a size-26 counter array for mixed case or symbols", "Negative or too large index", "Normalise with <code>toLowerCase()</code>, or use size 128"],
    ["Sliding window with <code>left</code> and <code>right</code> mixed up", "Window length off by one", "Length = <code>right - left + 1</code>"],
  ]),
  kc("pick"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 09 · Afternoon · 1:15 PM – 4:30 PM · Java Strings</div>
  <h1>Strings — <span class="g">Problem Solving</span></h1>
  <p>Turn String topics into solved problems. <b>Character class methods</b> to test and convert one character, <b>frequency arrays</b> to count letters and spot anagrams, <b>StringBuilder manipulation</b> to reverse, clean and compress text, and an introduction to the <b>sliding window</b>. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check.</p>
  <div class="chips"><span class="chip">Character class</span><span class="chip">ch - 'a'</span><span class="chip">Caesar shift</span><span class="chip">frequency array</span><span class="chip">anagram</span><span class="chip">first non-repeating</span><span class="chip">StringBuilder</span><span class="chip">reverse words</span><span class="chip">run-length</span><span class="chip">sliding window</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("charcls", "Character class methods"), ("freq", "Frequency arrays"), ("sbmanip", "StringBuilder manipulation"), ("window", "Sliding window"), ("pick", "Choosing the technique")]
