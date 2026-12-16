/* ===== Day 8 shared helpers (array cells, memory picture, input stream) ===== */
(function () {
  "use strict";
  const JV = window.JV, esc = JV.esc;
  const H = (JV.h8 = {});
  H.vr = (n, v, t, s) => ({ n, t: t || "int", v: String(v), s });
  H.nums = (s, lo, hi, def) => {
    let a = (String(s).match(/-?\d+/g) || []).slice(0, hi).map((x) => Math.max(-99, Math.min(999, parseInt(x, 10))));
    return a.length < lo ? def.slice() : a;
  };
  /* cells: vals array, o = {cur,hit,chg,bad,dim:[idx], ptr:{idx:"i, j"}} */
  H.arr = (vals, o) => {
    o = o || {}; const L = o.lab || null; const S = (k) => new Set(o[k] || []), cur = S("cur"), hit = S("hit"), chg = S("chg"), bad = S("bad"), dim = S("dim"), p = o.ptr || {};
    return '<div class="arr' + (o.sm ? " sm" : "") + '">' + vals.map((v, i) => `<div class="ac${cur.has(i) ? " cur" : ""}${hit.has(i) ? " hit" : ""}${chg.has(i) ? " chg" : ""}${bad.has(i) ? " bad" : ""}${dim.has(i) ? " dim" : ""}"><span class="p">${p[i] || ""}</span><em>${v === null || v === undefined ? "·" : esc(v)}</em><small>${L ? esc(L[i]) : "[" + i + "]"}</small></div>`).join("") + "</div>";
  };
  H.row = (label, html) => `<div class="arow"><b>${label}</b>${html}</div>`;
  /* memory picture: refs [{n,v,on}], objs [{id,t,html,dead,nul}] */
  H.mem = (refs, objs, empty) =>
    `<div class="mem8"><div><div class="jhead">Stack (variables)</div>${refs.map((r) => `<div class="sref${r.on ? " on" : ""}"><b>${esc(r.n)}</b><em>${esc(r.v)}</em></div>`).join("")}</div><div><div class="jhead">Heap (objects)</div>${objs.map((o) => `<div class="hobj${o.dead ? " dead" : ""}${o.nul ? " nul" : ""}"><small>${esc(o.t)}${o.id ? " @" + o.id : ""}${o.dead ? " · garbage" : ""}</small>${o.html}</div>`).join("") || `<p class="muted">${empty || "Nothing created yet."}</p>`}</div></div>`;
  /* input stream: tokens, next index to read */
  H.strm = (tokens, next) => '<div class="jhead">Keyboard input (what the user typed)</div><div class="stream">' + tokens.map((t, i) => `<i class="${i < next ? "used" : i === next ? "now" : ""}">${esc(t)}</i>`).join("") + "</div>";
  H.exc = (msg) => `<div class="excbox">${esc(msg)}</div>`;
  H.fix = (arr) => arr.map((x) => x);
})();
