# Logic Building: specification

Last topic of **every** page (FN and AN, every day). Purpose: teach students *how to build logic*, not only what syntax does, with a few reusable patterns per day and graded practice.

## Structure (fixed, 4 parts)
1. **Six-step method** (same on every page): read the problem → write input and output → solve one example by hand → spot the pattern → write the steps in words → code, then dry-run with edge cases. Followed by a **worked example** table (one row per step) specific to the page.
2. **Pattern cards**: one card per pattern (name + when to use it). Clicking a card loads it into the lab.
3. **Pattern Lab**: pattern selector, editable input (one or two), code with line highlight, step player, cells, variables and output.
4. **Problem ladder**: 6 problems, easy to hard (L1–L6). Each has a pattern tag, 3 hints (pattern → approach → lab pointer) and a collapsed trainer key. Practice only: separate from class problems and not assessed.

## Patterns per page
| Page | Patterns |
|---|---|
| Day 1 FN | swap, order of evaluation, input → process → output |
| Day 1 AN | order of evaluation, test with `%`, extract digits, swap |
| Day 2 FN | else-if ladder, leap year (compound condition), compare and keep, `switch` |
| Day 2 AN | counter + accumulator, flag + break (prime), extract digits, nested loops, Fibonacci |
| Day 3 FN | accumulate, champion, linear search, reverse (two indices), frequency array, count with a condition |
| Day 3 AN | recursion (factorial, sum), change caller's variables, `static`, accumulate |
| Day 4 FN | walk to `\0`, vowel count, palindrome, word flag, change each character, reverse string |
| Day 4 AN | walk with a pointer, reverse with two pointers, swap by pointer, malloc / use / free |
| Day 7 FN (Java) | input → process → output (Scanner), swap, order of evaluation, else-if ladder, leap year, `switch`, counter + accumulator, flag + break (prime), nested loops |

## Problem ladders
- Day 1 FN: print details · swap · C to F · circle area (const PI) · simple interest · seconds to h:m:s
- Day 1 AN: even/odd · last digit and rest · sum of 3 digits · divisible by 3 and 5 · predict an expression · swap without a third variable
- Day 2 FN: sign · grade · leap year · largest of three · calculator · triangle validity
- Day 2 AN: sum 1..n · multiplication table · factorial · prime · reverse a number · pyramid
- Day 3 FN: sum and average · largest and smallest · linear search · reverse · count even/odd · frequency
- Day 3 AN: square/cube · isEven · swap with pointers · recursive factorial · sum of array · call counter
- Day 4 FN: count a character · remove spaces · anagram · title case · count letters/digits/spaces · first non-repeating
- Day 4 AN: pointer to largest · min/max via pointers · reversed dynamic copy · word count with `char *` · own strlen/strcpy/strcmp · realloc growth
- Day 7 FN (Java): four operations with Scanner · swap two ways · grade with Invalid guard · switch menu calculator · `isPrime()` method + primes to 50 · number pyramid with `printRow()`

## Implementation
- Source: `lb/logic.css`, `lb/logic.js` (pattern library `P`, standalone engine), `lb/add_logic.py` (per-page data and insertion).
- A pattern is `{n, use, in, in2?, code[], make(x,y) → steps}`; each step is `{label, cap, hl[], cells, o{cur,hit,dim,cmp,tags,labs}, vars, out}`.
- `add_logic.py <day>/<fn|an>` is idempotent: it strips any earlier block (`LB:BEGIN/END` markers), appends the section as the last topic, adds the TOC link and injects the CSS and JS.
- Java pages: `lb/java/build_day07.py` reuses this engine; it swaps the C I/O lines in `logic.js` for `Scanner` / `System.out` line-for-line and adds `D["07/fn"]` at build time.
- Adding a new day: build the page, add its entry to `D` in `add_logic.py` (patterns, lead, worked example, 6 problems), run the script, test.

## Acceptance checks
- Every pattern in `LB_KEYS` runs to its last step with no JS error.
- No horizontal overflow at 390 px; works in light and dark.
- TOC shows the new topic with the right number; Next/Previous navigation unchanged.
