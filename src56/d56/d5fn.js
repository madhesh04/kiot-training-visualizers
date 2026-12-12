/* ===== 1. Layout Lab ===== */
const TY={char:[1,1],short:[2,2],int:[4,4],float:[4,4],double:[8,8]};
const LAY=[
 {n:"Student {int, char[20], float}",f:[["int","roll"],["char[20]","name"],["float","marks"]]},
 {n:"Bad order {char, int, char}",f:[["char","a"],["int","b"],["char","c"]]},
 {n:"Good order {int, char, char}",f:[["int","b"],["char","a"],["char","c"]]},
 {n:"Sensor {char, double, char}",f:[["char","id"],["double","value"],["char","flag"]]},
 {n:"Small {char, char, short}",f:[["char","a"],["char","b"],["short","c"]]},
];
function layout(fields){
  let off=0,maxA=1; const rows=[];
  fields.forEach(([t,nm])=>{ const m=t.match(/^(\w+)\[(\d+)\]$/); const base=m?m[1]:t, cnt=m?+m[2]:1; const [sz,al]=TY[base];
    const pad=(al-off%al)%al; if(pad) rows.push({pad,at:off}); off+=pad; rows.push({t,nm,off,size:sz*cnt}); off+=sz*cnt; maxA=Math.max(maxA,al); });
  const tail=(maxA-off%maxA)%maxA; if(tail) rows.push({pad:tail,at:off}); off+=tail;
  return {rows,total:off};
}
LAY.forEach((L,i)=>$("#lyS").insertAdjacentHTML("beforeend",`<option value="${i}">${esc(L.n)}</option>`));
function lyUpdate(){
  const L=LAY[+$("#lyS").value], R=layout(L.f);
  setCode($("#lyCode"),"struct S {\n"+L.f.map(([t,n])=>{ const m=t.match(/^(\w+)\[(\d+)\]$/); return "    "+(m?m[1]+" "+n+"["+m[2]+"]":t+" "+n)+";"; }).join("\n")+"\n};");
  let b="",k=0,sum=0;
  R.rows.forEach(r=>{ if(r.pad){ for(let q=0;q<r.pad;q++) b+=`<div class="by pad"><small>${r.at+q}</small>pad</div>`; } else { for(let q=0;q<r.size;q++) b+=`<div class="by f${k%5}"><small>${r.off+q}</small>${q===0?esc(r.nm.slice(0,3)):"·"}</div>`; sum+=r.size; k++; } });
  $("#lyBytes").innerHTML=b;
  k=0; $("#lyLeg").innerHTML=R.rows.filter(r=>!r.pad).map(r=>`<span><i class="by f${k++%5}"></i>${esc(r.nm)} (${esc(r.t)})</span>`).join("")+`<span><i class="by pad"></i>padding</span>`;
  $("#lyTab").innerHTML=`<tr><th>member</th><th>type</th><th>offset</th><th>size</th></tr>`+R.rows.filter(r=>!r.pad).map(r=>`<tr><td>${esc(r.nm)}</td><td>${esc(r.t)}</td><td>${r.off}</td><td>${r.size}</td></tr>`).join("");
  const waste=R.total-sum;
  $("#lyFacts").innerHTML=fact("sum of members",sum+" bytes","what you might expect")+fact("sizeof",R.total+" bytes","what the compiler uses")+fact("padding",waste+" byte"+(waste===1?"":"s"),waste?"wasted":"none wasted");
  $("#lyNote").innerHTML=waste?`The compiler added <b>${waste}</b> padding byte${waste>1?"s":""} so that every member starts on a suitable address.`:`No padding needed: every member already starts on a multiple of its own size.`;
}
$("#lyS").onchange=lyUpdate; lyUpdate();

