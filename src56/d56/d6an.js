const QS={
out:[
 {c:'int x = 5;\nint y = x++;\nprintf("%d %d", x, y);',o:["6 5","5 6","6 6","5 5"],a:0,w:"<code>x++</code> gives the <b>old</b> value (5) to y, then x becomes 6. So x = 6, y = 5."},
 {c:'int a = 7, b = 2;\nprintf("%d %.1f", a / b, (float)a / b);',o:["3 3.5","3.5 3.5","3 3.0","4 3.5"],a:0,w:"<code>a / b</code> is integer division: 3. The cast makes the second division floating-point: 3.5."},
 {c:'printf("%d", 2 + 3 * 4 % 5);',o:["4","5","2","14"],a:0,w:"<code>*</code> and <code>%</code> share precedence and go left to right: 3*4 = 12, 12 % 5 = 2. Then 2 + 2 = <b>4</b>."},
 {c:'char s[] = "Hello";\nprintf("%d %d", sizeof(s), strlen(s));',o:["6 5","5 5","5 6","6 6"],a:0,w:"<code>sizeof</code> counts the <code>'\\0'</code> too: 6 bytes. <code>strlen</code> stops before it: 5."},
 {c:'int a[] = {1, 2, 3, 4};\nint *p = a;\np += 2;\nprintf("%d", *p + *(p - 1));',o:["5","4","7","3"],a:0,w:"<code>p += 2</code> points at a[2] = 3. <code>*(p-1)</code> is a[1] = 2. Sum = 5."},
 {c:'int n = 2;\nswitch (n) {\n  case 1: printf("A");\n  case 2: printf("B");\n  case 3: printf("C"); break;\n  default: printf("D");\n}',o:["BC","B","C","BCD"],a:0,w:"Case 2 matches and there is no <code>break</code>, so it <b>falls through</b> into case 3 (prints C) and then hits the break."},
 {c:'void f() {\n  static int c = 0;\n  c++;\n  printf("%d ", c);\n}\nint main() { f(); f(); f(); }',o:["1 2 3","1 1 1","0 1 2","3 3 3"],a:0,w:"A <code>static</code> local is created once and keeps its value between calls."},
 {c:'#define SQ(x) x * x\nprintf("%d", SQ(2 + 1));',o:["5","9","6","3"],a:0,w:"A macro only pastes text: <code>2 + 1 * 2 + 1</code> = 2 + 2 + 1 = <b>5</b>. Fix: <code>#define SQ(x) ((x)*(x))</code>."},
 {c:'struct S { char c; int i; };\nprintf("%d", sizeof(struct S));',o:["8","5","4","1"],a:0,w:"The compiler adds 3 padding bytes after <code>c</code> so that <code>i</code> starts on a 4-byte boundary: 1 + 3 + 4 = 8."},
 {c:'void f(int a[]) {\n  printf("%d", sizeof(a));\n}\nint main() {\n  int x[10];\n  f(x);\n}',o:["8 (pointer size)","40","10","4"],a:0,w:"An array parameter <b>decays</b> to a pointer, so <code>sizeof(a)</code> is the size of a pointer: 8 bytes on a 64-bit PC, not 40."},
 {c:'int a = 10;\nif (a = 5)\n  printf("yes");\nelse\n  printf("no");',o:["yes","no","Compile error","Nothing is printed"],a:0,w:"<code>a = 5</code> is an <b>assignment</b> whose value is 5, which is non-zero, so the condition is true. Prints <i>yes</i> (and changes a)."},
 {c:"char c = 'A';\nprintf(\"%d %c\", c + 1, c + 1);",o:["66 B","65 A","B 66","66 66"],a:0,w:"<code>'A'</code> is 65. <code>c + 1</code> is the int 66; <code>%d</code> prints 66 and <code>%c</code> prints the character with code 66: B."},
],
bug:[
 {c:'int n;\nscanf("%d", n);',q:"What is wrong?",o:["scanf needs &n","n must be float","%d should be %i","Nothing, it is correct"],a:0,w:"<code>scanf</code> stores the value at an <b>address</b>. Use <code>scanf(\"%d\", &amp;n);</code>. Without it the program crashes or corrupts memory."},
 {c:'int a[5];\nfor (int i = 0; i <= 5; i++)\n  a[i] = i;',q:"What is wrong?",o:["a[5] is out of range","i must start at 1","a must be initialised first","Nothing"],a:0,w:"Valid indexes are 0 to 4. <code>i &lt;= 5</code> writes <code>a[5]</code>, one past the end (undefined behaviour). Use <code>i &lt; 5</code>."},
 {c:'char s[5] = "Hello";\nprintf("%s", s);',q:"What is wrong?",o:["No room for the '\\0' terminator","Strings need double %","Hello is too long for printf","Nothing"],a:0,w:"\"Hello\" needs 6 bytes (5 letters + <code>'\\0'</code>). Declare <code>char s[6]</code> or <code>char s[] = \"Hello\"</code>."},
 {c:'FILE *fp = fopen("data.txt", "r");\nchar line[50];\nfgets(line, 50, fp);',q:"What is the risk?",o:["fp may be NULL and is not checked","fgets needs 3 arguments","line is too short","Nothing"],a:0,w:"If <code>data.txt</code> does not exist, <code>fp</code> is NULL and <code>fgets</code> crashes. Always test <code>if (fp == NULL)</code>."},
 {c:'int x;\nwhile (!feof(fp)) {\n  fscanf(fp, "%d", &x);\n  printf("%d ", x);\n}',q:"What goes wrong?",o:["The last number prints twice","The first number is skipped","It never starts","Nothing"],a:0,w:"<code>feof</code> turns true only after a read has failed, so there is one extra pass that reprints the last value. Test <code>fscanf(...) == 1</code> instead."},
 {c:'void swap(int a, int b) {\n  int t = a; a = b; b = t;\n}\nint main() {\n  int x = 1, y = 2;\n  swap(x, y);\n  printf("%d %d", x, y);\n}',q:"What does it print, and why?",o:["1 2: only copies were swapped","2 1: swap worked","Compile error","0 0"],a:0,w:"C passes copies. The swap changed the function's own <code>a</code> and <code>b</code>. Pass pointers (<code>int *a, int *b</code>) to change the caller's variables."},
]};
let qs="out", qi=0, ans={};
function qzRender(){ const L=QS[qs], q=L[qi]; $("#qzProg").textContent=`Question ${qi+1} of ${L.length}`;
  const sc=Object.entries(ans).filter(([k,v])=>k.startsWith(qs+":")&&v.ok).length, done=Object.keys(ans).filter(k=>k.startsWith(qs+":")).length;
  $("#qzScore").textContent=`Score ${sc} / ${done} answered`;
  setCode($("#qzCode"),q.c); $("#qzQ").innerHTML=q.q||"What is the output?";
  const st=ans[qs+":"+qi];
  $("#qzOpts").innerHTML=q.o.map((t,i)=>`<button class="${st?(i===q.a?"ok":(i===st.pick?"bad":"")):""}" data-i="${i}" ${st?"disabled":""}>${esc(t)}</button>`).join("");
  $("#qzWhy").innerHTML=st?`${st.ok?"✔ Correct. ":"✘ Not quite. "}${q.w}`:"Pick an answer.";
  $("#qzOpts").querySelectorAll("button").forEach(b=>b.onclick=()=>{ const i=+b.dataset.i; ans[qs+":"+qi]={pick:i,ok:i===q.a}; qzRender(); });
  $("#qzPrev").disabled=qi===0; $("#qzNext").disabled=qi===L.length-1; }
