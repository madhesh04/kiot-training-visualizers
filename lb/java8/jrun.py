"""Run Java snippets for real at build time so every printed output on the page is verified."""
import subprocess, hashlib, os, tempfile, re
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify", ".cache"); os.makedirs(CACHE, exist_ok=True)
def wrap(src):
    if re.search(r"\bclass\s+\w+", src): return src
    body = src.strip("\n")
    methods = ""
    m = re.search(r"^(static .*)$", body, re.S | re.M)
    if m and re.match(r"\s*static\b", body):  # snippet that starts with static methods
        idx = body.find("// main:")
        if idx >= 0: methods, body = body[:idx], body[idx + 8:]
    return "import java.util.*;\npublic class Main {\n" + methods + "\n  public static void main(String[] args) {\n" + body + "\n  }\n}\n"
def run(src, stdin=""):
    full = wrap(src); h = hashlib.md5((full + "\0" + stdin).encode()).hexdigest(); f = os.path.join(CACHE, h + ".out")
    if os.path.exists(f): return open(f, encoding="utf8").read()
    d = tempfile.mkdtemp(); p = os.path.join(d, "Main.java"); open(p, "w").write(full)
    if len(re.findall(r"^(?:(?:public|abstract|final)\s+)*(?:class|interface|enum)\s+\w+", full, re.M)) > 1:  # several top-level classes: compile, then run Main
        c = subprocess.run(["javac", "-d", d, p], capture_output=True, text=True, timeout=60)
        if c.returncode != 0: raise SystemExit("JAVAC FAILED:\n" + full + "\n" + c.stderr)
        r = subprocess.run(["java", "-cp", d, "Main"], input=stdin, capture_output=True, text=True, timeout=60)
    else:
        r = subprocess.run(["java", "-Xshare:auto", p], input=stdin, capture_output=True, text=True, timeout=60)
    if r.returncode != 0: raise SystemExit("JAVA FAILED:\n" + full + "\n" + r.stderr)
    out = r.stdout.rstrip("\n"); open(f, "w", encoding="utf8").write(out); return out
