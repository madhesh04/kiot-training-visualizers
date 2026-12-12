const esc = KIOT.esc;
const NUL = "\u0000";
function setCode(pre, code){ pre.textContent = code; KIOT.highlight(pre); pre.classList.add("nums"); }
const range = (a,b)=>{ const r=[]; for(let k=a;k<=b;k++) r.push(k); return r; };
function freshHost(id){ const old=document.getElementById(id), h=document.createElement("div"); h.id=id; old.replaceWith(h); return h; }
function tiles(host, vars){
  host.innerHTML = Object.entries(vars||{}).map(([k,v])=>`<span><b>${esc(k)}</b><em>${esc(String(v))}</em></span>`).join("");
}
/* generic memory strip for numbers: vals[], opts {base,size,name,cur,hit,dim,oob,sorted,cmp,tags,w,lab} */
function strip(host, vals, o){
  o = o || {}; const nm = o.name || "a";
  host.className = "mem";
  host.innerHTML = vals.map((v,i)=>{
    const c=["mc"];
    if(o.cur===i) c.push("cur");
    if((o.hit||[]).includes(i)) c.push("hit");
    if((o.dim||[]).includes(i)) c.push("dim");
    if((o.oob||[]).includes(i)) c.push("oob");
    if((o.sorted||[]).includes(i)) c.push("sorted");
    if((o.cmp||[]).includes(i)) c.push("cmp2");
    if(v==null) c.push("empty");
    const ad = o.base!=null ? `<div class="ad">${o.base+i*(o.size||4)}</div>` : "";
    const tg = o.tags ? `<div class="tg">${o.tags[i]||""}</div>` : "";
    const lab = o.lab ? o.lab(i) : `${nm}[${i}]`;
    const st = o.w ? ` style="min-width:${o.w}px"` : "";
    return `<div class="${c.join(" ")}"${st}>${tg}<div class="ix">${lab}</div><div class="bx">${v==null?"??":esc(String(v))}</div>${ad}</div>`;
  }).join("");
}
/* character strip: arr of 1-char strings; NUL = terminator, "\n" = newline, null = garbage */
function chars(host, arr, o){
  o = o || {}; const nm = o.name || "s";
  host.className = "mem";
  if(!arr || !arr.length){ host.innerHTML=""; return; }
  host.innerHTML = arr.map((v,i)=>{
    const c=["mc","ch"];
    if(o.cur===i) c.push("cur");
    if((o.hit||[]).includes(i)) c.push("hit");
    if((o.dim||[]).includes(i)) c.push("dim");
    if((o.oob||[]).includes(i)) c.push("oob");
    if((o.cmp||[]).includes(i)) c.push("cmp2");
    if(v===NUL) c.push("nul");
    if(v==="\n") c.push("nl");
    if(v==null) c.push("empty");
    const shown = v==null ? "??" : v===NUL ? "\\0" : v==="\n" ? "\\n" : v===" " ? "␣" : esc(v);
    const ad = o.ascii ? `<div class="ad">${v==null?"?":v.charCodeAt(0)}</div>` : (o.base!=null ? `<div class="ad">${o.base+i}</div>` : "");
    const tg = o.tags ? `<div class="tg">${o.tags[i]||""}</div>` : `<div class="tg"></div>`;
    const lab = o.lab ? o.lab(i) : `${nm}[${i}]`;
    return `<div class="${c.join(" ")}" style="min-width:${o.w||50}px">${tg}<div class="ix">${lab}</div><div class="bx">${shown}</div>${ad}</div>`;
  }).join("");
}
/* string -> array of chars + terminator (+ extra padding of terminators or garbage) */
function s2a(s, total, pad){
  const a = s.split("").concat([NUL]);
  while(total && a.length<total) a.push(pad===undefined ? NUL : pad);
  return a;
}
/* ---- Day 5/6 shared helpers ---- */
const parseNums = (s,def,max)=>{ const a=(s||"").split(/[\s,;]+/).filter(Boolean).map(Number).filter(Number.isFinite).map(Math.trunc).slice(0,max||10); return a.length?a:def.slice(); };
const hex2 = n => (n&255).toString(16).padStart(2,"0").toUpperCase();
const fact = (k,v,s)=>`<div class="fact"><small>${k}</small><b>${v}</b><span>${s||""}</span></div>`;
/* vertical bars for sorting / searching: o {cur,cmp,sorted,hit,dim,lo,hi,mid,tags:{i:'text'}} */
function bars(host, arr, o){
  o=o||{}; host.className="bars";
  const mx=Math.max(...arr.map(Math.abs),1);
  host.innerHTML=arr.map((v,i)=>{
    const c=["bar"];
    if(o.cur===i)c.push("cur"); if((o.cmp||[]).includes(i))c.push("cmp"); if((o.sorted||[]).includes(i))c.push("sorted");
    if((o.hit||[]).includes(i))c.push("hit"); if((o.dim||[]).includes(i))c.push("dim");
    const tg=(o.tags&&o.tags[i])||"";
    return `<div class="${c.join(" ")}"><div class="bt">${tg}</div><div class="bv">${v}</div><i style="height:${Math.max(6,Math.abs(v)/mx*100)}%"></i><div class="bi">${i}</div></div>`;
  }).join("");
}
/* generic step lab: ops {key:{name,def:[a,b],code,steps(a,b)->[{label,cap,hl,view(host),vars}],auto}}; elements #pSel #pA #pB #pPlayer #pCode #pView #pVars */
function lab(p, ops, cfg){
  cfg=cfg||{}; const sel=$("#"+p+"Sel"), A=$("#"+p+"A"), B=$("#"+p+"B"), Bw=$("#"+p+"Bw");
  Object.entries(ops).forEach(([k,O])=>sel.insertAdjacentHTML("beforeend",`<option value="${k}">${esc(O.name)}</option>`));
  function build(){
    const O=ops[sel.value]; setCode($("#"+p+"Code"),O.code);
    const S=O.steps(A.value, B?B.value:"");
    KIOT.player(freshHost(p+"Player"),{code:$("#"+p+"Code"),steps:S,auto:O.auto||1300,render(i,s){
      if(s.view) s.view($("#"+p+"View")); const v2=$("#"+p+"View2"); if(v2){ if(s.view2) s.view2(v2); else v2.innerHTML=""; }
      tiles($("#"+p+"Vars"),s.vars||{});
    }});
  }
  function change(){ const O=ops[sel.value]; A.value=O.def[0]; if(B){ B.value=O.def[1]||""; Bw.style.display=O.b?"":"none"; if(O.bl&&$("#"+p+"Bl")) $("#"+p+"Bl").textContent=O.bl; } if($("#"+p+"Al")) $("#"+p+"Al").textContent=O.al||"input"; build(); }
  sel.onchange=change; A.oninput=build; if(B) B.oninput=build; change();
  return {build};
}
