import sys, os, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java"))
import content as C
import jrun
E = C.E
code, table, syntax, mistakes, real, demo, defs, kc, section = C.code, C.table, C.syntax, C.mistakes, C.real, C.demo, C.defs, C.kc, C.section
def jprog(title, src, lines, stdin=None, label="Program"):
    out = jrun.run(src, stdin or "")
    return C.prog(title, src, lines, out, inp=stdin, label=label)
def jpredict(q, src, opts, ans, why):
    got = jrun.run(src).strip(); want = opts[ans].strip()
    assert got == want, f"predict mismatch {got!r} vs {want!r}\n{src}"
    return C.predict(q, opts, opts[ans], why, src)
import re as _re
def md(t): return _re.sub(r"`([^`]+)`", lambda m: '<code>%s</code>' % m.group(1), t)
def ladder(items):
    o = ['<div class="ladder">']
    for i, (t, pat, hints, src, stdin) in enumerate(items, 1):
        out = jrun.run(src, stdin or "")
        o.append('<details class="fold rv"><summary><b>%d. %s</b> <span class="pbadge">%s</span></summary><div class="body">' % (i, md(t), pat))
        o.append('<div class="grid2"><div><div class="jhead">Sample</div>%s<div class="out">%s</div></div><div><div class="jhead">Hints</div><ol>%s</ol></div></div>' % ('<div class="out jinp">%s</div>' % E(stdin) if stdin else "", E(out), "".join("<li>%s</li>" % md(h) for h in hints)))
        o.append('<details class="fold"><summary>Show solution</summary><div class="body">%s</div></details></div></details>' % code(src))
    o.append("</div>")
    return "\n".join(o)
