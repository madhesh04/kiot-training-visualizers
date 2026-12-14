# Body content for Day 7 FN (Java Day 1). Builds the <main> HTML.
import html
E = lambda s: html.escape(s, quote=False)

def code(src, plain=False):
    return '<pre class="code"%s>%s</pre>' % (' data-plain' if plain else '', E(src.strip("\n")))

def prog(title, src, lines, out, inp=None, label="Program"):
    """Program card: code + output side by side, then line-by-line table."""
    o = ['<h3><span class="lbl ex">%s</span> %s</h3>' % (label, title), '<div class="grid2 rv">', code(src), '<div>']
    if inp is not None:
        o.append('<div class="out jinp">%s</div>' % E(inp))
    o.append('<div class="out">%s</div></div></div>' % E(out))
    if lines:
        o.append('<details class="fold rv" open><summary>Line-by-line explanation</summary><div class="body"><div class="tbl-wrap"><table class="t lbl-t"><tr><th>Line</th><th>What it does</th></tr>')
        for ln, ex in lines:
            o.append('<tr><td class="mono">%s</td><td>%s</td></tr>' % (ln, ex))
        o.append('</table></div></div></details>')
    return "\n".join(o)

def syntax(src):
    return '<div class="rv"><div class="jhead">Syntax</div>%s</div>' % code(src, True)

def table(head, rows, cls="t"):
    o = ['<div class="tbl-wrap rv"><table class="%s"><tr>%s</tr>' % (cls, "".join("<th>%s</th>" % h for h in head))]
    for r in rows:
        o.append("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r))
    o.append("</table></div>")
    return "\n".join(o)

def mistakes(rows):
    return '<h3><span class="lbl ex">Common mistakes</span> Spot these before they cost you marks</h3>' + table(["Mistake", "What happens", "Fix"], rows)

def real(title, text):
    return '<div class="analogy rv"><span class="ico">🌍</span><div><b>Real world: %s</b> %s</div></div>' % (title, text)

def demo(name, title, lbl="Visualizer"):
    return '<h3><span class="lbl anim">%s</span> %s</h3>\n<div class="stage rv" data-demo="%s"></div>' % (lbl, title, name)

def predict(q, opts, ans, why, src=None):
    return ('<div class="predict rv" data-answer="%s"><div class="q">%s</div>%s<div class="opts">%s</div><div class="why">%s</div></div>'
            % (E(ans), q, code(src, True) if src else "", "".join("<button>%s</button>" % E(o) for o in opts), why))

def kc(key):
    return '<div class="rv" data-kc="%s"></div>' % key

def defs(items):
    return '<div class="defcard rv"><div class="dh"><span>📘 Definition</span></div><dl class="defs">%s</dl></div>' % "".join("<dt>%s</dt><dd>%s</dd>" % x for x in items)

def section(id_, num, title, lead, body):
    return '<section class="topic" id="%s">\n  <h2><span class="num">%02d</span> %s</h2>\n  <p class="lead">%s</p>\n%s\n</section>\n' % (id_, num, title, lead, "\n".join(body))

S = []

# ---------------------------------------------------------------- 0 planner
S.append(section("plan", 1, "Learning planner", "Today you switch from C to Java. Six topics, each with an animated visualizer and a knowledge check. Tick a topic when you finish its check; the bar at the top tracks the whole session.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>How to use each topic</b>Read the idea and the definition, run the visualizer step by step (▶ Play, ⏸ Pause, ◀ Previous, Next Step ▶, ⏮ Reset), predict the output, then take the knowledge check.</div>'
  '<div class="callout ok"><b>You already know C</b>Most Day 1 Java syntax (types, operators, if, loops) looks like C. Watch the <b>"Java vs C"</b> notes: those are the places where your C habits will trip you.</div></div>',
]))

