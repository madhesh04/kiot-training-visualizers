const unesc = s => String(s).replace(/\\n/g,"\n").replace(/\\t/g,"\t");
const vch = c => c==="\n"?"↵":c===" "?"␣":c==="\t"?"⇥":c;
function cellsRow(str, o){ o=o||{};
  if(!str.length) return `<div class="note">(empty)</div>`;
  return `<div class="bytes">`+[...str].map((c,i)=>`<div class="by ${o.cur===i?"cur":""} ${(o.hit||[]).includes(i)?"hit":""} ${c==="\n"?"f2":"f1"}" style="min-width:30px"><small>${i}</small>${esc(vch(c))}</div>`).join("")+`</div>`;
}
/* ===== Mode Lab ===== */
function mdUpdate(){
  const m=$("#mdS").value, ex=$("#mdE").checked, old="Hello KIOT\n";
  const rd=m.includes("r")||m.includes("+"), wr=m!=="r";
  let after, ok=true, start="start", st;
  if(m[0]==="r"){ if(!ex){ ok=false; } after=old; }
  else if(m[0]==="w"){ after=""; }
  else { after=ex?old:""; }
  const pos = m[0]==="a" ? (m==="a+"?"start (reads), end (writes)":"end") : "start";
  setCode($("#mdCode"),`FILE *fp = fopen("notes.txt", "${m}");\nif (fp == NULL) { perror("fopen"); return 1; }`);
  $("#mdBytes").innerHTML="";
  if(!ok){ $("#mdBytes").innerHTML=`<div class="note warnline">No file was opened: fopen returned NULL.</div>`; }
  else $("#mdBytes").innerHTML=cellsRow(after);
  const lost = ex && m[0]==="w";
  $("#mdFacts").innerHTML=fact("fopen returns",ok?"a FILE *":"NULL",ok?"success":"file not found")+fact("can read",ok&&(m[0]==="r"||m.includes("+"))?"yes":"no","")+fact("can write",ok&&wr?"yes":"no","")+fact("position",ok?pos:"n/a","")+fact("old data",ok?(lost?"ERASED":(ex?"kept":"none")):"n/a",lost?"truncated on open":"");
  $("#mdNote").innerHTML = !ok ? `<span class="warnline">"${m}" never creates a file. Always check for NULL.</span>`
    : lost ? `<span class="warnline">Mode "${m}" emptied the file the moment it opened. "Hello KIOT" is gone.</span>`
    : m[0]==="a" ? `Old data stays; every write goes to the <b>end</b>, even if you move the position with <code>fseek</code>.`
    : m[0]==="r" ? `Opens at the start with the data intact.` : `Opened with data intact.`;
}
$("#mdS").onchange=mdUpdate; $("#mdE").onchange=mdUpdate; mdUpdate();

/* ===== Hands-on File Lab (virtual disk) ===== */
const DISK0=()=>({"notes.txt":"Hello KIOT\nC is fun\n","nums.txt":"10 20 30\n"});
let disk=DISK0(), H=null, ret="", decl=new Set(), body=[], flushNote="";
const OPS={
 fopen:{a:["file name","mode"],d:["notes.txt","r"]}, fclose:{a:[],d:[]}, fprintf:{a:["text"],d:["Hello\\n"]}, fputs:{a:["text"],d:["World\\n"]},
 fputc:{a:["character"],d:["A"]}, fgets:{a:["size"],d:["20"]}, fgetc:{a:[],d:[]}, fscanf:{a:["format"],d:["%d"]},
 fseek:{a:["offset","from"],d:["0","SEEK_SET"]}, ftell:{a:[],d:[]}, rewind:{a:[],d:[]}, feof:{a:[],d:[]}, fflush:{a:[],d:[]}, crash:{a:[],d:[]},
};
Object.keys(OPS).forEach(k=>$("#flOp").insertAdjacentHTML("beforeend",`<option value="${k}">${k==="crash"?"✖ program crashes":k}</option>`));
function flFields(){ const O=OPS[$("#flOp").value];
  [["#flF1w","#flL1","#flP1",0],["#flF2w","#flL2","#flP2",1]].forEach(([w,l,i,k])=>{ $(w).style.display=O.a[k]?"":"none"; if(O.a[k]){ $(l).textContent=O.a[k]; $(i).value=O.d[k]; } }); }
