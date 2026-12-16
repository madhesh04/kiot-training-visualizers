"""Verify quiz answers by running real Java, then emit the JS the engine expects (window.JV.quiz.<key>)."""
import json, re, jrun
norm = lambda s: re.sub(r"\s+", " ", s.strip())
def emit(Q, strict=True):
    out = ["(function(){var Q=window.JV.quiz;"]
    for key, b in Q.items():
        for p in b["pred"]:
            got = norm(jrun.run(p["src"]))
            want = norm(p["o"][p["a"]].replace("\\n", " "))
            assert got == want, f"[{key}] predict mismatch: java={got!r} option={want!r}\n{p['src']}"
        for c in b["code"]:
            if c.get("chk") is False: continue
            got = norm(jrun.run(c["sol"], c.get("inp", "") if c.get("lab") is None else ""))
            want = norm(c["out"])
            assert got == want, f"[{key}] code mismatch: java={got!r} expected={want!r}\n{c['sol']}"
        js = dict(mcq=b["mcq"], pred=[dict(q=p["q"], code=p["src"], o=p["o"], a=p["a"], e=p["e"]) for p in b["pred"]],
                  code=[{k: v for k, v in dict(t=c["t"], lab=c.get("lab"), inp=c.get("inp"), out=c["out"], h=c["h"], sol=c["sol"], why=c.get("why")).items() if v is not None} for c in b["code"]], con=b["con"])
        out.append("Q[%s]=%s;" % (json.dumps(key), json.dumps(js, ensure_ascii=False)))
    out.append("})();")
    return "\n".join(out)