/* ===== 2. Nested Access Lab ===== */
const NS=[
 {p:"roll",off:0,size:4,val:"101",type:"int"},
 {p:"name",off:4,size:20,val:'"Asha"',type:"char[20]"},
 {p:"dob.day",off:24,size:4,val:"15",type:"int"},
 {p:"dob.month",off:28,size:4,val:"8",type:"int"},
 {p:"dob.year",off:32,size:4,val:"2005",type:"int"},
 {p:"marks",off:36,size:4,val:"87.5",type:"float"},
];
NS.forEach((m,i)=>$("#nsBtns").insertAdjacentHTML("beforeend",`<button class="btn sm" data-i="${i}">${esc(m.p)}</button>`));
function nsShow(i){
  const m=NS[i]; document.querySelectorAll("#nsBtns button").forEach((b,k)=>b.classList.toggle("on",k===i));
  $("#nsExpr").innerHTML=`<b>s1.${esc(m.p)}</b> = ${esc(m.val)} <span class="tag2">${esc(m.type)}</span>`;
  let h=""; for(let q=0;q<40;q++){ const inM=q>=m.off&&q<m.off+m.size; const mem=NS.findIndex(x=>q>=x.off&&q<x.off+x.size);
    if(q%4===0||q<24&&false){} h+=`<div class="by f${mem%5} ${inM?"hit":""}" style="${inM?"":"opacity:.45"}"><small>${q}</small>${inM&&q===m.off?"▶":"·"}</div>`; }
  $("#nsBytes").innerHTML=h;
  $("#nsFacts").innerHTML=fact("offset",m.off+" bytes","from the start of s1")+fact("size",m.size+" bytes",m.type)+fact("depth",m.p.split(".").length===2?"2 levels":"1 level",m.p.split(".").length===2?"dot, then dot":"one dot");
}
$("#nsBtns").onclick=e=>{ const b=e.target.closest("button"); if(b) nsShow(+b.dataset.i); }; nsShow(4);

/* ===== 3. Record Lab ===== */
const NAMES=["Asha","Ravi","Meena","Karthik","Divya"];
function tbl(m,o){ o=o||{};
  return `<table class="btab"><tr><th>i</th><th>roll</th><th>name</th><th>marks</th>${o.extra?`<th>${o.extra}</th>`:""}</tr>`+m.map((v,i)=>`<tr class="${o.cur===i?"cur":""} ${(o.hit||[]).includes(i)?"hit":""}"><td>${i}</td><td>${101+i}</td><td>${NAMES[i]}</td><td>${v}</td>${o.extra?`<td>${o.ex?o.ex[i]:""}</td>`:""}</tr>`).join("")+`</table>`; }
lab("ar",{
 top:{name:"Topper (largest marks)",def:["72 91 65 88"],code:"int best = 0;\nfor (int i = 1; i < n; i++)\n    if (s[i].marks > s[best].marks)\n        best = i;\nprintf(\"%s\", s[best].name);",steps(a){
   const m=parseNums(a,[72,91,65,88],5),S=[]; let best=0;
   S.push({label:"start",cap:`Take record 0 (<b>${NAMES[0]}</b>, ${m[0]}) as the best so far.`,hl:[0],view:h=>h.innerHTML=tbl(m,{hit:[0]}),vars:{best}});
   for(let i=1;i<m.length;i++){ const up=m[i]>m[best]; if(up)best=i;
     S.push({label:`i=${i}`,cap:`<code>s[${i}].marks</code> = ${m[i]} ${up?`&gt; old best: <b>${NAMES[i]}</b> is the new best.`:`is not bigger than ${m[best]}. Best stays <b>${NAMES[best]}</b>.`}`,hl:up?[1,2,3]:[1,2],view:h=>h.innerHTML=tbl(m,{cur:i,hit:[best]}),vars:{i,best}}); }
   S.push({label:"print",cap:`Topper: <b>${NAMES[best]}</b> with ${m[best]}.`,hl:[4],view:h=>h.innerHTML=tbl(m,{hit:[best]}),vars:{best}}); return S; }},
 avg:{name:"Total and average",def:["72 91 65 88"],code:"float sum = 0;\nfor (int i = 0; i < n; i++)\n    sum += s[i].marks;\nprintf(\"%.2f\", sum / n);",steps(a){
   const m=parseNums(a,[72,91,65,88],5),S=[]; let t=0;
   S.push({label:"start",cap:"<code>sum</code> starts at 0.",hl:[0],view:h=>h.innerHTML=tbl(m),vars:{sum:0}});
   m.forEach((v,i)=>{ t+=v; S.push({label:`i=${i}`,cap:`Add <code>s[${i}].marks</code> = ${v}. sum = <b>${t}</b>.`,hl:[1,2],view:h=>h.innerHTML=tbl(m,{cur:i,hit:range(0,i-1)}),vars:{i,sum:t}}); });
   S.push({label:"average",cap:`${t} / ${m.length} = <b>${(t/m.length).toFixed(2)}</b>.`,hl:[3],view:h=>h.innerHTML=tbl(m,{hit:range(0,m.length-1)}),vars:{sum:t,avg:(t/m.length).toFixed(2)}}); return S; }},
 pass:{name:"Pass / Fail (below 40)",def:["72 35 65 28"],code:"for (int i = 0; i < n; i++)\n    printf(\"%s: %s\\n\", s[i].name,\n           s[i].marks >= 40 ? \"Pass\" : \"Fail\");",steps(a){
   const m=parseNums(a,[72,35,65,28],5),S=[],ex=[]; let p=0;
   S.push({label:"start",cap:"Check each record against 40.",hl:[0],view:h=>h.innerHTML=tbl(m,{extra:"result",ex:[]}),vars:{}});
   m.forEach((v,i)=>{ const ok=v>=40; ex[i]=ok?"Pass":"Fail"; if(ok)p++; const e=ex.slice(); S.push({label:`i=${i}`,cap:`<b>${NAMES[i]}</b>: ${v} ${ok?"≥":"<"} 40 → <b>${ok?"Pass":"Fail"}</b>.`,hl:[0,1,2],view:h=>h.innerHTML=tbl(m,{cur:i,extra:"result",ex:e}),vars:{i,passed:p}}); });
   S.push({label:"done",cap:`${p} passed, ${m.length-p} failed.`,hl:[0],view:h=>h.innerHTML=tbl(m,{extra:"result",ex:ex.slice()}),vars:{passed:p}}); return S; }},
});