$("#flOp").onchange=flFields; flFields();
const RECIPES={
 "Write a file":[["fopen","log.txt","w"],["fprintf","Hello KIOT\\n"],["fprintf","Line two\\n"],["fclose"]],
 "Append to a file":[["fopen","notes.txt","a"],["fputs","Added later\\n"],["fclose"]],
 "w erases data":[["fopen","notes.txt","w"],["fclose"]],
 "Forget fclose (crash)":[["fopen","log.txt","w"],["fprintf","Important data\\n"],["crash"]],
 "Read line by line":[["fopen","notes.txt","r"],["fgets","20"],["fgets","20"],["fgets","20"],["feof"],["fclose"]],
 "Read numbers":[["fopen","nums.txt","r"],["fscanf","%d"],["fscanf","%d"],["fscanf","%d"],["fscanf","%d"],["fclose"]],
 "Jump with fseek":[["fopen","notes.txt","r"],["fseek","6","SEEK_SET"],["fgets","20"],["rewind"],["fgets","20"],["fclose"]],
 "Missing file":[["fopen","missing.txt","r"]],
};
Object.keys(RECIPES).forEach(k=>$("#flRec").insertAdjacentHTML("beforeend",`<option>${k}</option>`));
function decl_(l){ decl.add(l); }
function cstr(s){ return '"'+s+'"'; }
function flush(){ if(!H||!H.buf) return; const d=disk[H.name]; const at=H.ap?d.length:H.bufAt;
  disk[H.name]=d.slice(0,at)+H.buf+d.slice(at+(H.ap?0:H.buf.length)); H.pos=at+H.buf.length; H.buf=""; }