# ---------------------------------------------------------------- 1 intro
S.append(section("intro", 2, "Introduction to Java", "Java is a <b>high-level, object-oriented, platform-independent</b> language. You write the program once, the compiler turns it into <b>bytecode</b>, and any computer with a <b>JVM</b> runs that same bytecode.", [
  defs([("Java", "A general-purpose, class-based, object-oriented programming language created at Sun Microsystems (James Gosling, 1995), now owned by Oracle."),
        ("Bytecode", "The instruction set inside a <code>.class</code> file. It is not tied to Windows, Linux or a CPU; the JVM understands it."),
        ("JVM (Java Virtual Machine)", "The program that loads, checks and runs bytecode, turning it into machine code for the computer it is on."),
        ("Platform independent", "<b>Write once, run anywhere</b>: the same <code>.class</code> file runs on every operating system that has a JVM.")]),
  '<h3><span class="lbl concept">Features</span> Why Java is so widely used</h3>',
  table(["Feature", "Meaning", "Example"], [
    ["<b>Simple</b>", "C-like syntax without pointers, header files or manual <code>free()</code>.", "No <code>*p</code>, no <code>malloc</code>"],
    ["<b>Object-oriented</b>", "Programs are built from classes and objects.", "<code>class Student { ... }</code>"],
    ["<b>Platform independent</b>", "Bytecode runs on any JVM.", "Compile on Windows, run on Linux"],
    ["<b>Secure</b>", "Bytecode verifier, no pointer arithmetic, sandboxing.", "Cannot read memory outside an array"],
    ["<b>Robust</b>", "Strong type checking, exceptions, garbage collection.", "Array index checked at run time"],
    ["<b>Multithreaded</b>", "Several tasks run at the same time inside one program.", "Download while the UI keeps responding"],
    ["<b>High performance</b>", "The JIT compiler turns hot bytecode into native code.", "Long-running servers get faster"],
    ["<b>Portable &amp; distributed</b>", "Fixed type sizes and built-in networking.", "<code>int</code> is always 4 bytes"],
  ]),
  '<h3><span class="lbl real">Applications</span> Where Java runs today</h3>',
  table(["Area", "Examples"], [
    ["Mobile", "Android apps (Java and Kotlin, both on JVM-style bytecode)"],
    ["Enterprise &amp; banking", "Net banking, railway and airline booking back ends, insurance systems"],
    ["Web servers", "Spring Boot services, online shopping back ends"],
    ["Smart cards (ECE angle)", "<b>Java Card</b> runs inside SIM cards, bank chip cards and ID cards"],
    ["Embedded &amp; IoT", "Set-top boxes, smart meters, industrial gateways"],
    ["Big data &amp; tools", "Hadoop, Kafka; developer tools such as the Arduino IDE (1.x) and IntelliJ IDEA"],
  ]),
  '<h3><span class="lbl concept">JDK · JRE · JVM</span> Three boxes, one inside the other</h3>',
  table(["", "JDK", "JRE", "JVM"], [
    ["Full form", "Java Development Kit", "Java Runtime Environment", "Java Virtual Machine"],
    ["Contains", "JRE + tools (<code>javac</code>, <code>jar</code>, <code>javadoc</code>, debugger)", "JVM + core class libraries (<code>java.lang</code>, <code>java.util</code>, ...)", "Class loader, bytecode verifier, interpreter, JIT, garbage collector"],
    ["Purpose", "<b>Develop</b>: write, compile, debug", "<b>Run</b> Java programs", "<b>Execute</b> bytecode on this machine"],
    ["Who needs it", "Programmers (you)", "Users who only run apps", "Part of every JRE"],
    ["Platform dependent?", "Yes (one download per OS)", "Yes", "Yes. The <b>bytecode</b> is what is independent."],
  ]),
  '<p class="note">Since Java 11 the official installers ship the JDK only; it already contains everything the JRE has. Today you install the JDK (for example JDK 21 or 25).</p>',
  demo("jdk", "Click each layer to see what it contains", "Explorer"),
  '<h3><span class="lbl tech">Structure</span> The parts of a Java program</h3>',
  prog("Hello.java", '''
// File name must be Hello.java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, KIOT!");
    }
}''', [
    ("1", "A comment. The compiler ignores everything after <code>//</code> on the line."),
    ("2", "<code>public class Hello</code>: every Java program lives inside a class. A <code>public</code> class must be saved in a file with <b>the same name</b>: <code>Hello.java</code>."),
    ("3", "<code>main</code> is where execution starts. <code>public</code>: the JVM can call it. <code>static</code>: it runs without creating an object. <code>void</code>: it returns nothing. <code>String[] args</code>: command-line arguments."),
    ("4", "<code>System.out.println</code> prints the text and then moves to a new line. Every statement ends with <code>;</code>."),
    ("5–6", "Close <code>main</code>, then close the class. Braces must pair up."),
  ], "Hello, KIOT!"),
  demo("anatomy", "Walk through each token of Hello.java"),
  '<div class="tbl-wrap rv"><table class="t"><tr><th>C</th><th>Java</th></tr>'
  '<tr><td><code>#include &lt;stdio.h&gt;</code></td><td><code>import java.util.Scanner;</code> (only when needed; <code>java.lang</code> is automatic)</td></tr>'
  '<tr><td><code>int main() { ... return 0; }</code></td><td><code>public static void main(String[] args) { ... }</code> inside a class</td></tr>'
  '<tr><td><code>printf("%d\\n", x);</code></td><td><code>System.out.println(x);</code> or <code>System.out.printf("%d%n", x);</code></td></tr>'
  '<tr><td><code>scanf("%d", &amp;x);</code></td><td><code>x = sc.nextInt();</code></td></tr>'
  '<tr><td>Compiler makes an <code>.exe</code> for one OS</td><td>Compiler makes <code>.class</code> bytecode for any JVM</td></tr></table></div>',
  '<h3><span class="lbl tech">Compile and run</span> From Hello.java to output</h3>',
  code('''
javac Hello.java      # compile: creates Hello.class (bytecode)
java Hello            # run: starts the JVM and loads Hello.class (no .class extension)''', True),
  demo("howjava", "Follow the program from source code to output (try the syntax-error path)"),
  demo("bytecode", "Peek inside Hello.class: how the JVM adds two numbers"),
  real("a payment terminal", "The same bytecode for a card-payment app is loaded onto terminals from different makers. Each terminal has its own JVM, so the bank compiles once and ships everywhere."),
  mistakes([
    ["File <code>Hello.java</code> holds <code>public class Welcome</code>", "Compile error: class Welcome is public, should be declared in a file named Welcome.java", "Match the file name and class name exactly (case matters)."],
    ["<code>system.out.println</code>", "Compile error: package system does not exist", "<code>System</code> starts with a capital S."],
    ["Missing <code>;</code>", "Compile error: <code>';' expected</code>", "End every statement with a semicolon."],
    ["<code>java Hello.class</code>", "Error: could not find or load main class Hello.class", "Run with the class name: <code>java Hello</code>."],
    ["<code>main</code> written as <code>Main</code> or <code>String args</code>", "Compiles, but the JVM cannot find the entry point", "Use <code>public static void main(String[] args)</code>."],
  ]),
  predict("Which file does <code>javac</code> produce from <code>Hello.java</code>?", ["Hello.exe", "Hello.class", "Hello.obj", "Hello.jar"], "Hello.class", "The compiler writes bytecode to <code>Hello.class</code>; the JVM runs it."),
  kc("intro"),
]))