/* ===== 4. Copy or Original ===== */
const box=(t,v,cls,sub)=>`<div class="ppbox ${cls||""}"><small>${t}</small><b>${v}</b><span>${sub||""}</span></div>`;
lab("pp",{
 val:{name:"Pass by value (a copy)",b:true,def:["80","5"],code:"void bonus(struct Student s) {\n    s.marks += 5;\n}\n\nbonus(s1);\nprintf(\"%.0f\", s1.marks);",steps(a,b){
   const m=Math.trunc(+a||80), x=Math.trunc(+b||5), S=[];
   const v=(l,r)=>h=>h.innerHTML=`<div class="ppwrap">${box("main: s1.marks",l,l!==m?"chg":"")}${r||""}</div>`;
   S.push({label:"start",cap:`<code>s1.marks</code> is ${m}.`,hl:[4],view:v(m),vars:{"s1.marks":m}});
   S.push({label:"call",cap:"<code>bonus(s1)</code> makes a <b>copy</b> of the whole structure. The function works on its own <code>s</code>.",hl:[0,4],view:v(m,box("bonus: s.marks (copy)",m,"cp")),vars:{"s1.marks":m,"s.marks":m}});
   S.push({label:"s.marks += "+x,cap:`The <b>copy</b> becomes ${m+x}. The original is not touched.`,hl:[1],view:v(m,box("bonus: s.marks (copy)",m+x,"cp chg")),vars:{"s1.marks":m,"s.marks":m+x}});
   S.push({label:"return",cap:`The function ends and the copy is destroyed. <span class="warnline">s1.marks is still ${m}: the bonus is lost.</span>`,hl:[5],view:v(m,box("bonus: gone","–","gone")),vars:{"s1.marks":m}},
 ); return S; }},
 ptr:{name:"Pass a pointer (the original)",b:true,def:["80","5"],code:"void bonus(struct Student *p) {\n    p->marks += 5;\n}\n\nbonus(&s1);\nprintf(\"%.0f\", s1.marks);",steps(a,b){
   const m=Math.trunc(+a||80), x=Math.trunc(+b||5), S=[];
   const v=(l,r,c)=>h=>h.innerHTML=`<div class="ppwrap">${box("main: s1.marks",l,c||"")}${r||""}</div>`;
   S.push({label:"start",cap:`<code>s1.marks</code> is ${m}, stored at address 1000.`,hl:[4],view:v(m),vars:{"s1.marks":m}});
   S.push({label:"call",cap:"<code>bonus(&s1)</code> sends only the <b>address</b> (1000). No copy of the structure is made.",hl:[0,4],view:v(m,box("bonus: p","→ 1000","cp","points at s1")),vars:{"s1.marks":m,p:1000}});
   S.push({label:"p->marks += "+x,cap:`<code>p-&gt;marks</code> follows the arrow to <b>s1 itself</b> and adds ${x}.`,hl:[1],view:v(m+x,box("bonus: p","→ 1000","cp","points at s1"),"chg"),vars:{"s1.marks":m+x,p:1000}});
   S.push({label:"return",cap:`The pointer disappears, but the change stays: <b>s1.marks is ${m+x}</b>.`,hl:[5],view:v(m+x,"","chg"),vars:{"s1.marks":m+x}}); return S; }},
});