function runOp(op,a1,a2){
  let r=""; const needOpen=()=>{ if(!H){ r=`<span class="warnline">No open file. Call fopen first (or the file was already closed: using it now would crash a real program).</span>`; return false;} return true; };
  switch(op){
   case "fopen":{
     if(H){ r=`<span class="warnline">The lab keeps one file open at a time. fclose it first.</span>`; break; }
     const name=(a1||"notes.txt").trim(), mode=(a2||"r").trim().replace("b",""); const ex=name in disk;
     if(!/^(r|w|a)\+?$/.test(mode)){ r=`<span class="warnline">"${esc(a2)}" is not a valid mode. Use r, w, a, r+, w+ or a+.</span>`; break; }
     body.push(`${decl.has("FILE")?"":"FILE *"}fp = fopen(${cstr(name)}, "${mode}");`); decl.add("FILE");
     body.push(`if (fp == NULL) { perror("fopen"); return 1; }`);
     if(mode[0]==="r"&&!ex){ H=null; r=`fopen → <b>NULL</b> <span class="warnline">(No such file or directory)</span>`; break; }
     if(mode[0]==="w") disk[name]=""; else if(!ex) disk[name]="";
     H={name,mode,pos:mode[0]==="a"&&mode!=="a+"?disk[name].length:0,buf:"",bufAt:0,ap:mode[0]==="a",rd:mode[0]==="r"||mode.includes("+"),wr:mode[0]!=="r"||mode.includes("+"),eof:false};
     r=`fopen → a FILE * ${mode[0]==="w"&&ex?`<span class="warnline">(old content erased)</span>`:""}`; break; }
   case "fclose": if(!needOpen())break; flush(); H=null; body.push("fclose(fp);"); r="fclose → <b>0</b>. The buffer was flushed to disk and the handle is closed."; break;
   case "fprintf": case "fputs": { if(!needOpen())break; const t=unesc(a1);
     body.push(op==="fprintf"?`fprintf(fp, ${cstr(a1)});`:`fputs(${cstr(a1)}, fp);`);
     if(!H.wr){ r=`${op} → <b>${op==="fputs"?"EOF":"-1"}</b> <span class="warnline">The file was opened "${H.mode}", which cannot write. Nothing was written.</span>`; break; }
     if(!H.buf) H.bufAt=H.pos; H.buf+=t; if(!H.ap) H.pos+=t.length; else H.pos=disk[H.name].length+H.buf.length;
     r=`${op} → ${op==="fputs"?"<b>0</b>":`<b>${t.length}</b> characters`}. The text is in the <b>buffer</b>, not on disk yet.`; break; }
   case "fputc": { if(!needOpen())break; const c=(a1||"A")[0]; body.push(`fputc('${c}', fp);`);
     if(!H.wr){ r=`fputc → <b>EOF</b> <span class="warnline">Not opened for writing.</span>`; break; }
     if(!H.buf) H.bufAt=H.pos; H.buf+=c; if(!H.ap) H.pos+=1; else H.pos=disk[H.name].length+H.buf.length; r=`fputc → <b>${c.charCodeAt(0)}</b>. Character is in the buffer.`; break; }
   case "fflush": if(!needOpen())break; flush(); body.push("fflush(fp);"); r="fflush → <b>0</b>. The buffer was written to the disk."; break;
   case "fgets": case "fgetc": case "fscanf": {
     if(!needOpen())break;
     if(!H.rd){ r=`${op} → <span class="warnline">The file was opened "${H.mode}", which cannot read.</span>`; body.push(`/* ${op} on a write-only file fails */`); break; }
     if(H.buf){ flush(); flushNote=" (the lab flushed your pending writes first; in real C you must fflush or fseek between writing and reading)"; }
     const d=disk[H.name];
     if(op==="fgets"){ const n=Math.max(2,Math.trunc(+a1)||20); decl_("char line[64];"); body.push(`fgets(line, ${n}, fp);`);
       if(H.pos>=d.length){ H.eof=true; r=`fgets → <b>NULL</b> (end of file). The end-of-file flag is now set.`; break; }
       let e=H.pos, cnt=0; while(e<d.length&&cnt<n-1){ cnt++; if(d[e++]==="\n")break; }
       const s=d.slice(H.pos,e); H.pos=e; r=`fgets → "<b>${esc(s.replace(/\n/g,"\\n"))}</b>" (${s.length} chars${s.length===n-1&&!s.endsWith("\n")?`, stopped at the size limit ${n-1}`:""})`; }
     else if(op==="fgetc"){ decl_("int ch;"); body.push("ch = fgetc(fp);");
       if(H.pos>=d.length){ H.eof=true; r=`fgetc → <b>EOF</b> (-1)`; break; }
       const c=d[H.pos++]; r=`fgetc → <b>${c.charCodeAt(0)}</b> ('${esc(c==="\n"?"\\n":c)}')`; }
     else { const f=(a1||"%d").trim(); let m;
       const rest=d.slice(H.pos); const mm=rest.match(f==="%s"?/^\s*(\S+)/:/^\s*([+-]?\d+)/);
       if(f==="%s"){ decl_("char word[32];"); body.push(`fscanf(fp, "%s", word);`); } else { decl_("int num;"); body.push(`fscanf(fp, "%d", &num);`); }
       if(!mm){ H.eof=H.pos+ (rest.match(/^\s*/)[0].length)>=d.length; H.pos=d.length; if(rest.trim()==="") { H.eof=true; r=`fscanf → <b>EOF</b> (-1): nothing left to read.`; } else r=`fscanf → <b>0</b>: the text does not match ${f}.`; break; }
       H.pos+=mm[0].length; r=`fscanf → <b>1</b> item read: <b>${esc(mm[1])}</b>`; }
     r+=flushNote; flushNote=""; break; }
   case "fseek": { if(!needOpen())break; flush(); const off=Math.trunc(+a1)||0, wh=(a2||"SEEK_SET").toUpperCase(); const len=disk[H.name].length;
     const base=wh==="SEEK_CUR"?H.pos:wh==="SEEK_END"?len:0; let np=base+off; body.push(`fseek(fp, ${off}, ${wh});`);
     if(np<0||np>len+1000||!/^SEEK_(SET|CUR|END)$/.test(wh)){ r=`fseek → <b>-1</b> <span class="warnline">invalid position</span>`; break; }
     H.pos=Math.min(np,len); H.eof=false; r=`fseek → <b>0</b>. Position is now <b>${H.pos}</b> and the end-of-file flag is cleared.`; break; }
   case "ftell": if(!needOpen())break; decl_("long pos;"); body.push("pos = ftell(fp);"); r=`ftell → <b>${H.pos}</b>`; break;
   case "rewind": if(!needOpen())break; flush(); H.pos=0; H.eof=false; body.push("rewind(fp);"); r="rewind → position 0, end-of-file flag cleared."; break;
   case "feof": if(!needOpen())break; body.push("if (feof(fp)) { /* end reached */ }"); r=`feof → <b>${H.eof?1:0}</b> ${H.eof?"(a read already hit the end)":"(no read has failed yet, even if the position is at the end)"}`; break;
   case "crash": if(!H){ r="Nothing is open."; break; } const lost=H.buf.length; H=null; body.push("/* ...the program crashes here, no fclose... */"); r=lost?`<span class="warnline">Crash! ${lost} buffered character${lost>1?"s":""} never reached the disk.</span>`:"Crash. (Nothing was waiting in the buffer.)"; break;
  }
  ret=r; flRender();
}
function flRender(){
  $("#flRet").innerHTML=ret||"Pick a statement and press <b>Run</b>.";
  $("#flHandle").innerHTML=H?fact("file",esc(H.name),"open")+fact("mode",H.mode,(H.rd?"read ":"")+(H.wr?"write":""))+fact("position",H.pos,"next read/write")+fact("EOF flag",H.eof?"set":"clear","")+fact("in buffer",H.buf.length+" chars","not saved yet"):fact("file","none","closed or not opened");
  $("#flDisk").innerHTML=Object.keys(disk).map(n=>{ const open=H&&H.name===n; const d=disk[n];
    return `<div class="rowlab" style="margin-top:6px;text-transform:none">${esc(n)}${open?" ◀ open":""} · ${d.length} bytes</div>`+ (d.length?`<div class="bytes">`+[...d].map((c,i)=>`<div class="by ${c==="\n"?"f2":"f1"} ${open&&H.pos===i?"cur":""}" style="min-width:28px"><small>${open&&H.pos===i?"▼":i}</small>${esc(vch(c))}</div>`).join("")+(open&&H.pos>=d.length?`<div class="by cur" style="min-width:28px"><small>▼</small>⏎</div>`:"")+`</div>`:`<div class="note">(empty file)</div>`); }).join("");
  $("#flBuf").innerHTML=H&&H.buf?[...H.buf].map((c,i)=>`<div class="by f3" style="min-width:28px"><small>${i}</small>${esc(vch(c))}</div>`).join(""):`<div class="note">(empty)</div>`;
  const dl=[...decl].filter(x=>x!=="FILE");
  $("#flProg").textContent=`#include <stdio.h>\nint main() {\n${dl.map(x=>"    "+x).join("\n")}${dl.length?"\n":""}${body.map(l=>"    "+l).join("\n")}\n    return 0;\n}`;
}
$("#flRun").onclick=()=>runOp($("#flOp").value,$("#flP1").value,$("#flP2").value);
$("#flReset").onclick=()=>{ disk=DISK0(); H=null; ret="Disk reset."; decl=new Set(); body=[]; flRender(); };
$("#flRunRec").onclick=()=>{ disk=DISK0(); H=null; decl=new Set(); body=[]; const R=RECIPES[$("#flRec").value]; let last=""; R.forEach(s=>{ runOp(s[0],s[1],s[2]); last=ret; }); ret=`Recipe done. Last result: ${last}`; flRender(); };
$("#flCopy").onclick=()=>{ const t=$("#flProg").textContent; const done=()=>{ $("#flCopy").textContent="Copied ✔"; setTimeout(()=>$("#flCopy").textContent="Copy program",1500); };
  if(navigator.clipboard&&navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done,()=>{}); else { const r=document.createRange(); r.selectNodeContents($("#flProg")); getSelection().removeAllRanges(); getSelection().addRange(r); done(); } };