# ---------------------------------------------------------------- 2 types
S.append(section("types", 3, "Data types, variables, casting and Scanner", "A <b>variable</b> is a named box in memory. Its <b>data type</b> fixes how big the box is and what can go in it. Java checks types strictly: putting a bigger value into a smaller box needs an explicit <b>cast</b>.", [
  defs([("Variable", "A named memory location whose value can change. Declare it with a type: <code>int marks = 85;</code>"),
        ("Data type", "Says the kind of value (whole number, decimal, character, true/false) and the size of the box."),
        ("Type casting", "Converting a value from one type to another: automatic (<b>widening</b>) or with <code>(type)</code> (<b>narrowing</b>)."),
        ("Scanner", "A class in <code>java.util</code> that reads input from the keyboard (<code>System.in</code>).")]),
  syntax("type name = value;        // declare and initialise\ntype a, b, c;            // several of the same type\nfinal type NAME = value; // constant: cannot change"),
  '<h3><span class="lbl concept">Naming rules</span> Valid identifiers</h3>',
  table(["Rule", "Valid", "Invalid"], [
    ["Start with a letter, <code>_</code> or <code>$</code>", "<code>total</code>, <code>_count</code>", "<code>2ndMark</code>"],
    ["Letters, digits, <code>_</code>, <code>$</code> only", "<code>mark2</code>", "<code>my-mark</code>, <code>my mark</code>"],
    ["Not a keyword", "<code>klass</code>", "<code>class</code>, <code>int</code>"],
    ["Case-sensitive", "<code>age</code> and <code>Age</code> are different", ""],
    ["Convention: camelCase for variables, PascalCase for classes", "<code>studentName</code>, <code>Student</code>", "(legal but poor: <code>Student_name</code>)"],
  ]),
  demo("names", "Type a name and check whether Java accepts it", "Checker"),
  '<h3><span class="lbl concept">Primitive types</span> The eight built-in types</h3>',
  table(["Type", "Size", "Range", "Default (field)", "Example"], [
    ["<code>byte</code>", "1 byte", "−128 to 127", "0", "<code>byte age = 20;</code>"],
    ["<code>short</code>", "2 bytes", "−32,768 to 32,767", "0", "<code>short year = 2026;</code>"],
    ["<code>int</code>", "4 bytes", "−2,147,483,648 to 2,147,483,647", "0", "<code>int marks = 450;</code>"],
    ["<code>long</code>", "8 bytes", "about ±9.2 × 10¹⁸", "0L", "<code>long phone = 9876543210L;</code>"],
    ["<code>float</code>", "4 bytes", "about ±3.4 × 10³⁸, ~7 digits", "0.0f", "<code>float temp = 36.6f;</code>"],
    ["<code>double</code>", "8 bytes", "about ±1.7 × 10³⁰⁸, ~15 digits", "0.0", "<code>double pi = 3.14159;</code>"],
    ["<code>char</code>", "2 bytes", "0 to 65,535 (Unicode)", "'\\u0000'", "<code>char grade = 'A';</code>"],
    ["<code>boolean</code>", "JVM-defined", "<code>true</code> or <code>false</code>", "false", "<code>boolean pass = true;</code>"],
  ]),
  '<div class="callout warn rv"><b>Java vs C</b>Sizes are fixed on every machine (an <code>int</code> is always 4 bytes). <code>char</code> is 2 bytes (Unicode, so Tamil letters fit). <code>boolean</code> is its own type: <code>if (1)</code> does not compile.</div>',
  '<h3><span class="lbl concept">Default values</span> Fields get defaults, local variables do not</h3>',
  table(["Where declared", "Default value?", "Example"], [
    ["Field (inside a class, outside methods)", "Yes: 0, 0.0, false, '\\u0000', null", "<code>class A { int x; }</code> → x is 0"],
    ["Local (inside a method)", "<b>No</b>. Using it before assigning is a compile error", "<code>int x; System.out.println(x);</code> → variable x might not have been initialized"],
  ]),
  '<h3><span class="lbl concept">Primitive vs non-primitive</span></h3>',
  table(["Primitive", "Non-primitive (reference)"], [
    ["8 fixed types: byte, short, int, long, float, double, char, boolean", "Classes, arrays, interfaces: <code>String</code>, <code>int[]</code>, <code>Scanner</code>"],
    ["Holds the value itself", "Holds the <b>address</b> of an object on the heap"],
    ["Fixed size", "Size depends on the object"],
    ["Never <code>null</code>", "Can be <code>null</code> (no object)"],
    ["Lower-case names", "Class names start with a capital letter"],
  ]),
  demo("memory", "Watch variables appear in memory, including a String on the heap"),
  '<h3><span class="lbl tech">Type casting</span> Widening and narrowing</h3>',
  '<div class="out rv mono" style="min-height:0">byte → short → int → long → float → double      (char → int)\n────────────── widening: automatic, safe ──────────────▶\n◀────────────── narrowing: needs (type), may lose data ─</div>',
  table(["", "Widening (implicit)", "Narrowing (explicit)"], [
    ["Direction", "Small type → bigger type", "Big type → smaller type"],
    ["Written as", "<code>double d = 10;</code>", "<code>int i = (int) 9.99;</code>"],
    ["Who does it", "Java, automatically", "You, with a cast"],
    ["Data loss", "None (int/long → float may round)", "Possible: decimals cut, high bits dropped"],
    ["Example result", "<code>d</code> = 10.0", "<code>i</code> = 9 (truncated, not rounded)"],
  ]),
  prog("Casting in action", '''
public class CastDemo {
    public static void main(String[] args) {
        int marks = 87;
        double avg = marks;          // widening
        double price = 99.75;
        int rupees = (int) price;    // narrowing
        int big = 300;
        byte small = (byte) big;     // overflow wrap
        char c = 'A';
        int code = c;                // char to int
        System.out.println(avg + " " + rupees + " " + small + " " + code);
    }
}''', [
    ("4", "<code>int</code> → <code>double</code> is widening: automatic. <code>avg</code> becomes 87.0."),
    ("6", "<code>(int)</code> cuts the decimal part: 99.75 → 99. It does not round."),
    ("8", "300 does not fit in a byte (max 127). Only the low 8 bits are kept: 300 − 256 = <b>44</b>."),
    ("10", "A <code>char</code> is stored as a number: <code>'A'</code> is 65."),
  ], "87.0 99 44 65"),
  demo("cast", "Cast any value to any type and see the bits"),
  '<h3><span class="lbl tech">Scanner</span> Reading input from the keyboard</h3>',
  syntax("import java.util.Scanner;                 // at the top of the file\nScanner sc = new Scanner(System.in);      // create once\nint n = sc.nextInt();                     // read an int"),
  table(["Method", "Reads", "Example input"], [
    ["<code>nextInt()</code>", "int", "<code>25</code>"],
    ["<code>nextLong()</code>", "long", "<code>9876543210</code>"],
    ["<code>nextFloat()</code>", "float", "<code>36.6</code>"],
    ["<code>nextDouble()</code>", "double", "<code>3.14159</code>"],
    ["<code>nextBoolean()</code>", "boolean", "<code>true</code>"],
    ["<code>next()</code>", "one word (stops at space)", "<code>Asha</code>"],
    ["<code>nextLine()</code>", "the rest of the line, with spaces", "<code>Asha Raj</code>"],
    ["<code>next().charAt(0)</code>", "one character (there is no <code>nextChar()</code>)", "<code>A</code>"],
  ]),
  prog("Read details and print them", '''
import java.util.Scanner;

public class ReadDemo {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter age: ");
        int age = sc.nextInt();
        sc.nextLine();                    // eat the leftover Enter
        System.out.print("Enter name: ");
        String name = sc.nextLine();
        System.out.println(name + " is " + age);
        sc.close();
    }
}''', [
    ("1", "Bring the <code>Scanner</code> class in from the <code>java.util</code> package."),
    ("5", "Create one Scanner connected to the keyboard."),
    ("7", "<code>nextInt()</code> reads 21 but leaves the Enter key (<code>\\n</code>) in the buffer."),
    ("8", "This extra <code>nextLine()</code> consumes that leftover Enter. Without it, the name would be read as an empty line."),
    ("10", "Now <code>nextLine()</code> reads the full name with its space."),
    ("12", "Close the Scanner when finished (good habit)."),
  ], "Enter age: 21\nEnter name: Asha Raj\nAsha Raj is 21", label="Program · I/O"),
  demo("scanner", "See the keyboard buffer and the nextInt + nextLine trap"),
  real("a sensor reading", "A temperature sensor gives 36.67 °C (<code>double</code>). The display shows whole degrees, so the code casts it: <code>(int) reading</code> → 36. Knowing it truncates (not rounds) avoids a wrong alarm at 37.9."),
  mistakes([
    ["<code>float f = 3.14;</code>", "Compile error: possible lossy conversion from double to float", "Write <code>3.14f</code>."],
    ["<code>long l = 9876543210;</code>", "Compile error: integer number too large", "Add <code>L</code>: <code>9876543210L</code>."],
    ["<code>int x; System.out.println(x);</code> inside main", "Compile error: variable x might not have been initialized", "Give local variables a value first."],
    ["<code>nextInt()</code> then <code>nextLine()</code>", "The name comes back empty", "Add one <code>sc.nextLine();</code> after <code>nextInt()</code>."],
    ["Typing <code>abc</code> for <code>nextInt()</code>", "Run-time <code>InputMismatchException</code>", "Enter a number (later: check with <code>hasNextInt()</code>)."],
  ]),
  predict("What does <code>System.out.println((int) 7.9);</code> print?", ["8", "7", "7.9", "Compile error"], "7", "Narrowing to <code>int</code> drops the decimal part. It never rounds."),
  kc("types"),
]))