/* ===== 5. Union Lab ===== */
function unUpdate(){
  const mode=$("#unM").value, raw=$("#unV").value; const dv=new DataView(new ArrayBuffer(4));
  let code;
  if(mode==="i"){ const n=Math.trunc(+raw)||0; dv.setInt32(0,n,true); code=`union Data d;\nd.i = ${n};`; }
  else if(mode==="f"){ const f=+raw||0; dv.setFloat32(0,f,true); code=`union Data d;\nd.f = ${f};`; }
  else { const s=(raw||"ABCD").padEnd(4,"\0").slice(0,4); for(let k=0;k<4;k++) dv.setUint8(k,s.charCodeAt(k)&255); code=`union Data d;\nd.c[0]='${esc(s[0])}'; d.c[1]='${esc(s[1])}'; d.c[2]='${esc(s[2])}'; d.c[3]='${esc(s[3])}';`; }
  setCode($("#unCode"),code);
  $("#unBytes").innerHTML=[0,1,2,3].map(k=>`<div class="by f${k%5}"><small>byte ${k}</small>${hex2(dv.getUint8(k))}</div>`).join("");
  const asI=dv.getInt32(0,true), asF=dv.getFloat32(0,true), ch=[0,1,2,3].map(k=>{const c=dv.getUint8(k);return c>=32&&c<127?String.fromCharCode(c):"·";}).join("");
  const wr=(m)=>m===mode?"✔ written":"reinterpreted";
  $("#unFacts").innerHTML=fact("d.i (int)",asI,wr("i"))+fact("d.f (float)",Number.isFinite(asF)?(+asF.toPrecision(7)):String(asF),wr("f"))+fact("d.c (chars)",esc(ch),wr("c"))+fact("sizeof(d)","4 bytes","the largest member");
  $("#unNote").innerHTML=`All three rows read the <b>same four bytes</b>. Only the one you wrote is meaningful.`;
}
$("#unM").onchange=()=>{ $("#unV").value={i:"1078530011",f:"3.14159",c:"ABCD"}[$("#unM").value]; unUpdate(); };
$("#unV").oninput=unUpdate; unUpdate();

/* ===== 6. typedef + enum ===== */
const TD={
 a:{code:"struct Student {\n    int roll;\n    float marks;\n};\n\nstruct Student s1;        // must repeat 'struct'\nstruct Student list[50];",note:"Every declaration repeats the word <code>struct</code>."},
 b:{code:"typedef struct {\n    int roll;\n    float marks;\n} Student;\n\nStudent s1;               // short and clean\nStudent list[50];",note:"<code>typedef</code> made <code>Student</code> a type name of its own. Same structure, less typing."},
};
function tdShow(k){ setCode($("#tdCode"),TD[k].code); $("#tdNote").innerHTML=TD[k].note; $("#tdA").classList.toggle("on",k==="a"); $("#tdB").classList.toggle("on",k==="b"); }
$("#tdA").onclick=()=>tdShow("a"); $("#tdB").onclick=()=>tdShow("b"); tdShow("b");
const ENS=[
 {n:"Default numbering",code:"enum Day { MON, TUE, WED, THU, FRI };",v:[["MON",0],["TUE",1],["WED",2],["THU",3],["FRI",4]],note:"With no values, the first name is <b>0</b> and each next is one more."},
 {n:"Start from 1",code:"enum Day { MON = 1, TUE, WED, THU, FRI };",v:[["MON",1],["TUE",2],["WED",3],["THU",4],["FRI",5]],note:"Give the first a value and the rest <b>continue</b> from it."},
 {n:"Custom jumps",code:"enum Level { LOW = 10, MID, HIGH = 50, MAX };",v:[["LOW",10],["MID",11],["HIGH",50],["MAX",51]],note:"A new value restarts the counting: MID follows LOW, MAX follows HIGH."},
 {n:"Flags (powers of 2)",code:"enum Perm { READ = 1, WRITE = 2, EXEC = 4 };",v:[["READ",1],["WRITE",2],["EXEC",4]],note:"Powers of 2 let you combine them with <code>|</code>: <code>READ | WRITE</code> is 3."},
 {n:"Menu with switch",code:"enum Op { ADD = 1, SUB, MUL, DIV };\nswitch (op) {\ncase ADD: ...\ncase SUB: ...\n}",v:[["ADD",1],["SUB",2],["MUL",3],["DIV",4]],note:"The names double as the choices a user types: <code>1</code> to <code>4</code>."},
];
ENS.forEach((E,i)=>$("#enS").insertAdjacentHTML("beforeend",`<option value="${i}">${esc(E.n)}</option>`));
function enUpdate(){ const E=ENS[+$("#enS").value]; setCode($("#enCode"),E.code);
  $("#enTab").innerHTML=`<tr><th>name</th><th>value</th></tr>`+E.v.map(([n,x])=>`<tr><td>${n}</td><td>${x}</td></tr>`).join("");
  $("#enFacts").innerHTML=fact("names",E.v.length,"constants")+fact("sizeof(enum)","4 bytes","same as int")+fact("largest",Math.max(...E.v.map(x=>x[1])),"value");
  $("#enNote").innerHTML=E.note; }
$("#enS").onchange=enUpdate; enUpdate();