$("#qzSet").onchange=()=>{ qs=$("#qzSet").value; qi=0; qzRender(); };
$("#qzNext").onclick=()=>{ if(qi<QS[qs].length-1){ qi++; qzRender(); } };
$("#qzPrev").onclick=()=>{ if(qi>0){ qi--; qzRender(); } };
$("#qzRst").onclick=()=>{ Object.keys(ans).filter(k=>k.startsWith(qs+":")).forEach(k=>delete ans[k]); qi=0; qzRender(); };
qzRender();

/* ===== trace lab ===== */
const tv=(rows)=>h=>{ h.innerHTML=rows?`<div class="tbl-wrap"><table class="btab"><tr>${Object.keys(rows[0]).map(k=>`<th>${esc(k)}</th>`).join("")}</tr>${rows.map((r,i)=>`<tr class="${i===rows.length-1?"cur":""}">${Object.values(r).map(v=>`<td>${esc(String(v))}</td>`).join("")}</tr>`).join("")}</table></div>`:""; };
function traceSteps(kind){ const S=[]; const T=[];
  if(kind==="post"){ let x=5,y; const snap=()=>T.map(r=>({...r}));
    T.push({line:"start",x:5,y:"?"}); S.push({label:"start",cap:"x = 5. y has no value yet.",hl:[0],view:tv(snap()),vars:{x,y:"?"}});
    y=x; x++; T.push({line:"y = x++",x,y}); S.push({label:"y = x++",cap:"<code>x++</code> hands over the <b>old</b> value 5 to y, then x increases to 6.",hl:[1],view:tv(snap()),vars:{x,y}});
    T.push({line:"printf",x,y}); S.push({label:"print",cap:`Prints <b>${x} ${y}</b>.`,hl:[2],view:tv(snap()),vars:{x,y}}); }
  else if(kind==="loop"){ let s=0; T.push({i:"-",s:0}); S.push({label:"start",cap:"s = 0. The loop adds only odd numbers.",hl:[0],view:tv(T.map(r=>({...r}))),vars:{s}});
    for(let i=1;i<=6;i++){ if(i%2===0){ T.push({i,s,action:"even: skip"}); S.push({label:`i=${i}`,cap:`${i} is even: <code>continue</code> skips the addition.`,hl:[2,3],view:tv(T.map(r=>({action:"",...r}))),vars:{i,s}}); } else { s+=i; T.push({i,s,action:"s += i"}); S.push({label:`i=${i}`,cap:`${i} is odd: s becomes <b>${s}</b>.`,hl:[2,4],view:tv(T.map(r=>({action:"",...r}))),vars:{i,s}}); } }
    S.push({label:"print",cap:`Loop ends. Prints <b>${s}</b>.`,hl:[5],view:tv(T.map(r=>({action:"",...r}))),vars:{s}}); }
  else { const a=[3,1,2]; let n=3; T.push({i:"-",j:"-",array:a.join(" ")}); S.push({label:"start",cap:"Bubble sort on 3 1 2. Trace the array after every swap.",hl:[0],view:tv(T.map(r=>({...r}))),vars:{}});
    for(let i=0;i<n-1;i++)for(let j=0;j<n-1-i;j++){ const sw=a[j]>a[j+1]; if(sw)[a[j],a[j+1]]=[a[j+1],a[j]]; T.push({i,j,array:a.join(" ")+(sw?"  (swapped)":"")}); S.push({label:`i${i} j${j}`,cap:sw?`Out of order: swap. Array is now <b>${a.join(" ")}</b>.`:`In order: leave as is.`,hl:[1,2,3],view:tv(T.map(r=>({...r}))),vars:{i,j}}); }
    S.push({label:"done",cap:`Sorted: <b>${a.join(" ")}</b>.`,hl:[0],view:tv(T.map(r=>({...r}))),vars:{}}); }
  return S; }
lab("tr",{
 post:{name:"x++ and assignment",def:[""],code:'int x = 5, y;\ny = x++;\nprintf("%d %d", x, y);',steps:()=>traceSteps("post")},
 loop:{name:"continue in a loop",def:[""],code:'int s = 0;\nfor (int i = 1; i <= 6; i++) {\n    if (i % 2 == 0)\n        continue;\n    s += i;\n}\nprintf("%d", s);',steps:()=>traceSteps("loop")},
 bub:{name:"Bubble sort trace",def:[""],code:'for (int i = 0; i < 2; i++)\n  for (int j = 0; j < 2 - i; j++)\n    if (a[j] > a[j+1])\n      swap(a[j], a[j+1]);',steps:()=>traceSteps("bub")},
});