# ---------------------------------------------------------------- 3 operators
S.append(section("ops", 4, "Operators", "An <b>operator</b> is a symbol that works on values (operands) to produce a result. Java's operators are almost the same as C's, with two big differences: logical operators work only on <code>boolean</code>, and <code>+</code> also joins Strings.", [
  defs([("Operator", "A symbol that performs an operation: <code>+</code>, <code>&gt;</code>, <code>&amp;&amp;</code>."),
        ("Operand", "The value an operator works on. In <code>a + b</code>, a and b are operands."),
        ("Expression", "Operands and operators that produce one value: <code>a * b + 2</code>."),
        ("Precedence", "Which operator is applied first when several appear together.")]),
  table(["Category", "Operators", "Example", "Result (a = 10, b = 3)"], [
    ["Arithmetic", "<code>+ - * / %</code>", "<code>a / b</code>, <code>a % b</code>", "3, 1"],
    ["Relational", "<code>== != &gt; &lt; &gt;= &lt;=</code>", "<code>a &gt; b</code>", "true"],
    ["Logical", "<code>&amp;&amp; || !</code>", "<code>a &gt; 5 &amp;&amp; b &gt; 5</code>", "false"],
    ["Assignment", "<code>= += -= *= /= %=</code>", "<code>a += b</code>", "a becomes 13"],
    ["Unary", "<code>+ - ++ -- !</code>", "<code>-a</code>, <code>a++</code>", "−10, 10 (then a = 11)"],
    ["Bitwise", "<code>&amp; | ^ ~ &lt;&lt; &gt;&gt; &gt;&gt;&gt;</code>", "<code>a &amp; b</code>", "2"],
    ["Ternary", "<code>? :</code>", "<code>a &gt; b ? a : b</code>", "10"],
    ["String concatenation", "<code>+</code> with a String", "<code>\"a=\" + a</code>", "\"a=10\""],
  ]),
  demo("arith", "Arithmetic: integer division and remainder"),
  demo("rel", "Relational: every comparison gives true or false"),
  '<h3><span class="lbl concept">Logical operators</span> Truth tables</h3>',
  '<div class="grid3 rv">' +
  table(["A", "B", "A &amp;&amp; B"], [["T", "T", "<b>T</b>"], ["T", "F", "F"], ["F", "T", "F"], ["F", "F", "F"]]) +
  table(["A", "B", "A || B"], [["T", "T", "<b>T</b>"], ["T", "F", "<b>T</b>"], ["F", "T", "<b>T</b>"], ["F", "F", "F"]]) +
  table(["A", "!A", "A ^ B (B = T)"], [["T", "F", "F"], ["F", "T", "<b>T</b>"]]) + '</div>',
  demo("truth", "Toggle A and B and watch the truth table"),
  demo("shortc", "Short-circuit: when is the right side skipped?"),
  '<h3><span class="lbl concept">Increment and decrement</span></h3>',
  table(["Form", "Name", "Effect", "<code>int a = 5; int x = ...;</code>"], [
    ["<code>++a</code>", "pre-increment", "add 1, then use", "x = 6, a = 6"],
    ["<code>a++</code>", "post-increment", "use, then add 1", "x = 5, a = 6"],
    ["<code>--a</code>", "pre-decrement", "subtract 1, then use", "x = 4, a = 4"],
    ["<code>a--</code>", "post-decrement", "use, then subtract 1", "x = 5, a = 4"],
  ]),
  demo("incdec", "Pre vs post, step by step (and the a = a++ trap)"),
  demo("bits", "Bitwise operators on the actual bits"),
  demo("ternary", "Ternary operator as a tiny if-else"),
  '<h3><span class="lbl concept">Precedence and associativity</span> Highest first</h3>',
  table(["Level", "Operators", "Associativity"], [
    ["1", "<code>()</code> <code>[]</code> <code>.</code>", "left → right"],
    ["2", "<code>++ -- + - ! ~</code> (unary), <code>(type)</code>", "<b>right → left</b>"],
    ["3", "<code>* / %</code>", "left → right"],
    ["4", "<code>+ -</code>", "left → right"],
    ["5", "<code>&lt;&lt; &gt;&gt; &gt;&gt;&gt;</code>", "left → right"],
    ["6", "<code>&lt; &lt;= &gt; &gt;=</code> <code>instanceof</code>", "left → right"],
    ["7", "<code>== !=</code>", "left → right"],
    ["8–10", "<code>&amp;</code>, then <code>^</code>, then <code>|</code>", "left → right"],
    ["11–12", "<code>&amp;&amp;</code>, then <code>||</code>", "left → right"],
    ["13", "<code>? :</code>", "<b>right → left</b>"],
    ["14", "<code>= += -= *= /= %=</code> ...", "<b>right → left</b>"],
  ]),
  demo("expr", "Evaluate any expression one operator at a time"),
  prog("String + number: order matters", '''
public class PlusDemo {
    public static void main(String[] args) {
        int x = 5, y = 6;
        System.out.println("Sum: " + x + y);
        System.out.println("Sum: " + (x + y));
        System.out.println(x + y + " is the sum");
    }
}''', [
    ("4", "Left to right: <code>\"Sum: \" + 5</code> → <code>\"Sum: 5\"</code> (a String), then <code>+ 6</code> joins again → <code>Sum: 56</code>."),
    ("5", "Brackets first: <code>5 + 6 = 11</code>, then joined → <code>Sum: 11</code>."),
    ("6", "Starts with two numbers: <code>5 + 6 = 11</code>, then the String joins → <code>11 is the sum</code>."),
  ], "Sum: 56\nSum: 11\n11 is the sum"),
  real("billing at a shop", "<code>total = price * qty - discount</code> must multiply before subtracting, and a GST check <code>amount &gt; 0 &amp;&amp; amount / qty &gt;= 1</code> relies on <code>&amp;&amp;</code> skipping the division when qty might be 0."),
  mistakes([
    ["<code>if (a = 5)</code>", "Compile error: int cannot be converted to boolean", "Use <code>==</code> to compare."],
    ["<code>double avg = (a + b) / 2;</code> with ints", "Integer division: 7 / 2 gives 3, then 3.0", "Divide by <code>2.0</code>."],
    ["<code>\"Total: \" + a + b</code>", "Digits are joined: \"Total: 56\"", "Use brackets: <code>(a + b)</code>."],
    ["<code>if (x &gt; 0 &amp; 10 / x &gt; 1)</code>", "<code>&amp;</code> evaluates both sides: division by zero when x is 0", "Use <code>&amp;&amp;</code> to short-circuit."],
    ["<code>a = a++;</code>", "a does not change", "Write <code>a++;</code> alone."],
  ]),
  predict("What is <code>10 + 6 / 4 * 2 % 3</code>?", ["12", "11", "13", "10"], "12", "6 / 4 = 1, 1 * 2 = 2, 2 % 3 = 2, then 10 + 2 = 12."),
  kc("ops"),
]))