flRender();

/* ===== Read / Write Lab ===== */
const fview=(content,o,out)=>h=>{ h.innerHTML=`<div class="rowlab">file</div>`+cellsRow(content,o)+(out!=null?`<div class="eqline" style="margin-top:8px">${out}</div>`:""); };
lab("tx",{
 write:{name:"Write records (fprintf loop)",b:true,bl:"marks",al:"names",def:["Asha Ravi Meena","72 91 65"],code:"FILE *fp = fopen(\"marks.txt\", \"w\");\nfor (int i = 0; i < n; i++)\n    fprintf(fp, \"%s %d\\n\", name[i], marks[i]);\nfclose(fp);",auto:1400,steps(a,b){
   const nm=a.split(/\s+/).filter(Boolean).slice(0,4), mk=parseNums(b,[72,91,65],4); const n=Math.min(nm.length,mk.length); let c=""; const S=[];
   S.push({label:"open",cap:'<code>"w"</code> creates <code>marks.txt</code> empty.',hl:[0],view:fview(c,{}),vars:{i:"-"}});
   for(let i=0;i<n;i++){ const line=`${nm[i]} ${mk[i]}\n`; c+=line; S.push({label:`i=${i}`,cap:`<code>fprintf</code> writes <b>${esc(nm[i])} ${mk[i]}</b> and a newline. The position moves to ${c.length}.`,hl:[1,2],view:fview(c,{cur:c.length-1}),vars:{i,pos:c.length}}); }
   S.push({label:"close",cap:"<code>fclose</code> flushes the buffer and closes the file.",hl:[3],view:fview(c,{hit:range(0,c.length-1)}),vars:{bytes:c.length}}); return S; }},
 lines:{name:"Read lines (fgets loop)",def:["Hello|KIOT|C is fun"],code:"char line[50];\nwhile (fgets(line, 50, fp) != NULL)\n    printf(\"%s\", line);",steps(a){
   const t=a.replace(/\|/g,"\n")+"\n", ls=t.split("\n").slice(0,-1), S=[]; let pos=0, out="";
   S.push({label:"start",cap:"Position 0. <code>fgets</code> will read one line each time.",hl:[0],view:fview(t,{cur:0},""),vars:{pos:0}});
   ls.forEach((l,i)=>{ const seg=l+"\n"; out+=seg; S.push({label:`line ${i+1}`,cap:`<code>fgets</code> reads <b>"${esc(l)}\\n"</b> (${seg.length} chars) and returns it. The loop prints it.`,hl:[1,2],view:fview(t,{hit:range(pos,pos+seg.length-1)},esc(out.replace(/\n/g,"↵ "))),vars:{pos:pos+seg.length,lines:i+1}}); pos+=seg.length; });
   S.push({label:"end",cap:"Nothing is left, so <code>fgets</code> returns <b>NULL</b> and the loop ends.",hl:[1],view:fview(t,{cur:t.length},esc(out.replace(/\n/g,"↵ "))),vars:{pos,lines:ls.length}}); return S; }},
 sum:{name:"Read numbers and add (fscanf)",def:["10 20 30 40"],code:"int x, sum = 0;\nwhile (fscanf(fp, \"%d\", &x) == 1)\n    sum += x;\nprintf(\"%d\", sum);",steps(a){
   const t=a+"\n", S=[]; const toks=[...t.matchAll(/-?\d+/g)]; let sum=0;
   S.push({label:"start",cap:"<code>sum</code> = 0. Each <code>fscanf</code> reads one number and returns 1.",hl:[0],view:fview(t,{cur:0}),vars:{sum:0}});
   toks.forEach((m,i)=>{ const v=+m[0]; sum+=v; const e=m.index+m[0].length; S.push({label:`read ${v}`,cap:`<code>fscanf</code> reads <b>${v}</b> and returns 1, so the loop continues. sum = <b>${sum}</b>.`,hl:[1,2],view:fview(t,{hit:range(m.index,e-1)}),vars:{x:v,sum}}); });
   S.push({label:"end",cap:"No number is left, so <code>fscanf</code> returns <b>EOF</b> (not 1) and the loop stops.",hl:[1],view:fview(t,{cur:t.length-1},"Sum = "+sum),vars:{sum}}); return S; }},
 eof:{name:"The feof bug (last value twice)",def:["10 20 30"],code:"int x;\nwhile (!feof(fp)) {\n    fscanf(fp, \"%d\", &x);\n    printf(\"%d \", x);\n}",steps(a){
   const t=a+"\n", toks=[...t.matchAll(/-?\d+/g)], S=[]; let out="", x="?";
   S.push({label:"start",cap:"<code>feof</code> is false until a read has <b>already failed</b>.",hl:[1],view:fview(t,{cur:0},""),vars:{eof:0}});
   toks.forEach(m=>{ x=m[0]; out+=x+" "; const e=m.index+m[0].length; S.push({label:`read ${x}`,cap:`Reads <b>${x}</b> and prints it. The loop test <code>!feof</code> is still true (no failure yet).`,hl:[2,3],view:fview(t,{hit:range(m.index,e-1)},out),vars:{x,eof:0}}); });
   out+=x+" "; S.push({label:"extra pass",cap:`There is only a newline left. <code>fscanf</code> <b>fails</b> and leaves <code>x</code> unchanged (${x}), but the program still prints it: <span class="warnline">${x} appears twice.</span>`,hl:[2,3],view:fview(t,{cur:t.length-1},out),vars:{x,eof:1}});
   S.push({label:"end",cap:"Only now is <code>feof</code> true and the loop ends. Fix: test the return value, <code>while (fscanf(...) == 1)</code>.",hl:[1],view:fview(t,{},out),vars:{eof:1}}); return S; }},
 count:{name:"Count lines, words, characters (fgetc)",def:["Hello KIOT|C is fun"],code:"int ch, lines=0, words=0, chars=0, in=0;\nwhile ((ch = fgetc(fp)) != EOF) {\n    chars++;\n    if (ch == '\\n') lines++;\n    if (ch==' ' || ch=='\\n') in = 0;\n    else if (!in) { in = 1; words++; }\n}",steps(a){
   const t=a.replace(/\|/g,"\n")+"\n", S=[]; let l=0,w=0,c=0,inw=0;
   S.push({label:"start",cap:"Three counters and an in-word flag, as in the Day 4 word count.",hl:[0],view:fview(t,{cur:0}),vars:{lines:0,words:0,chars:0}});
   [...t].forEach((ch,i)=>{ c++; if(ch==="\n")l++; if(ch===" "||ch==="\n")inw=0; else if(!inw){ inw=1; w++; }
     S.push({label:`'${vch(ch)}'`,cap:`<code>fgetc</code> returns <b>${ch.charCodeAt(0)}</b> ('${esc(vch(ch))}'). chars = ${c}${ch==="\n"?`, a newline: lines = ${l}`:""}.`,hl:ch==="\n"?[1,2,3,4]:[1,2,5],view:fview(t,{cur:i,hit:range(0,i-1)}),vars:{lines:l,words:w,chars:c}}); });
   S.push({label:"EOF",cap:`<code>fgetc</code> returns <b>EOF</b>. Result: <b>${l}</b> lines, <b>${w}</b> words, <b>${c}</b> characters.`,hl:[1],view:fview(t,{hit:range(0,t.length-1)},`${l} ${w} ${c}`),vars:{lines:l,words:w,chars:c}}); return S; }},
});

