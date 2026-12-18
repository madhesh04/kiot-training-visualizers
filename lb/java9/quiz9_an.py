# Knowledge-check banks for Day 9 AN. Predictions and solutions are RUN as real Java at build time.
Q = {}
SC = "Scanner sc = new Scanner(System.in);\n"
Q["charcls"] = dict(
 mcq=[
  dict(q="Which call tells you whether a `char ch` is a digit?", o=["`Character.isDigit(ch)`", "`ch.isDigit()`", "`Character.digit(ch)`", "`isDigit(ch)`"], a=0, e="`char` is a primitive, so it has no methods. The helper methods are **static** methods of the `Character` class: `Character.isDigit(ch)`."),
  dict(q="`'7' - '0'` evaluates to…", o=["55", "7", "'7'", "48"], a=1, e="Digits are stored in order (48 to 57), so subtracting `'0'` gives the digit's **value**: 7."),
  dict(q="Which expression gives the next letter after `char c = 'a'`?", o=["`c + 1`", "`(char) (c + 1)`", "`c + \"1\"`", "`'c' + 1`"], a=1, e="`c + 1` is an `int` (98). The cast `(char)` turns it back into the character `'b'`."),
  dict(q="`Character.isLetter(ch)` is true for…", o=["Only lower case letters", "Only upper case letters", "Upper and lower case letters", "Letters and digits"], a=2, e="`isLetter` accepts any letter. For a letter or a digit use `isLetterOrDigit`."),
  dict(q="Why does `cnt[ch]++` fail for `int[] cnt = new int[26]` and `ch = 'e'`?", o=["`'e'` is not a number", "The index is 101, outside 0..25", "Arrays cannot be indexed by char", "It does not fail"], a=1, e="`'e'` is 101. You need `ch - 'a'` (= 4) to get a position inside the 26 cells."),
 ],
 pred=[
  dict(q="What is the output?", src="char c = '5';\nSystem.out.println(c - '0' + 1);", o=["6", "54", "5", "1"], a=0, e="`'5' - '0'` is the **int** 5, plus 1 = 6."),
  dict(q="What is the output?", src="String s = \"Ab1 Cd2\";\nint up = 0, dg = 0;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isUpperCase(ch)) up++;\n    if (Character.isDigit(ch)) dg++;\n}\nSystem.out.println(up + \" \" + dg);", o=["2 2", "2 1", "1 2", "3 2"], a=0, e="Upper case: `A`, `C` = 2. Digits: `1`, `2` = 2."),
 ],
 code=[
  dict(t="Read a line. Print the number of **letters**, then the number of **digits**, on one line separated by a space.", inp="Room 42 is on floor 4", out="13 3", h="Use `nextLine()`; test with `isLetter` and `isDigit`.", sol=SC + "String s = sc.nextLine();\nint letters = 0, digits = 0;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isLetter(ch))\n        letters++;\n    else if (Character.isDigit(ch))\n        digits++;\n}\nSystem.out.println(letters + \" \" + digits);"),
  dict(t="Read a word and a shift `k`. Print the word with every lower case letter shifted forward by `k` (wrap after `z`).", inp="xyz 3", out="abc", h="`(char) ('a' + (ch - 'a' + k) % 26)`.", sol=SC + "String s = sc.next();\nint k = sc.nextInt();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    sb.append((char) ('a' + (ch - 'a' + k) % 26));\n}\nSystem.out.println(sb);"),
 ],
 con=dict(q="Explain why a `char` can be used in arithmetic. Use the words **code**, **ch - 'a'** and **cast**.", a="Every `char` is stored as a number, its Unicode **code** (`'a'` is 97). In arithmetic Java uses that number, so `ch - 'a'` gives the letter's position 0 to 25 and `ch - '0'` gives a digit's value. The result of arithmetic is an `int`; to get a character back we need a **cast**: `(char) ('a' + 2)` is `'c'`.")
)
Q["freq"] = dict(
 mcq=[
  dict(q="How large should the counter array be for lower case English letters?", o=["10", "26", "52", "256 always"], a=1, e="There are 26 letters, one cell each. (Use 128 when capitals, digits and symbols can appear.)"),
  dict(q="What does `cnt['d' - 'a']++` do?", o=["Adds 4 to cell 0", "Increases the counter for the letter d (cell 3)", "Prints d", "Deletes d"], a=1, e="`'d' - 'a'` is 3, so cell 3, the counter of `d`, goes up by one."),
  dict(q="Two words are anagrams. After adding for word 1 and subtracting for word 2, the counters are…", o=["All 1", "All equal to the word length", "All 0", "Sorted"], a=2, e="Every letter was added exactly as many times as it was removed, so every cell returns to **0**."),
  dict(q="To find the **first** non-repeating character you must scan…", o=["The counter array from 0 to 25", "The original word, looking up each counter", "Only the last letter", "The word in reverse"], a=1, e="The counter array has no idea of the original order. Walking the **word** keeps the order, and the first letter whose count is 1 is the answer."),
  dict(q="What is the time complexity of counting the letters of a word of length n with a counter array?", o=["O(1)", "O(n)", "O(n²)", "O(26ⁿ)"], a=1, e="One pass over n letters, each update is a single array access: **O(n)**."),
 ],
 pred=[
  dict(q="What is the output?", src="String s = \"level\";\nint[] cnt = new int[26];\nfor (char ch : s.toCharArray())\n    cnt[ch - 'a']++;\nSystem.out.println(cnt['l' - 'a'] + \" \" + cnt['e' - 'a'] + \" \" + cnt['v' - 'a']);", o=["2 2 1", "1 2 2", "2 1 2", "2 2 2"], a=0, e="`level`: l twice, e twice, v once."),
  dict(q="What is the output?", src="int[] cnt = new int[26];\nfor (char ch : \"abc\".toCharArray()) cnt[ch - 'a']++;\nfor (char ch : \"cab\".toCharArray()) cnt[ch - 'a']--;\nint nonZero = 0;\nfor (int c : cnt) if (c != 0) nonZero++;\nSystem.out.println(nonZero);", o=["0", "3", "1", "26"], a=0, e="`cab` has the same letters as `abc`, so every counter returns to 0."),
 ],
 code=[
  dict(t="Read a lowercase word. Print the **most frequent letter** and its count (smaller letter on a tie), like `a 3`.", inp="banana", out="a 3", h="Count first, then scan the 26 cells using `>`.", sol=SC + "String s = sc.next();\nint[] cnt = new int[26];\nfor (int i = 0; i < s.length(); i++)\n    cnt[s.charAt(i) - 'a']++;\nint best = 0;\nfor (int k = 1; k < 26; k++)\n    if (cnt[k] > cnt[best])\n        best = k;\nSystem.out.println((char) ('a' + best) + \" \" + cnt[best]);"),
  dict(t="Read two lowercase words. Print `Anagram` or `Not anagram`.", inp="silent listen", out="Anagram", h="`+1` for word 1, `-1` for word 2; every cell must end at 0.", sol=SC + "String a = sc.next(), b = sc.next();\nint[] cnt = new int[26];\nfor (int i = 0; i < a.length(); i++)\n    cnt[a.charAt(i) - 'a']++;\nfor (int i = 0; i < b.length(); i++)\n    cnt[b.charAt(i) - 'a']--;\nboolean ok = true;\nfor (int c : cnt)\n    if (c != 0)\n        ok = false;\nSystem.out.println(ok ? \"Anagram\" : \"Not anagram\");"),
 ],
 con=dict(q="Why is a frequency array faster than counting each letter with a nested loop? Use the words **one pass** and **index**.", a="A nested loop would, for each of the 26 letters (or each position), scan the whole word again: about n × 26 or n × n steps. A frequency array does it in **one pass**: the letter itself decides the **index** (`ch - 'a'`), so each character goes straight to its own counter in a single step. The total work is about n, which is O(n).")
)
Q["sbmanip"] = dict(
 mcq=[
  dict(q="Which line correctly reverses a String `s`?", o=["`s.reverse()`", "`new StringBuilder(s).reverse().toString()`", "`StringBuilder.reverse(s)`", "`s.toReverse()`"], a=1, e="`String` has no `reverse()`. Put the text into a `StringBuilder`, call `reverse()`, then `toString()`."),
  dict(q="What does `sb.append('a').append(3)` build when `sb` is empty?", o=["a3", "3a", "97", "a + 3"], a=0, e="It appends the character `a`, then the number 3 as text: `a3`. Chained calls work because each `append` returns the same builder."),
  dict(q="In the builder pattern for removing vowels, what do you append?", o=["Every character", "Only the characters you want to keep", "Only the vowels", "The index of each character"], a=1, e="Loop over the input and append **only the kept** characters. The builder ends up holding the cleaned text."),
  dict(q="How do you split a sentence into words?", o=["`s.split(\" \")`", "`s.cut(\" \")`", "`s.words()`", "`s.divide(' ')`"], a=0, e="`split(\" \")` returns a `String[]` with the pieces between spaces."),
  dict(q="Why prefer `StringBuilder` to `s = s + ch` inside a long loop?", o=["It prints faster", "It avoids creating a new String every round", "It needs less typing", "Strings cannot be added"], a=1, e="Strings are immutable: each `+` builds a new object. A builder changes one object in place."),
 ],
 pred=[
  dict(q="What is the output?", src="String s = \"a b c\";\nString[] w = s.split(\" \");\nStringBuilder sb = new StringBuilder();\nfor (int i = w.length - 1; i >= 0; i--)\n    sb.append(w[i]);\nSystem.out.println(sb);", o=["cba", "abc", "c b a", "a b c"], a=0, e="The words are appended from the last to the first without spaces: `c`, `b`, `a` → `cba`."),
  dict(q="What is the output?", src="String s = \"aabccc\";\nStringBuilder sb = new StringBuilder();\nint i = 0;\nwhile (i < s.length()) {\n    int j = i;\n    while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;\n    sb.append(s.charAt(i)).append(j - i);\n    i = j;\n}\nSystem.out.println(sb);", o=["a2b1c3", "a2bc3", "2a1b3c", "abc"], a=0, e="Runs: `aa` → `a2`, `b` → `b1`, `ccc` → `c3`."),
 ],
 code=[
  dict(t="Read a word. Print `Palindrome` if it reads the same backwards, otherwise `Not palindrome`. Use `StringBuilder`.", inp="madam", out="Palindrome", h="Compare the word with `new StringBuilder(s).reverse().toString()` using `equals`.", sol=SC + "String s = sc.next();\nString rev = new StringBuilder(s).reverse().toString();\nSystem.out.println(s.equals(rev) ? \"Palindrome\" : \"Not palindrome\");"),
  dict(t="Read a sentence. Print it with the **order of the words reversed**.", inp="I love Java", out="Java love I", h="`split(\" \")`, then append from the last word; add a space except after the last.", sol=SC + "String s = sc.nextLine();\nString[] w = s.split(\" \");\nStringBuilder sb = new StringBuilder();\nfor (int i = w.length - 1; i >= 0; i--) {\n    sb.append(w[i]);\n    if (i > 0)\n        sb.append(\" \");\n}\nSystem.out.println(sb);"),
 ],
 con=dict(q="Describe the **builder pattern** for String problems in three steps. Use the words **loop**, **append** and **toString**.", a="1. Create an empty `StringBuilder`. 2. **Loop** over the input String and decide for each character (or word) whether to keep it, change it or skip it; **append** the result. 3. When the loop ends, print the builder or call **toString** to get a normal String. Because the builder changes one object in place, this is fast even for long text.")
)
Q["window"] = dict(
 mcq=[
  dict(q="What is a sliding window?", o=["A GUI window", "A block of neighbouring items whose answer is updated as the block moves one step", "A sorting method", "A way of reading a file"], a=1, e="A window is a run of consecutive positions. Sliding means: add the item that enters and remove the item that leaves."),
  dict(q="In a fixed window of size k, when moving to position `i`, which item leaves the window?", o=["`a[i]`", "`a[i - k]`", "`a[i + k]`", "`a[0]`"], a=1, e="The window ending at `i` starts at `i - k + 1`, so the item that just left is `a[i - k]`."),
  dict(q="Total time of the sliding-window maximum-sum-of-k solution for n numbers?", o=["O(n × k)", "O(n)", "O(k)", "O(n²) always"], a=1, e="After computing the first window, each slide does a constant amount of work, so the total is **O(n)**."),
  dict(q="In the longest-substring-without-repeats problem, when do we move `left`?", o=["Every round", "When the new letter is already inside the window", "Never", "When the window is full"], a=1, e="A repeat breaks the rule, so we shrink the window from the left until the repeated letter is gone."),
  dict(q="Which step is easy to forget in the fixed-window loop?", o=["Computing the first window before the loop starts", "Declaring `int`", "Importing Scanner", "Printing a newline"], a=0, e="The sliding loop starts at `i = k`, so the first window (`0..k-1`) must be computed separately."),
 ],
 pred=[
  dict(q="What is the output?", src="int[] a = {1, 2, 3, 4, 5};\nint k = 3, sum = 0;\nfor (int i = 0; i < k; i++) sum += a[i];\nint best = sum;\nfor (int i = k; i < a.length; i++) {\n    sum += a[i] - a[i - k];\n    best = Math.max(best, sum);\n}\nSystem.out.println(best);", o=["12", "9", "15", "6"], a=0, e="Windows: 6, 9, 12. The maximum is **12**."),
  dict(q="What is the output?", src="String s = \"abca\";\nboolean[] seen = new boolean[26];\nint left = 0, best = 0;\nfor (int right = 0; right < s.length(); right++) {\n    while (seen[s.charAt(right) - 'a']) {\n        seen[s.charAt(left) - 'a'] = false;\n        left++;\n    }\n    seen[s.charAt(right) - 'a'] = true;\n    best = Math.max(best, right - left + 1);\n}\nSystem.out.println(best);", o=["3", "4", "2", "1"], a=0, e="`abc` is 3 long. When the second `a` arrives, `left` moves past the first `a`, and the window `bca` is again 3 long."),
 ],
 code=[
  dict(t="Read `n`, then `n` numbers, then `k`. Print the **maximum sum of k consecutive** numbers.", inp="6\n2 1 5 1 3 2\n3", out="9", h="First window, then `sum += a[i] - a[i - k]`.", sol=SC + "int n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nint k = sc.nextInt();\nint sum = 0;\nfor (int i = 0; i < k; i++)\n    sum += a[i];\nint best = sum;\nfor (int i = k; i < n; i++) {\n    sum += a[i] - a[i - k];\n    best = Math.max(best, sum);\n}\nSystem.out.println(best);"),
  dict(t="Read a lowercase word and `k`. Print the **largest number of vowels** in any block of `k` letters.", inp="abciiidef\n3", out="3", h="Count vowels in the first k letters; on each slide +1 for the new letter, −1 for the old one.", sol=SC + "String s = sc.next();\nint k = sc.nextInt();\nint cnt = 0;\nfor (int i = 0; i < k; i++)\n    if (\"aeiou\".indexOf(s.charAt(i)) >= 0)\n        cnt++;\nint best = cnt;\nfor (int i = k; i < s.length(); i++) {\n    if (\"aeiou\".indexOf(s.charAt(i)) >= 0)\n        cnt++;\n    if (\"aeiou\".indexOf(s.charAt(i - k)) >= 0)\n        cnt--;\n    best = Math.max(best, cnt);\n}\nSystem.out.println(best);"),
 ],
 con=dict(q="Explain why a sliding window beats checking every block from scratch. Use the words **add**, **remove** and **O(n)**.", a="Checking every block from scratch repeats work: neighbouring blocks share almost all their items, yet each block is summed again (n × k steps). A sliding window keeps the answer of the current block and, when the block moves one step, it only has to **add** the new item and **remove** the old one: two operations. The whole scan is therefore **O(n)**.")
)
Q["pick"] = dict(
 mcq=[
  dict(q="Problem: \"Which letter appears most often?\" Best tool?", o=["Frequency array", "Sliding window", "Two nested loops always", "StringBuilder.reverse()"], a=0, e="Counting how often things appear is the job of a frequency array."),
  dict(q="Problem: \"Remove every space from a sentence.\" Best tool?", o=["Frequency array", "StringBuilder: append every non-space character", "Sliding window", "Sorting"], a=1, e="Loop and append only what you keep: the builder pattern. (`replace(\" \", \"\")` also works.)"),
  dict(q="Problem: \"Largest sum of 4 numbers in a row.\" Best tool?", o=["Frequency array", "Character class", "Sliding window of size 4", "Binary search"], a=2, e="\"k in a row\" is the clue for a fixed sliding window."),
  dict(q="Problem: \"Are these two words made of the same letters?\" Best tool?", o=["Character.isLetter only", "Frequency array with +1 / −1", "Sliding window", "StringBuilder.insert"], a=1, e="Same letters with same counts is an anagram: compare counters."),
  dict(q="For text that may contain capitals, digits and symbols, a safe counter array size is…", o=["10", "26", "128", "5"], a=2, e="Size 128 covers all ASCII codes, so `cnt[ch]++` is always a valid index."),
 ],
 pred=[
  dict(q="What is the output?", src="String s = \"Java 9\";\nint letters = 0, digits = 0;\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (Character.isLetter(ch)) letters++;\n    else if (Character.isDigit(ch)) digits++;\n}\nSystem.out.println(letters + digits);", o=["5", "4", "6", "1"], a=0, e="4 letters + 1 digit = 5 (the space is neither)."),
  dict(q="What is the output?", src="String s = \"abcde\";\nint k = 2;\nint best = 0;\nfor (int i = 0; i + k <= s.length(); i++) {\n    int cnt = 0;\n    for (int j = i; j < i + k; j++)\n        if (\"aeiou\".indexOf(s.charAt(j)) >= 0) cnt++;\n    best = Math.max(best, cnt);\n}\nSystem.out.println(best);", o=["1", "2", "0", "3"], a=0, e="No two neighbouring letters are both vowels (`a b c d e`), so the best block has 1 vowel."),
 ],
 code=[
  dict(t="Read a word. Print how many **different letters** it contains.", inp="mississippi", out="4", h="Count into 26 cells, then count the cells above 0.", sol=SC + "String s = sc.next();\nint[] cnt = new int[26];\nfor (int i = 0; i < s.length(); i++)\n    cnt[s.charAt(i) - 'a']++;\nint distinct = 0;\nfor (int c : cnt)\n    if (c > 0)\n        distinct++;\nSystem.out.println(distinct);"),
  dict(t="Read a sentence. Print it with **all spaces removed** and the letters in **upper case**.", inp="learn java well", out="LEARNJAVAWELL", h="Builder pattern: append `Character.toUpperCase(ch)` only when `ch` is not a space.", sol=SC + "String s = sc.nextLine();\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < s.length(); i++) {\n    char ch = s.charAt(i);\n    if (ch != ' ')\n        sb.append(Character.toUpperCase(ch));\n}\nSystem.out.println(sb);"),
 ],
 con=dict(q="Pick the right tool for this problem and justify it: \"Find the longest block of letters with no repeated letter.\" Use the words **sliding window** and **seen**.", a="This is a **variable sliding window**. `right` extends the block one letter at a time; a boolean array **seen** remembers which letters are inside. When the new letter is already seen, `left` moves forward (marking letters unseen) until the repeat is gone. The longest `right - left + 1` is the answer. Each letter enters and leaves once, so it is O(n), instead of O(n²) for checking every substring.")
)