# ---------------------------------------------------------------- 4 decisions
S.append(section("decide", 5, "Decision making", "<b>Decision-making statements</b> choose which statements run based on a <code>boolean</code> condition. Java gives you <code>if</code>, <code>if-else</code>, the <code>else-if</code> ladder, nested <code>if</code> and <code>switch</code>.", [
  defs([("Condition", "An expression that evaluates to <code>true</code> or <code>false</code>. In Java it <b>must</b> be boolean."),
        ("Branch", "A block of statements that runs only when its condition decides so."),
        ("Fall-through", "In a <code>switch</code>, running on into the next case because there was no <code>break</code>.")]),
  '<h3><span class="lbl tech">1 · if</span> Run a block only when the condition is true</h3>',
  syntax("if (condition) {\n    // runs only when condition is true\n}"),
  prog("Voting eligibility", '''
int age = 20;
if (age >= 18) {
    System.out.println("Eligible to vote");
}
System.out.println("Done");''', [("2", "The condition is checked. 20 &gt;= 18 is true."), ("3", "Runs because the condition is true."), ("5", "Always runs: it is outside the if.")], "Eligible to vote\nDone"),
  demo("ifs", "if: change the age and trace the flowchart"),
  '<h3><span class="lbl tech">2 · if-else</span> Exactly one of two blocks runs</h3>',
  syntax("if (condition) {\n    // true part\n} else {\n    // false part\n}"),
  demo("ifelse", "if-else: one branch or the other, never both"),
  '<h3><span class="lbl tech">3 · else-if ladder</span> Several conditions, first true wins</h3>',
  syntax("if (c1) { ... }\nelse if (c2) { ... }\nelse if (c3) { ... }\nelse { ... }       // none was true"),
  prog("Grade calculator", '''
import java.util.Scanner;

public class Grade {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int marks = sc.nextInt();
        if (marks >= 90)      System.out.println("Grade A");
        else if (marks >= 75) System.out.println("Grade B");
        else if (marks >= 60) System.out.println("Grade C");
        else                  System.out.println("Grade F");
    }
}''', [
    ("6", "Read the marks (here 72)."),
    ("7", "72 &gt;= 90 is false, go on."),
    ("8", "72 &gt;= 75 is false, go on."),
    ("9", "72 &gt;= 60 is true: print Grade C. The rest is skipped."),
    ("10", "<code>else</code> runs only if no condition above was true."),
  ], "Grade C", inp="72"),
  demo("ladder", "Else-if ladder: test the borders 90, 89, 60, 59"),
  '<h3><span class="lbl tech">4 · Nested if</span> An if inside another if</h3>',
  syntax("if (outer) {\n    if (inner) { ... } else { ... }\n} else { ... }"),
  demo("nested", "ATM check: card first, then PIN"),
  '<h3><span class="lbl tech">5 · switch</span> Match one value against fixed cases</h3>',
  syntax("switch (expression) {\n    case value1: statements; break;\n    case value2: statements; break;\n    default:     statements;\n}"),
  prog("Day name", '''
int day = 2;
switch (day) {
    case 1: System.out.println("Monday");    break;
    case 2: System.out.println("Tuesday");   break;
    case 3: System.out.println("Wednesday"); break;
    default: System.out.println("Invalid");
}''', [("2", "The value of <code>day</code> (2) is compared with each case label."), ("4", "Match: print Tuesday, then <code>break</code> jumps out of the switch."), ("6", "<code>default</code> runs only when no case matches.")], "Tuesday"),
  demo("switchd", "switch: switch the break statements off to see fall-through"),
  '<div class="callout rv"><b>Allowed switch types</b><code>byte</code>, <code>short</code>, <code>char</code>, <code>int</code> (and their wrappers), <code>String</code> and <code>enum</code>. Not <code>long</code>, <code>float</code>, <code>double</code> or <code>boolean</code>. Case labels must be constants and must not repeat.</div>',
  table(["", "if / else-if", "switch"], [
    ["Tests", "Any boolean condition, ranges, several variables", "One value against fixed constants"],
    ["Example", "<code>marks &gt;= 75</code>", "<code>case 1:</code>, <code>case \"ADD\":</code>"],
    ["Readability with many options", "Gets long", "Clean, like a menu"],
    ["Danger", "Wrong order of conditions", "Forgetting <code>break</code> (fall-through)"],
  ]),
  real("an electricity bill", "Slab tariffs (0–100 units, 101–200, 201–500, above 500) are a perfect else-if ladder: one slab applies. A menu on a ticket machine (1 Book, 2 Cancel, 3 Status) is a switch."),
  mistakes([
    ["<code>if (marks &gt;= 60) ... else if (marks &gt;= 90)</code>", "90 is caught by the first test: A is never printed", "Order ranges from the highest down."],
    ["<code>if (x &gt; 0);</code>", "The <code>;</code> ends the if; the block always runs", "No semicolon after the condition."],
    ["No braces with two statements", "Only the first statement is inside the if", "Always use <code>{ }</code>."],
    ["Missing <code>break</code> in switch", "Execution falls through into the next case", "End each case with <code>break</code> (unless you want fall-through)."],
    ["Comparing Strings with <code>==</code>", "Compares addresses, not text: may be false", "Use <code>s.equals(\"yes\")</code>."],
  ]),
  predict("<code>int x = 15;</code> With <code>if (x &gt; 10) A; else if (x &gt; 5) B; else C;</code> which runs?", ["A", "B", "A and B", "C"], "A", "The ladder stops at the first true condition. 15 &gt; 10 is true, so only A runs."),
  kc("decide"),
]))