/* ===== Text vs binary ===== */
function tbUpdate(){
  const n=Math.trunc(+$("#tbN").value)||0, txt=String(n)+"\n"; const dv=new DataView(new ArrayBuffer(4)); dv.setInt32(0,n,true);
  $("#tbText").innerHTML=[...txt].map((c,i)=>`<div class="by f1"><small>${esc(vch(c))}</small>${hex2(c.charCodeAt(0))}</div>`).join("");
  $("#tbBin").innerHTML=[0,1,2,3].map(k=>`<div class="by f4"><small>byte ${k}</small>${hex2(dv.getUint8(k))}</div>`).join("");
  $("#tbFacts").innerHTML=fact("text file",txt.length+" bytes","one byte per digit, plus newline")+fact("binary file","4 bytes","always, for an int")+fact("readable in Notepad","text: yes","binary: no");
}
$("#tbN").oninput=tbUpdate; tbUpdate();
function rcUpdate(){
  const n=+$("#rcN").value; $("#rcNv").textContent=n;
  const recs=[[101,72.5],[102,91.0],[103,65.5],[104,88.0]]; const dv=new DataView(new ArrayBuffer(32));
  recs.forEach(([r,m],i)=>{ dv.setInt32(i*8,r,true); dv.setFloat32(i*8+4,m,true); });
  setCode($("#rcCode"),`struct Student { int roll; float marks; };   // 8 bytes\nstruct Student s;\nfseek(fp, ${n-1} * sizeof(s), SEEK_SET);   // byte ${(n-1)*8}\nfread(&s, sizeof(s), 1, fp);`);
  let h=""; for(let q=0;q<32;q++){ const rec=Math.floor(q/8), inN=rec===n-1; h+=`<div class="by ${(q%8)<4?"f0":"f2"} ${inN?"hit":""}" style="${inN?"":"opacity:.5"}"><small>${q}</small>${hex2(dv.getUint8(q))}</div>`; }
  $("#rcBytes").innerHTML=h;
  $("#rcLeg").innerHTML=`<span><i class="by f0"></i>roll (int, 4 bytes)</span><span><i class="by f2"></i>marks (float, 4 bytes)</span>`;
  $("#rcFacts").innerHTML=fact("seek to","byte "+(n-1)*8,`(${n}-1) × 8`)+fact("roll",recs[n-1][0],"first 4 bytes")+fact("marks",recs[n-1][1].toFixed(1),"next 4 bytes")+fact("records in file","4","32 bytes in all");
}
$("#rcN").oninput=rcUpdate; rcUpdate();