# ---------------------------------------------------------------- 5 loops
S.append(section("loops", 6, "Looping statements", "A <b>loop</b> repeats a block while a condition is true. Every loop has four parts: <b>initialisation</b>, <b>condition</b>, <b>body</b> and <b>update</b>. Forget the update and the loop never ends.", [
  defs([("Iteration", "One run of the loop body."),
        ("Entry-controlled loop", "Checks the condition <b>before</b> the body: <code>for</code>, <code>while</code>. May run zero times."),
        ("Exit-controlled loop", "Checks the condition <b>after</b> the body: <code>do-while</code>. Runs at least once."),
        ("Infinite loop", "A loop whose condition never becomes false.")]),
  table(["", "for", "while", "do-while"], [
    ["Syntax", "<code>for (init; cond; update) { }</code>", "<code>while (cond) { }</code>", "<code>do { } while (cond);</code>"],
    ["Condition checked", "Before each iteration", "Before each iteration", "<b>After</b> each iteration"],
    ["Minimum runs", "0", "0", "<b>1</b>"],
    ["Best when", "Number of repetitions is known", "Repeat until something changes", "Body must run at least once (menus)"],
    ["Semicolon at end?", "No", "No", "<b>Yes</b>, after <code>while (cond)</code>"],
  ]),
  '<h3><span class="lbl tech">1 · for loop</span></h3>',
  syntax("for (initialisation; condition; update) {\n    // body\n}"),
  prog("Sum of 1 to n", '''
int n = 5, sum = 0;
for (int i = 1; i <= n; i++) {
    sum += i;
}
System.out.println("Sum = " + sum);''', [("2", "Init <code>i = 1</code> (once). Check <code>i &lt;= 5</code>. After each body run, <code>i++</code>."), ("3", "Add the current i: 1, 3, 6, 10, 15."), ("5", "When i becomes 6 the condition fails; print the total.")], "Sum = 15"),
  demo("loopFor", "for loop: watch INIT → CHECK → BODY → UPDATE"),
  '<h3><span class="lbl tech">2 · while loop</span></h3>',
  syntax("initialisation;\nwhile (condition) {\n    // body\n    update;\n}"),
  demo("loopWhile", "while loop: set start i above n to see zero iterations"),
  '<h3><span class="lbl tech">3 · do-while loop</span></h3>',
  syntax("do {\n    // body\n} while (condition);"),
  demo("loopDo", "do-while: the body runs before the first check"),
  '<h3><span class="lbl tech">4 · break and continue</span></h3>',
  table(["Statement", "Effect", "Typical use"], [
    ["<code>break</code>", "Leaves the loop immediately", "Stop searching once found; exit a menu"],
    ["<code>continue</code>", "Skips the rest of this iteration, goes to the next", "Skip invalid or unwanted values"],
  ]),
  demo("brk", "break vs continue on the same loop"),
  '<h3><span class="lbl tech">5 · Nested loops</span> A loop inside a loop</h3>',
  prog("Right triangle", '''
int n = 4;
for (int i = 1; i <= n; i++) {        // rows
    for (int j = 1; j <= i; j++) {    // columns
        System.out.print("*");
    }
    System.out.println();
}''', [("2", "Outer loop: one iteration per row."), ("3", "Inner loop: row i prints i stars."), ("4", "<code>print</code> keeps the stars on the same line."), ("6", "<code>println()</code> ends the row.")], "*\n**\n***\n****"),
  demo("nestloop", "Nested loops: pick a pattern and watch rows and columns"),
  real("a traffic signal controller", "The controller runs <code>while (true)</code>: green, amber, red, again and again. Inside, a <code>for</code> loop counts down the seconds; a <code>break</code> fires when an ambulance override is pressed."),
  mistakes([
    ["<code>for (int i = 1; i &lt;= 5; i--)</code>", "i moves away from the limit: infinite loop", "Update towards the condition becoming false."],
    ["<code>while (i &lt; 5)</code> with no <code>i++</code>", "Infinite loop", "Update the loop variable inside the body."],
    ["<code>for (...);</code>", "The empty <code>;</code> is the body; your block runs once after", "No semicolon after the for header."],
    ["<code>i &lt; n</code> vs <code>i &lt;= n</code>", "Off-by-one: one too few or too many iterations", "Dry-run the first and last values."],
    ["Missing <code>;</code> after do-while", "Compile error", "<code>} while (cond);</code>"],
  ]),
  predict("How many stars does this print? <code>for (int i = 0; i &lt; 10; i += 3) System.out.print(\"*\");</code>", ["3", "4", "10", "Infinite"], "4", "i takes 0, 3, 6, 9. At 12 the test fails: 4 stars."),
  kc("loops"),
]))

# ---------------------------------------------------------------- 6 methods
S.append(section("methods", 7, "Methods", "A <b>method</b> is a named block of code that does one job. You <b>declare</b> it once and <b>call</b> it as often as you need. Methods remove repetition and make programs easy to read, test and fix. (C calls them functions.)", [
  defs([("Method", "A block of statements with a name, optional parameters and a return type, defined inside a class."),
        ("Parameter vs argument", "Parameters are the variables in the declaration (<code>int a</code>). Arguments are the actual values in the call (<code>add(3, 4)</code>)."),
        ("Return type", "The type of value the method sends back. <code>void</code> means nothing is returned."),
        ("Method overloading", "Several methods with the <b>same name</b> but <b>different parameter lists</b> in one class.")]),
  syntax("modifier static returnType methodName(type p1, type p2) {\n    // body\n    return value;          // omitted when returnType is void\n}"),
  table(["Part", "Example", "Meaning"], [
    ["Access modifier", "<code>public</code>, <code>private</code>", "Who may call it"],
    ["<code>static</code>", "<code>static</code>", "Belongs to the class; call without an object"],
    ["Return type", "<code>int</code>, <code>void</code>", "What comes back"],
    ["Name", "<code>add</code>", "camelCase verb"],
    ["Parameter list", "<code>(int a, int b)</code>", "Inputs with their types"],
    ["Body", "<code>{ return a + b; }</code>", "The work"],
  ]),
  '<h3><span class="lbl concept">Types of methods</span> By parameters and return value</h3>',
  table(["Type", "Example", "Call"], [
    ["No parameters, no return", "<code>static void greet() { System.out.println(\"Hi\"); }</code>", "<code>greet();</code>"],
    ["Parameters, no return", "<code>static void show(int x) { System.out.println(x); }</code>", "<code>show(5);</code>"],
    ["No parameters, returns", "<code>static int dice() { return 6; }</code>", "<code>int d = dice();</code>"],
    ["Parameters and return", "<code>static int add(int a, int b) { return a + b; }</code>", "<code>int s = add(3, 4);</code>"],
    ["Built-in (library)", "<code>Math.sqrt(16)</code>, <code>Math.max(a, b)</code>", "already written for you"],
  ]),
  demo("methodflow", "Declare, call, execute, return: follow the control flow"),
  prog("Methods working together", '''
public class Calc {
    static int square(int n) {
        return n * n;
    }
    static int sumOfSquares(int a, int b) {
        return square(a) + square(b);
    }
    public static void main(String[] args) {
        int r = sumOfSquares(3, 4);
        System.out.println(r);
    }
}''', [("2–4", "<code>square</code> takes one int and returns its square."), ("5–7", "<code>sumOfSquares</code> calls <code>square</code> twice: one method can call another."), ("9", "<code>main</code> calls <code>sumOfSquares(3, 4)</code> → 9 + 16 = 25."), ("10", "Print the returned value.")], "25"),
  demo("callstack", "The call stack: frames pushed on each call and popped on return"),
  demo("passval", "Pass by value: the method only gets a copy"),
  '<h3><span class="lbl concept">Method overloading</span> Same name, different parameters</h3>',
  table(["Rule", "Valid overload?", "Example"], [
    ["Different <b>number</b> of parameters", "Yes", "<code>add(int, int)</code> and <code>add(int, int, int)</code>"],
    ["Different <b>types</b> of parameters", "Yes", "<code>add(int, int)</code> and <code>add(double, double)</code>"],
    ["Different <b>order</b> of types", "Yes", "<code>f(int, double)</code> and <code>f(double, int)</code>"],
    ["Only the return type differs", "<b>No</b>: compile error", "<code>int f(int)</code> and <code>double f(int)</code>"],
    ["Only parameter names differ", "<b>No</b>: same signature", "<code>f(int a)</code> and <code>f(int b)</code>"],
  ]),
  demo("overload", "How the compiler picks an overload: exact match, then widening"),
  '<h3><span class="lbl concept">static vs non-static</span></h3>',
  table(["", "static method", "non-static (instance) method"], [
    ["Belongs to", "The class", "Each object"],
    ["Call with", "<code>ClassName.method()</code> (or just <code>method()</code> in the same class)", "<code>object.method()</code>"],
    ["Object needed?", "No", "Yes: <code>new ClassName()</code> first"],
    ["Can use instance variables directly?", "No", "Yes"],
    ["Example", "<code>Math.sqrt(25)</code>, <code>main</code>", "<code>s.show()</code>, <code>name.length()</code>"],
  ]),
  demo("staticd", "static vs instance: and the error when you mix them"),
  real("a microcontroller library", "Sensor libraries expose methods like <code>readTemperature()</code> and <code>setLed(int pin, boolean on)</code>. You call them without knowing the register-level detail inside: that is exactly what a method gives you."),
  mistakes([
    ["Method declared inside <code>main</code>", "Compile error: illegal start of expression", "Declare methods inside the class, outside other methods."],
    ["Non-void method with no <code>return</code> on some path", "Compile error: missing return statement", "Return a value on every path."],
    ["Calling an instance method from <code>static main</code> directly", "non-static method cannot be referenced from a static context", "Create an object, or make the method static."],
    ["Overloads differing only in return type", "Compile error: method already defined", "Change the parameter list."],
    ["Expecting a method to change the caller's int", "The caller's variable is unchanged", "Return the new value and assign it."],
  ]),
  predict("Which call matches <code>static double area(double r)</code> when <code>area(int l, int b)</code> also exists?", ["area(5)", "area(5, 2)", "area(5.0, 2.0)", "area()"], "area(5)", "One argument: only <code>area(double)</code> has one parameter, and 5 widens from int to double."),
  kc("methods"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 07 · Forenoon · 9:00 AM – 12:15 PM · Java Day 1</div>
  <h1>Java Programming — <span class="g">Fundamentals, Control Flow &amp; Methods</span></h1>
  <p>From C to Java in one session. See how a <b>.java</b> file becomes <b>bytecode</b> and runs on the <b>JVM</b>, store values in typed variables, read input with <b>Scanner</b>, combine values with operators, choose paths with <b>if</b> and <b>switch</b>, repeat with <b>loops</b> and organise code into <b>methods</b>. Every topic has a step-by-step visualizer and a knowledge check.</p>
  <div class="chips"><span class="chip">JDK · JRE · JVM</span><span class="chip">bytecode</span><span class="chip">data types</span><span class="chip">casting</span><span class="chip">Scanner</span><span class="chip">operators</span><span class="chip">if · switch</span><span class="chip">for · while · do-while</span><span class="chip">methods · overloading</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("intro", "Introduction to Java"), ("types", "Data types, variables & Scanner"), ("ops", "Operators"), ("decide", "Decision making"), ("loops", "Looping statements"), ("methods", "Methods")]