/* ===== Errors ===== */
const ERS=[
 {n:"Missing file, checked",code:'FILE *fp = fopen("data.txt", "r");\nif (fp == NULL) {\n    perror("fopen");\n    return 1;\n}\nchar line[50];\nfgets(line, 50, fp);',out:"fopen: No such file or directory",st:"1 (handled)",note:"The check caught the problem. <code>perror</code> told the user why, and the program exited cleanly.",ok:true},
 {n:"Missing file, NOT checked",code:'FILE *fp = fopen("data.txt", "r");\nchar line[50];\nfgets(line, 50, fp);     // fp is NULL!',out:"Segmentation fault (core dumped)",st:"139 (crash)",note:"<span class=\"warnline\">fp is NULL, and <code>fgets</code> dereferenced it.</span> No check, so the program crashed with no explanation.",ok:false},
 {n:"No permission",code:'FILE *fp = fopen("/etc/secret.txt", "w");\nif (fp == NULL) {\n    perror("fopen");\n    return 1;\n}',out:"fopen: Permission denied",st:"1 (handled)",note:"Same check, different reason. <code>perror</code> prints whatever the system reports.",ok:true},
 {n:"Forgot fclose (crash)",code:'FILE *fp = fopen("log.txt", "w");\nfprintf(fp, "Saved\\n");\nint *p = NULL;\n*p = 1;                  // crash',out:"Segmentation fault (core dumped)\n\nlog.txt is empty: \"Saved\" never left the buffer.",st:"139 (crash)",note:"<span class=\"warnline\">The write was still in the buffer when the crash happened.</span> Close or flush often when the data matters.",ok:false},
 {n:"Checking fread's count",code:'int a[5];\nsize_t got = fread(a, sizeof(int), 5, fp);\nif (got != 5) {\n    printf("Only %zu read\\n", got);\n}',out:"Only 3 read",st:"0",note:"The file held only 3 ints. The returned count tells you how many were actually read. Never assume it is what you asked for.",ok:true},
];
ERS.forEach((E,i)=>$("#erS").insertAdjacentHTML("beforeend",`<option value="${i}">${esc(E.n)}</option>`));
function erUpdate(){ const E=ERS[+$("#erS").value]; setCode($("#erCode"),E.code); $("#erOut").textContent=E.out;
  $("#erFacts").innerHTML=fact("outcome",E.ok?"handled":"crash / data lost",E.ok?"program stays in control":"")+fact("exit status",E.st,""); $("#erNote").innerHTML=E.note; }
$("#erS").onchange=erUpdate; erUpdate();

/* ===== Command line ===== */
function tokenise(s){ const out=[]; let cur="",q=null,has=false; for(const c of s){ if(q){ if(c===q) q=null; else cur+=c; } else if(c==='"'||c==="'"){ q=c; has=true; } else if(/\s/.test(c)){ if(cur||has){ out.push(cur); cur=""; has=false; } } else cur+=c; } if(cur||has) out.push(cur); return out; }
function cmUpdate(){ const a=tokenise($("#cmI").value); const n=a.length;
  $("#cmFacts").innerHTML=fact("argc",n,"words typed")+fact("argv[0]",esc(a[0]||"(empty)"),"the program name")+fact("argc != 3?",n!==3?"yes → usage message":"no → continues","");
  $("#cmTab").innerHTML=`<tr><th>index</th><th>argv[i]</th><th>meaning</th></tr>`+a.map((x,i)=>`<tr><td>${i}</td><td>"${esc(x)}"</td><td>${i===0?"program name":i===1?"source (argv[1])":i===2?"destination (argv[2])":"extra argument"}</td></tr>`).join("");
  $("#cmNote").innerHTML=n===3?`Correct: opens <b>${esc(a[1])}</b> for reading and <b>${esc(a[2])}</b> for writing.`:`<span class="warnline">Usage: ${esc(a[0]||"./copy")} source dest</span> (the program printed this and returned 1).`; }
$("#cmI").oninput=cmUpdate; cmUpdate();
