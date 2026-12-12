/* ===== Logic Building engine (shared, self-contained) ===== */
(function(){
const $=s=>document.querySelector(s);
const esc=KIOT.esc, NUL="\\0";
const range=(a,b)=>{const r=[];for(let k=a;k<=b;k++)r.push(k);return r;};
const nums=(s,d)=>{const a=(s||"").split(/[\s,;]+/).filter(Boolean).map(Number).filter(Number.isFinite).map(Math.trunc).slice(0,8);return a.length?a:d.slice();};
const int=(s,d,lo,hi)=>{let n=parseInt(s);if(!Number.isFinite(n))n=d;return Math.max(lo,Math.min(hi,n));};
const str=(s,d)=>{s=(s||"").replace(/["\\\n]/g,"").slice(0,12);return s.length?s:d;};
const S=(label,cap,hl,cells,o,vars,out)=>({label,cap,hl:hl||[],cells:cells||[],o:o||{},vars:vars||{},out:out==null?"":out});
const chars=s=>s.split("").concat([NUL]);

function draw(host,cells,o){
  o=o||{}; host.className="lbrow";
  host.innerHTML=(cells||[]).map((v,i)=>{
    const c=["lbc"]; if(o.cur===i)c.push("cur"); if((o.hit||[]).includes(i))c.push("hit"); if((o.dim||[]).includes(i))c.push("dim"); if((o.cmp||[]).includes(i))c.push("cmp"); if(v===NUL)c.push("nul");
    const lab=o.labs?o.labs[i]:i, tg=(o.tags&&o.tags[i])||"";
    return `<div class="${c.join(" ")}"><div class="lt">${esc(String(tg))}</div><div class="lx">${esc(String(lab))}</div><div class="lv">${esc(v===" "?"␣":String(v))}</div></div>`;
  }).join("");
}
const tiles=(host,vars)=>{host.className="lbvars";host.innerHTML=Object.entries(vars||{}).map(([k,v])=>`<span><b>${esc(k)}</b><em>${esc(String(v))}</em></span>`).join("");};

/* shared step builders */
function revSteps(arr,isStr,a,b){ /* two indices closing in */
  const A=arr.slice(), n=A.length, out=[]; let i=0,j=n-1; const withNul=isStr?A.concat([NUL]):A;
  const show=(o)=>withNul.slice(); const cells=()=>isStr?A.concat([NUL]):A.slice();
  out.push(S("start",`<code>${a}</code> = 0 (first), <code>${b}</code> = ${j} (last${isStr?" letter, not the \\0":""}). Swap the two ends, then move inward.`,[0],cells(),{cur:i,cmp:[j],tags:{[i]:a,[j]:b}},{[a]:i,[b]:j}));
  while(i<j){ const t=A[i]; A[i]=A[j]; A[j]=t;
    out.push(S(`swap ${i},${j}`,`Swap <b>${i}</b> and <b>${j}</b>, then ${a}++ and ${b}--.`,[1,2,3,4,5],cells(),{hit:[i,j],tags:{[i]:a,[j]:b}},{[a]:i+1,[b]:j-1,t:String(t)})); i++; j--; }
  out.push(S("done",`<code>${a} &lt; ${b}</code> is false: the ends have met. Reversed.`,[1],cells(),{hit:range(0,n-1)},{[a]:i,[b]:j},A.join(" ")));
  return out;
}
function recSteps(N,f,comb,base){ /* recursion with a stack of calls */
  const calls=range(1,N).reverse(), name=v=>`${f}(${v})`, out=[];
  for(let i=0;i<N;i++){ const v=calls[i];
    out.push(S(`${name(v)}`,v===1?`<code>${name(1)}</code>: the <b>base case</b>. No more calls, it returns ${base}.`:`<code>${name(v)}</code> is called. It is not the base case, so it waits for <code>${name(v-1)}</code>.`,[v===1?1:2],calls.slice(0,i+1).map(name),{cur:i,labs:range(1,i+1).map(k=>"call "+k)},{n:v})); }
  let res=base; out.push(S("return 1",`<code>${name(1)}</code> returns <b>${base}</b> to the call below it.`,[1],calls.map((v,i)=>i===N-1?name(v)+" = "+res:name(v)),{hit:[N-1],labs:range(1,N).map(k=>"call "+k)},{result:res}));
  for(let k=2;k<=N;k++){ const prev=res; res=comb(k,res);
    out.push(S(`${name(k)} = ${res}`,`<code>${name(k)}</code> = ${comb.txt(k,prev)} = <b>${res}</b>, and returns it.`,[2],calls.slice(0,N-k+1).map((v,i)=>i===N-k?name(v)+" = "+res:name(v)),{hit:[N-k],labs:range(1,N-k+1).map(x=>"call "+x)},{result:res})); }
  return out;
}
const fact=(k,r)=>k*r; fact.txt=(k,r)=>`${k} × ${r}`;
const rsum=(k,r)=>k+r; rsum.txt=(k,r)=>`${k} + ${r}`;
const isV=c=>"aeiou".includes(c.toLowerCase())&&/[a-z]/i.test(c);

const P={
 swap:{n:"Swap two values",use:"Exchange two variables, put two numbers in order.",in:{k:"nums",d:"5 9",l:"a and b"},code:["int t = a;","a = b;","b = t;"],
  make(x){const [a,b]=nums(x,[5,9]).concat([0,0]);const L=["a","b"];let A=a,B=b,t;const o=[];
   o.push(S("start",`a = ${A}, b = ${B}. Writing <code>a = b</code> straight away would <b>lose</b> a's value.`,[],[A,B],{labs:L},{a:A,b:B,t:"??"}));
   t=A;o.push(S("t = a",`Park a's value in a spare box: t = ${t}.`,[0],[A,B],{labs:L,hit:[0]},{a:A,b:B,t}));
   A=B;o.push(S("a = b",`Now a can be overwritten: a = ${A}. The old a is safe in t.`,[1],[A,B],{labs:L,cur:0},{a:A,b:B,t}));
   B=t;o.push(S("b = t",`b takes the parked value: b = ${B}. Swapped.`,[2],[A,B],{labs:L,hit:[0,1]},{a:A,b:B,t}));return o;}},
 expr:{n:"Order of evaluation",use:"Predict the value of a mixed expression.",in:{k:"nums",d:"2 3 4 5",l:"a b c d"},code:["int r = a + b * c % d;"],
  make(x){const [a,b,c,d0]=nums(x,[2,3,4,5]).concat([1,1,1,1]);const d=d0===0?1:d0;const L=["a","b","c","d"];const o=[];
   o.push(S("start",`<code>*</code> and <code>%</code> bind tighter than <code>+</code>, and equal ones go <b>left to right</b>.`,[0],[a,b,c,d],{labs:L},{}));
   const t1=b*c;o.push(S("b * c",`First: ${b} * ${c} = <b>${t1}</b>.`,[0],[a,b,c,d],{labs:L,hit:[1,2]},{"b*c":t1}));
   const t2=t1%d;o.push(S("% d",`Next: ${t1} % ${d} = <b>${t2}</b> (remainder).`,[0],[a,b,c,d],{labs:L,hit:[3]},{"b*c":t1,"..%d":t2}));
   o.push(S("a + …",`Last: ${a} + ${t2} = <b>${a+t2}</b>.`,[0],[a,b,c,d],{labs:L,hit:[0]},{r:a+t2},"r = "+(a+t2)));return o;}},
 formula:{n:"Input, process, output",use:"Any 'convert / compute and print' problem.",in:{k:"nums",d:"100",l:"Celsius"},code:["int c;","scanf(\"%d\", &c);","int f = c * 9 / 5 + 32;","printf(\"%d\", f);"],
  make(x){const c=int(x,100,-50,300);const o=[];
   o.push(S("input",`<b>Input:</b> c = ${c}.`,[0,1],[c],{labs:["c"],hit:[0]},{c}));
   o.push(S("c * 9",`<b>Process:</b> multiply first: ${c} * 9 = ${c*9}.`,[2],[c],{labs:["c"]},{"c*9":c*9}));
   const q=Math.trunc(c*9/5);o.push(S("/ 5",`Divide: ${c*9} / 5 = ${q}. (Writing <code>9 / 5 * c</code> would give <b>1</b> × c, because 9/5 is integer division.)`,[2],[c],{labs:["c"]},{"c*9":c*9,"/5":q}));
   o.push(S("+ 32",`Add 32: ${q} + 32 = <b>${q+32}</b>.`,[2],[c],{labs:["c"]},{f:q+32}));
   o.push(S("print",`<b>Output:</b> ${q+32}.`,[3],[c],{labs:["c"]},{f:q+32},String(q+32)));return o;}},
 classify:{n:"Test with % (even / odd)",use:"Even/odd, divisible by k, every k-th item.",in:{k:"nums",d:"12 7 20 5 8",l:"numbers"},code:["for each n:","    if (n % 2 == 0)","        even","    else odd"],
  make(x){const a=nums(x,[12,7,20,5,8]);const o=[],hit=[],tags={};
   a.forEach((n,i)=>{const e=n%2===0;if(e)hit.push(i);tags[i]=e?"even":"odd";o.push(S(`n=${n}`,`${n} % 2 = ${n%2}. ${e?"Remainder 0, so <b>even</b>.":"Remainder 1, so <b>odd</b>."}`,[1,e?2:3],a,{cur:i,hit:hit.slice(),tags:Object.assign({},tags)},{n,"n%2":n%2}));});
   o.push(S("done",`${hit.length} even, ${a.length-hit.length} odd. The same idea works for any k: <code>n % k == 0</code>.`,[0],a,{hit,tags},{}));return o;}},
 digits:{n:"Extract digits (% 10, / 10)",use:"Sum, count or reverse the digits of a number.",in:{k:"nums",d:"4825",l:"number"},code:["int sum = 0;","while (n > 0) {","    int d = n % 10;","    sum += d;","    n /= 10;","}"],
  make(x){let n=int(x,4825,0,99999);const s=String(n).split("");const o=[];let sum=0,k=0;
   o.push(S("start",`n = ${n}. <code>n % 10</code> gives the <b>last digit</b>; <code>n / 10</code> drops it.`,[0],s,{},{n,sum:0}));
   while(n>0){const d=n%10;sum+=d;const idx=s.length-1-k;const before=n;n=Math.trunc(n/10);k++;
    o.push(S(`d=${d}`,`${before} % 10 = <b>${d}</b>, add it: sum = ${sum}. Then n = ${before} / 10 = ${n}.`,[1,2,3,4],s,{cur:idx,hit:range(idx,s.length-1)},{n,d,sum}));}
   o.push(S("n = 0",`<code>n &gt; 0</code> is false: stop. <b>sum = ${sum}</b>.`,[1],s,{hit:range(0,s.length-1)},{n,sum},String(sum)));return o;}},
 ladder:{n:"Else-if ladder (first true wins)",use:"Grades, slabs, ranges: only one branch should run.",in:{k:"nums",d:"72",l:"marks"},code:["if (m >= 90) g = 'A';","else if (m >= 75) g = 'B';","else if (m >= 60) g = 'C';","else if (m >= 40) g = 'D';","else g = 'F';"],
  make(x){const m=int(x,72,0,100);const T=[90,75,60,40];const G="ABCDF";const labs=[">=90",">=75",">=60",">=40","else"];const cells=labs.map(l=>l);const o=[];
   o.push(S("start",`m = ${m}. Conditions are tried <b>top to bottom</b>; the first true one runs and the rest are skipped.`,[],cells,{labs:G.split("")},{m}));
   for(let k=0;k<5;k++){const hit=k===4||m>=T[k];
    o.push(S(labs[k],k===4?`Nothing matched, so <b>else</b> runs: grade F.`:`${m} >= ${T[k]} is <b>${hit}</b>.${hit?` Grade <b>${G[k]}</b>, and the ladder stops here.`:" Try the next line."}`,[k],cells,{cur:k,dim:range(0,k-1),hit:hit?[k]:[],labs:G.split("")},{m,grade:hit?G[k]:"?"},hit?"Grade "+G[k]:""));
    if(hit)break;}return o;}},
 leap:{n:"Compound condition (leap year)",use:"Several rules combined with && and ||.",in:{k:"nums",d:"2024",l:"year"},code:["if ((y % 4 == 0 && y % 100 != 0)","    || y % 400 == 0)","    printf(\"leap\");"],
  make(x){const y=int(x,2024,1,9999);const o=[];const cells=["y%4","y%100","y%400"];const vals=["?","?","?"];
   o.push(S("start",`Rule: divisible by 4 <b>and</b> not by 100, <b>or</b> divisible by 400.`,[0,1],cells,{labs:["",""," "]},{y}));
   const a=y%4;vals[0]=a;o.push(S("y % 4",`${y} % 4 = ${a}. ${a===0?"Divisible by 4: so far a candidate.":"Not divisible by 4: the first part is false."}`,[0],vals.slice(),{cur:0},{y,"y%4":a}));
   const b=y%100;vals[1]=b;let leap;
   if(a===0){o.push(S("y % 100",`${y} % 100 = ${b}. ${b!==0?"Not a century year: the first part is true.":"A century year: the first part is false."}`,[0],vals.slice(),{cur:1,hit:[0]},{y,"y%4":a,"y%100":b}));}
   const first=a===0&&b!==0;
   if(first)leap=true;else{const c=y%400;vals[2]=c;o.push(S("y % 400",`${y} % 400 = ${c}. ${c===0?"Divisible by 400: leap.":"Not divisible by 400."}`,[1],vals.slice(),{cur:2},{y,"y%400":c}));leap=c===0;}
   o.push(S("result",leap?`<b>${y} is a leap year.</b>`:`<b>${y} is not a leap year.</b>`,[2],vals.slice(),{hit:leap?[0]:[]},{leap:leap?1:0},leap?"leap":"not leap"));return o;}},
 max3:{n:"Compare and keep (largest of three)",use:"Largest/smallest of a few values without an array.",in:{k:"nums",d:"14 9 21",l:"a b c"},code:["int max = a;","if (b > max) max = b;","if (c > max) max = c;"],
  make(x){const [a,b,c]=nums(x,[14,9,21]).concat([0,0,0]);const L=["a","b","c"];const v=[a,b,c];let m=a;const o=[];
   o.push(S("max = a",`Assume the first is the largest: max = <b>${m}</b>.`,[0],v,{labs:L,hit:[0]},{max:m}));
   [1,2].forEach(i=>{const up=v[i]>m;if(up)m=v[i];o.push(S(`vs ${L[i]}`,`${L[i]} = ${v[i]}: ${v[i]} &gt; ${up?m:m} is <b>${up}</b>.${up?` max becomes <b>${m}</b>.`:" max stays."}`,[i],v,{labs:L,cur:i,hit:[v.indexOf(m)]},{max:m}));});
   o.push(S("done",`The largest is <b>${m}</b>.`,[],v,{labs:L,hit:[v.indexOf(m)]},{max:m},String(m)));return o;}},
 calc:{n:"switch on a choice",use:"Menus: one of several fixed choices.",in:{k:"str",d:"*",l:"operator"},code:["switch (op) {","case '+': r = a + b; break;","case '-': r = a - b; break;","case '*': r = a * b; break;","case '/': r = a / b; break;","default: printf(\"Invalid\");","}"],
  make(x){const op=str(x,"*").slice(0,1);const ops=["+","-","*","/"];const cells=ops.concat(["default"]);const a=8,b=2;const o=[];
   o.push(S("start",`a = ${a}, b = ${b}, op = '${esc(op)}'. <code>switch</code> compares op with each case.`,[0],cells,{labs:["","","","",""]},{op}));
   const idx=ops.indexOf(op);
   for(let k=0;k<=4;k++){const hit=k===4||k===idx;if(k===4&&idx>=0)break;
    const res=k===0?a+b:k===1?a-b:k===2?a*b:k===3?a/b:null;
    o.push(S(k===4?"default":`case '${ops[k]}'`,k===4?`No case matched, so <b>default</b> runs: "Invalid".`:`'${ops[k]}' == '${esc(op)}' is <b>${hit}</b>.${hit?` Run it: r = <b>${res}</b>, then <code>break</code> leaves the switch.`:""}`,[k+1],cells,{cur:k,dim:range(0,k-1),hit:hit?[k]:[]},{op,r:hit&&res!=null?res:"?"},hit&&res!=null?String(res):(k===4?"Invalid":"")));
    if(hit)break;}return o;}},
 sumloop:{n:"Counter + accumulator (sum 1..n)",use:"Totals, counts, repeat n times.",in:{k:"nums",d:"5",l:"n"},code:["int sum = 0;","for (int i = 1; i <= n; i++)","    sum += i;"],
  make(x){const n=int(x,5,1,8);const c=range(1,n);let s=0;const o=[];
   o.push(S("start",`sum starts at <b>0</b>. The loop will add 1, 2, … ${n}.`,[0],c,{labs:c.map(v=>"i="+v)},{sum:0}));
   for(let i=1;i<=n;i++){s+=i;o.push(S(`i=${i}`,`<code>sum += ${i}</code> → <b>${s}</b>.`,[1,2],c,{labs:c.map(v=>"i="+v),cur:i-1,hit:range(0,i-2)},{i,sum:s}));}
   o.push(S("end",`<code>i &lt;= ${n}</code> fails at i = ${n+1}. Total <b>${s}</b>.`,[1],c,{labs:c.map(v=>"i="+v),hit:range(0,n-1)},{sum:s},String(s)));return o;}},
 prime:{n:"Flag + break (prime check)",use:"'Does any item satisfy…?', stop as soon as one does.",in:{k:"nums",d:"21",l:"n (2 to 20)"},code:["int prime = 1;","for (int i = 2; i < n; i++) {","    if (n % i == 0) { prime = 0; break; }","}"],
  make(x){const n=int(x,21,2,20);const c=n>2?range(2,n-1):[];let prime=1;const o=[];
   o.push(S("start",`Assume prime (flag = 1). Try every divisor from 2 to ${n-1}; one hit proves it is not prime.`,[0],c,{labs:c.map(v=>"i="+v)},{n,prime}));
   for(let i=2;i<n;i++){const r=n%i;if(r===0){prime=0;o.push(S(`i=${i}`,`${n} % ${i} = 0: a divisor! <code>prime = 0</code> and <code>break</code>: no need to check more.`,[1,2],c,{labs:c.map(v=>"i="+v),cur:i-2,dim:range(0,i-3)},{i,"n%i":0,prime}));break;}
    o.push(S(`i=${i}`,`${n} % ${i} = ${r}: not a divisor.`,[1,2],c,{labs:c.map(v=>"i="+v),cur:i-2,dim:range(0,i-3)},{i,"n%i":r,prime}));}
   o.push(S("result",prime?`No divisor found: <b>${n} is prime</b>.`:`<b>${n} is not prime</b>.`,[3],c,{labs:c.map(v=>"i="+v)},{prime},prime?"prime":"not prime"));return o;}},
 triangle:{n:"Nested loops (rows and columns)",use:"Star / number patterns: outer = rows, inner = columns.",in:{k:"nums",d:"4",l:"rows"},code:["for (int i = 1; i <= n; i++) {","    for (int j = 1; j <= i; j++)","        printf(\"*\");","    printf(\"\\n\");","}"],
  make(x){const n=int(x,4,1,6);let out="";const o=[];o.push(S("start",`The <b>outer</b> loop picks the row; the <b>inner</b> loop prints that row. Row i has i stars.`,[0],[],{},{n}));
   for(let i=1;i<=n;i++){out+="*".repeat(i)+"\n";o.push(S(`row ${i}`,`i = ${i}: the inner loop runs j = 1 … ${i} (${i} time${i>1?"s":""}), then <code>\\n</code> starts a new line.`,[0,1,2,3],[],{},{i,"stars":i},out));}
   o.push(S("end",`i = ${n+1}: the outer test fails. Total stars = ${n*(n+1)/2}.`,[0],[],{},{},out));return o;}},
 fib:{n:"Two variables moving forward (Fibonacci)",use:"Each value depends on the previous two.",in:{k:"nums",d:"7",l:"terms"},code:["int a = 0, b = 1;","for (int i = 0; i < n; i++) {","    printf(\"%d \", a);","    int c = a + b;","    a = b;  b = c;","}"],
  make(x){const n=int(x,7,2,10);let a=0,b=1;const ser=[];const o=[];o.push(S("start","a = 0, b = 1 are the first two terms.",[0],[],{},{a,b}));
   for(let i=0;i<n;i++){ser.push(a);const c=a+b;o.push(S(`term ${i+1}`,`Print a = <b>${a}</b>. c = ${a} + ${b} = ${c}. Then a takes b's value and b takes c.`,[1,2,3,4],ser.slice(),{cur:ser.length-1,labs:ser.map((_,k)=>"t"+(k+1))},{a:b,b:c,c},ser.join(" ")));a=b;b=c;}return o;}},
 arrsum:{n:"Accumulate over an array",use:"Total, average, product of all elements.",in:{k:"nums",d:"4 9 2 7 5",l:"array"},code:["int sum = 0;","for (int i = 0; i < n; i++)","    sum += a[i];"],
  make(x){const a=nums(x,[4,9,2,7,5]);let s=0;const o=[];o.push(S("start","sum = 0 before touching any element.",[0],a,{},{sum:0}));
   a.forEach((v,i)=>{s+=v;o.push(S(`i=${i}`,`<code>sum += a[${i}]</code> = ${s-v} + ${v} = <b>${s}</b>.`,[1,2],a,{cur:i,hit:range(0,i-1),tags:{[i]:"i"}},{i,sum:s}));});
   o.push(S("done",`Sum = <b>${s}</b>; average = ${s} / ${a.length} = ${(s/a.length).toFixed(2)} (use <code>(float)</code> to avoid integer division).`,[],a,{hit:range(0,a.length-1)},{sum:s},String(s)));return o;}},
 arrmax:{n:"Champion (largest of an array)",use:"Largest, smallest, best, worst.",in:{k:"nums",d:"4 9 2 7 5 8",l:"array"},code:["int max = a[0];","for (int i = 1; i < n; i++)","    if (a[i] > max)","        max = a[i];"],
  make(x){const a=nums(x,[4,9,2,7,5,8]);let m=a[0],mi=0;const o=[];o.push(S("start",`Take a[0] = <b>${m}</b> as the champion so far.`,[0],a,{hit:[0]},{max:m}));
   for(let i=1;i<a.length;i++){const up=a[i]>m;if(up){m=a[i];mi=i;}o.push(S(`i=${i}`,`a[${i}] = ${a[i]} ${up?`&gt; old max: <b>new champion</b>.`:`is not bigger: champion stays <b>${m}</b>.`}`,up?[1,2,3]:[1,2],a,{cur:i,hit:[mi],tags:{[i]:"i"}},{i,max:m}));}
   o.push(S("done",`Largest = <b>${m}</b> (at index ${mi}). For the smallest, flip <code>&gt;</code> to <code>&lt;</code>.`,[],a,{hit:[mi]},{max:m},String(m)));return o;}},
 search:{n:"Linear search",use:"'Is X present?', 'where is X?'.",in:{k:"nums",d:"4 9 2 7 5",l:"array"},in2:{d:"7",l:"search for"},code:["int found = -1;","for (int i = 0; i < n; i++)","    if (a[i] == key) { found = i; break; }"],
  make(x,y){const a=nums(x,[4,9,2,7,5]);const key=int(y,7,-999,999);let f=-1;const o=[];o.push(S("start",`Looking for <b>${key}</b>. found = -1 means "not found yet".`,[0],a,{},{key,found:-1}));
   for(let i=0;i<a.length;i++){const m=a[i]===key;o.push(S(`i=${i}`,`a[${i}] = ${a[i]} ${m?`== ${key}: <b>found</b> at index ${i}. <code>break</code> stops the search.`:`≠ ${key}.`}`,[1,2],a,{cur:i,dim:range(0,i-1),hit:m?[i]:[],tags:{[i]:"i"}},{i,found:m?i:-1}));if(m){f=i;break;}}
   o.push(S("result",f>=0?`Found at index <b>${f}</b>.`:`Checked everything: <b>not found</b> (-1).`,[],a,{hit:f>=0?[f]:[]},{found:f},String(f)));return o;}},
 arev:{n:"Two indices closing in (reverse)",use:"Reverse, palindrome, pair up first and last.",in:{k:"nums",d:"1 2 3 4 5",l:"array"},code:["int i = 0, j = n - 1;","while (i < j) {","    int t = a[i];","    a[i] = a[j];","    a[j] = t;","    i++; j--;","}"],
  make(x){return revSteps(nums(x,[1,2,3,4,5]),false,"i","j");}},
 freq:{n:"Frequency array (count each value)",use:"'How many times does each value / letter appear?'",in:{k:"nums",d:"1 3 1 0 3 1",l:"values 0 to 5"},code:["int f[6] = {0};","for (int i = 0; i < n; i++)","    f[a[i]]++;"],
  make(x){const a=nums(x,[1,3,1,0,3,1]).map(v=>Math.abs(v)%6);const f=[0,0,0,0,0,0];const L=range(0,5).map(k=>"f["+k+"]");const o=[];o.push(S("start","One counter per possible value, all 0. The value itself is the <b>index</b> of its counter.",[0],f.slice(),{labs:L},{a:a.join(" ")}));
   a.forEach((v,i)=>{f[v]++;o.push(S(`a[${i}]=${v}`,`a[${i}] = ${v}, so <code>f[${v}]++</code> → <b>${f[v]}</b>.`,[1,2],f.slice(),{labs:L,cur:v},{i,"a[i]":v}));});
   o.push(S("done",`Counts: ${f.map((c,k)=>k+"→"+c).join(", ")}.`,[],f.slice(),{labs:L,hit:f.map((c,k)=>c>0?k:-1).filter(k=>k>=0)},{},""));return o;}},
 countcond:{n:"Count with a condition",use:"'How many are even / above 50 / negative?'",in:{k:"nums",d:"4 9 12 7 15 3",l:"array"},in2:{d:"6",l:"greater than"},code:["int count = 0;","for (int i = 0; i < n; i++)","    if (a[i] > t)","        count++;"],
  make(x,y){const a=nums(x,[4,9,12,7,15,3]);const t=int(y,6,-999,999);let c=0;const hit=[];const o=[];o.push(S("start",`Count elements greater than ${t}. count = 0.`,[0],a,{},{t,count:0}));
   a.forEach((v,i)=>{const m=v>t;if(m){c++;hit.push(i);}o.push(S(`i=${i}`,`${v} &gt; ${t} is <b>${m}</b>.${m?` count = <b>${c}</b>.`:""}`,m?[1,2,3]:[1,2],a,{cur:i,hit:hit.slice(),tags:{[i]:"i"}},{i,count:c}));});
   o.push(S("done",`${c} element${c===1?"":"s"} greater than ${t}.`,[],a,{hit},{count:c},String(c)));return o;}},
 recfact:{n:"Recursion: factorial",use:"A problem made of a smaller copy of itself.",in:{k:"nums",d:"4",l:"n"},code:["int fact(int n) {","    if (n == 1) return 1;","    return n * fact(n - 1);","}"],make(x){return recSteps(int(x,4,1,6),"fact",fact,1);}},
 recsum:{n:"Recursion: sum 1..n",use:"Same shape as factorial: base case plus smaller call.",in:{k:"nums",d:"4",l:"n"},code:["int sum(int n) {","    if (n == 1) return 1;","    return n + sum(n - 1);","}"],make(x){return recSteps(int(x,4,1,6),"sum",rsum,1);}},
 swapptr:{n:"Change the caller's variables",use:"A function must modify its arguments (swap, update).",in:{k:"nums",d:"5 9",l:"x and y"},code:["void swap(int *a, int *b) {","    int t = *a;","    *a = *b;","    *b = t;","}"],
  make(x){const [X,Y]=nums(x,[5,9]).concat([0,0]);const L=["x","y"];let A=X,B=Y,t;const o=[];
   o.push(S("call",`<code>swap(&amp;x, &amp;y)</code> sends the <b>addresses</b>. a points to x, b points to y.`,[0],[A,B],{labs:L,tags:{0:"← a",1:"← b"}},{x:A,y:B,t:"??"}));
   t=A;o.push(S("t = *a",`<code>*a</code> follows the address to x: t = ${t}.`,[1],[A,B],{labs:L,hit:[0],tags:{0:"← a",1:"← b"}},{x:A,y:B,t}));
   A=B;o.push(S("*a = *b",`x (through a) becomes ${A}. <b>The caller's x really changed.</b>`,[2],[A,B],{labs:L,cur:0,tags:{0:"← a",1:"← b"}},{x:A,y:B,t}));
   B=t;o.push(S("*b = t",`y (through b) becomes ${B}. Swapped.`,[3],[A,B],{labs:L,hit:[0,1],tags:{0:"← a",1:"← b"}},{x:A,y:B,t}));return o;}},
 stat:{n:"static: remember between calls",use:"A function must keep a count or state across calls.",in:{k:"nums",d:"4",l:"calls"},code:["void count(void) {","    static int s = 0;   // kept","    int a = 0;          // reset","    s++; a++;","    printf(\"%d %d\\n\", s, a);","}"],
  make(x){const n=int(x,4,1,6);let s=0,out="";const o=[];o.push(S("start","<code>static s</code> is created <b>once</b>. The plain local <code>a</code> is created again on every call.",[],[s,0],{labs:["s (static)","a (local)"]},{}));
   for(let c=1;c<=n;c++){s++;out+=`${s} 1\n`;o.push(S(`call ${c}`,`Call ${c}: a starts again at 0 and becomes 1. s was ${s-1}, now <b>${s}</b>.`,[1,2,3,4],[s,1],{labs:["s (static)","a (local)"],hit:[0],cur:1},{call:c},out));}return o;}},
 walk:{n:"Walk until '\\0' (length)",use:"Visit every character of a string.",in:{k:"str",d:"Hello",l:"string"},code:["int i = 0;","while (s[i] != '\\0')","    i++;"],
  make(x){const s=str(x,"Hello");const c=chars(s);const o=[];o.push(S("start","i = 0. We don't know the length, so we stop at the terminator.",[0],c,{cur:0,tags:{0:"i"}},{i:0}));
   for(let i=0;i<s.length;i++)o.push(S(`i=${i}`,`<code>s[${i}]</code> is '${esc(s[i])}', not \\0: continue, i++.`,[1,2],c,{cur:i,hit:range(0,i-1),tags:{[i]:"i"}},{i:i+1}));
   o.push(S("end",`<code>s[${s.length}]</code> is <b>\\0</b>: the loop ends. Length = <b>${s.length}</b>.`,[1],c,{cur:s.length,hit:range(0,s.length-1),tags:{[s.length]:"i"}},{i:s.length},String(s.length)));return o;}},
 vowels:{n:"Count with a condition (vowels)",use:"Count letters of a kind: vowels, digits, capitals.",in:{k:"str",d:"Education",l:"text"},code:["int v = 0, c = 0;","for (i = 0; s[i] != '\\0'; i++) {","    char ch = tolower(s[i]);","    if (ch is a vowel) v++;","    else if (isalpha(ch)) c++;","}"],
  make(x){const s=str(x,"Education");const c=chars(s);let v=0,k=0;const hit=[],cm=[];const o=[];o.push(S("start","Two counters: v for vowels, c for consonants.",[0],c,{},{v,c:k}));
   for(let i=0;i<s.length;i++){const ch=s[i];const kind=isV(ch)?"v":/[a-z]/i.test(ch)?"c":"x";if(kind==="v"){v++;hit.push(i);}else if(kind==="c"){k++;cm.push(i);}
    o.push(S(`i=${i}`,`'${esc(ch)}' → ${kind==="v"?"a <b>vowel</b>":kind==="c"?"a <b>consonant</b>":"not a letter, skipped"}.`,kind==="v"?[2,3]:kind==="c"?[2,3,4]:[2,3,4],c,{cur:i,hit:hit.slice(),cmp:cm.slice(),tags:{[i]:"i"}},{v,c:k}));}
   o.push(S("done",`${v} vowels, ${k} consonants.`,[5],c,{hit,cmp:cm},{v,c:k},`${v} ${k}`));return o;}},
 palin:{n:"Palindrome (compare the ends)",use:"Symmetry checks, matching pairs.",in:{k:"str",d:"madam",l:"word"},code:["int ok = 1;","for (i = 0, j = len - 1; i < j; i++, j--)","    if (s[i] != s[j]) { ok = 0; break; }"],
  make(x){const s=str(x,"madam");const c=s.split("");let i=0,j=s.length-1,ok=1;const o=[];o.push(S("start",`i at the first letter, j at the last. Compare and move inward.`,[0,1],c,{cur:i,cmp:[j],tags:{[i]:"i",[j]:"j"}},{i,j,ok}));
   while(i<j){if(s[i]!==s[j]){ok=0;o.push(S(`${i} vs ${j}`,`'${esc(s[i])}' ≠ '${esc(s[j])}': mismatch. <code>ok = 0</code>, <code>break</code>.`,[2],c,{cmp:[i,j],tags:{[i]:"i",[j]:"j"}},{i,j,ok}));break;}
    o.push(S(`${i} vs ${j}`,`'${esc(s[i])}' = '${esc(s[j])}': match. Move both inward.`,[1,2],c,{hit:[i,j],tags:{[i]:"i",[j]:"j"}},{i:i+1,j:j-1,ok}));i++;j--;}
   o.push(S("result",ok?"No mismatch: <b>palindrome</b>.":"<b>Not a palindrome</b>.",[],c,{hit:ok?range(0,c.length-1):[]},{ok},ok?"palindrome":"not a palindrome"));return o;}},
 words:{n:"Flag for word boundaries (word count)",use:"Count groups: words, runs, streaks.",in:{k:"str",d:"I  love C",l:"sentence"},code:["int words = 0, inWord = 0;","for (i = 0; s[i] != '\\0'; i++) {","    if (s[i] != ' ') {","        if (!inWord) { words++; inWord = 1; }","    } else inWord = 0;","}"],
  make(x){const s=str(x,"I  love C");const c=chars(s);let w=0,inW=0;const hit=[];const o=[];o.push(S("start","A word <b>starts</b> where a letter follows a space. <code>inWord</code> remembers if we are inside one.",[0],c,{},{words:0,inWord:0}));
   for(let i=0;i<s.length;i++){const sp=s[i]===" ";let cap,hl;if(!sp&&!inW){w++;inW=1;hit.push(i);cap=`'${esc(s[i])}': a letter and we were outside a word: <b>new word</b> (${w}).`;hl=[2,3];}else if(!sp){cap=`'${esc(s[i])}': still inside the same word.`;hl=[2,3];}else{inW=0;cap="a space: we are outside a word now.";hl=[2,4];}
    o.push(S(`i=${i}`,cap,hl,c,{cur:i,hit:hit.slice(),tags:{[i]:"i"}},{words:w,inWord:inW}));}
   o.push(S("done",`${w} word${w===1?"":"s"}. Counting spaces would fail when there are several in a row.`,[],c,{hit},{words:w},String(w)));return o;}},
 upper:{n:"Change each character (uppercase)",use:"Edit a string in place: case, replace, encrypt.",in:{k:"str",d:"Hello c",l:"text"},code:["for (i = 0; s[i] != '\\0'; i++)","    if (s[i] >= 'a' && s[i] <= 'z')","        s[i] = s[i] - 32;"],
  make(x){const s=str(x,"Hello c");const A=chars(s);const hit=[];const o=[];o.push(S("start","Small letters are 97–122, capitals 65–90: always <b>32 apart</b>.",[0],A.slice(),{},{}));
   for(let i=0;i<s.length;i++){const low=s[i]>="a"&&s[i]<="z";if(low){A[i]=A[i].toUpperCase();hit.push(i);}o.push(S(`i=${i}`,low?`'${esc(s[i])}' (${s.charCodeAt(i)}) − 32 = ${s.charCodeAt(i)-32} → '${A[i]}'.`:`'${esc(s[i])}' is not a small letter: unchanged.`,low?[0,1,2]:[0,1],A.slice(),{cur:i,hit:hit.slice(),tags:{[i]:"i"}},{}));}
   o.push(S("done",`Result: <b>${esc(A.slice(0,s.length).join(""))}</b>.`,[],A.slice(),{hit},{},A.slice(0,s.length).join("")));return o;}},
 srev:{n:"Two pointers closing in (reverse string)",use:"Reverse or compare from both ends with l and r.",in:{k:"str",d:"Hello",l:"string"},code:["char *l = s, *r = s + strlen(s) - 1;","while (l < r) {","    char t = *l;","    *l = *r;","    *r = t;","    l++; r--;","}"],
  make(x){return revSteps(str(x,"Hello").split(""),true,"l","r");}},
 ptrsum:{n:"Walk an array with a pointer",use:"Visit elements by moving a pointer p instead of using a[i].",in:{k:"nums",d:"10 20 30 40 50",l:"array"},code:["int *p = a, sum = 0;","for (; p < a + n; p++)","    sum += *p;"],
  make(x){const a=nums(x,[10,20,30,40,50]);let s=0;const o=[];o.push(S("start","p holds the address of a[0].",[0],a,{cur:0,tags:{0:"p"}},{sum:0}));
   a.forEach((v,i)=>{s+=v;o.push(S(`p → a[${i}]`,`<code>*p</code> = <b>${v}</b>. sum = ${s}. Then <code>p++</code> moves to the next element.`,[1,2],a,{cur:i,hit:range(0,i-1),tags:{[i]:"p"}},{"*p":v,sum:s}));});
   o.push(S("end","p is now one past the end, so <code>p &lt; a + n</code> fails. Never dereference it.",[1],a,{hit:range(0,a.length-1)},{sum:s},String(s)));return o;}},
 heap:{n:"Allocate, use, free (dynamic memory)",use:"Size decided at run time: ask, check, use, free.",in:null,code:["int *p = malloc(3 * sizeof(int));","if (p == NULL) return 1;","p[0] = 7; p[1] = 8; p[2] = 9;","printf(\"%d\", p[1]);","free(p);","p = NULL;"],
  make(){const L=["p[0]","p[1]","p[2]"];const o=[];
   o.push(S("malloc","12 bytes are reserved on the <b>heap</b>. They hold garbage until you write.",[0],["??","??","??"],{labs:L,hit:[0,1,2]},{p:"→ block"}));
   o.push(S("NULL check","If malloc failed it would return NULL. We check <b>before</b> using the pointer.",[1],["??","??","??"],{labs:L,hit:[0,1,2]},{"p==NULL":"no"}));
   o.push(S("write","Use it like an array.",[2],[7,8,9],{labs:L,hit:[0,1,2]},{p:"→ block"}));
   o.push(S("read","<code>p[1]</code> reads 8.",[3],[7,8,9],{labs:L,cur:1},{p:"→ block"},"8"));
   o.push(S("free","The block goes back to the heap. <code>p</code> still holds the old address: a <b>dangling pointer</b>.",[4],["–","–","–"],{labs:L,dim:[0,1,2]},{p:"→ freed!"}));
   o.push(S("NULL","<code>p = NULL;</code> makes later mistakes harmless and testable.",[5],["–","–","–"],{labs:L,dim:[0,1,2]},{p:"NULL"}));return o;}},
 bsearch:{n:"Binary search (halve the range)",use:"Find a value in a SORTED array fast.",in:{k:"nums",d:"2 5 8 12 16 23 38 56",l:"sorted array"},in2:{d:"23",l:"search for"},code:["int low = 0, high = n - 1;","while (low <= high) {","    int mid = (low + high) / 2;","    if (a[mid] == key) { found = mid; break; }","    else if (a[mid] < key) low = mid + 1;","    else high = mid - 1;","}"],
  make(x,y){const a=nums(x,[2,5,8,12,16,23,38,56]).sort((p,q)=>p-q);const key=int(y,23,-999,999);let lo=0,hi=a.length-1,f=-1,c=0;const o=[];
   o.push(S("start",`Sorted array, looking for <b>${key}</b>. low = 0, high = ${hi}.`,[0],a,{},{low:lo,high:hi,found:-1}));
   while(lo<=hi){const mid=Math.floor((lo+hi)/2);c++;const dim=range(0,lo-1).concat(range(hi+1,a.length-1));
    o.push(S(`mid=${mid}`,`mid = (${lo} + ${hi}) / 2 = <b>${mid}</b>. a[${mid}] = ${a[mid]}.`,[1,2],a,{cur:mid,dim,tags:{[mid]:"mid"}},{low:lo,high:hi,mid}));
    if(a[mid]===key){f=mid;o.push(S("found",`${a[mid]} == ${key}: <b>found</b> at index ${mid} after ${c} comparison${c>1?"s":""}.`,[3],a,{hit:[mid]},{found:f},String(f)));return o;}
    if(a[mid]<key){o.push(S("right",`${a[mid]} &lt; ${key}: discard the left half. <code>low = ${mid+1}</code>.`,[4],a,{cmp:[mid],dim:range(0,mid)},{low:mid+1,high:hi}));lo=mid+1;}
    else{o.push(S("left",`${a[mid]} &gt; ${key}: discard the right half. <code>high = ${mid-1}</code>.`,[5],a,{cmp:[mid],dim:range(mid,a.length-1)},{low:lo,high:mid-1}));hi=mid-1;}}
   o.push(S("result",`low &gt; high: nothing is left. <b>Not found</b> (-1).`,[1],a,{dim:range(0,a.length-1)},{found:-1},"-1"));return o;}},
 bubble:{n:"Bubble sort (swap neighbours)",use:"Sort a small array; compare and swap adjacent items.",in:{k:"nums",d:"5 1 4 2 8",l:"array"},code:["for (int i = 0; i < n - 1; i++)","    for (int j = 0; j < n - 1 - i; j++)","        if (a[j] > a[j + 1])","            swap(a[j], a[j + 1]);"],
  make(x){const a=nums(x,[5,1,4,2,8]);const n=a.length;const o=[];o.push(S("start","Compare neighbours; the biggest value moves right on every pass.",[0],a.slice(),{},{}));
   for(let i=0;i<n-1;i++){for(let j=0;j<n-1-i;j++){const sw=a[j]>a[j+1];if(sw){const t=a[j];a[j]=a[j+1];a[j+1]=t;}
     o.push(S(`p${i+1} j${j}`,sw?`${a[j+1]} &gt; ${a[j]}: <b>swap</b>.`:`${a[j]} ≤ ${a[j+1]}: leave them.`,[1,2,sw?3:2],a.slice(),{cmp:[j,j+1],hit:range(n-i,n-1)},{i,j}));}}
   o.push(S("sorted","No more passes: sorted.",[0],a.slice(),{hit:range(0,n-1)},{},a.join(" ")));return o;}},
 selection:{n:"Selection sort (pick the smallest)",use:"Sort by repeatedly choosing the minimum of the rest.",in:{k:"nums",d:"5 1 4 2 8",l:"array"},code:["for (int i = 0; i < n - 1; i++) {","    int min = i;","    for (int j = i + 1; j < n; j++)","        if (a[j] < a[min]) min = j;","    swap(a[i], a[min]);","}"],
  make(x){const a=nums(x,[5,1,4,2,8]);const n=a.length;const o=[];o.push(S("start","Each round finds the smallest of the unsorted part and places it.",[0],a.slice(),{},{}));
   for(let i=0;i<n-1;i++){let m=i;for(let j=i+1;j<n;j++){if(a[j]<a[m])m=j;}
     o.push(S(`i=${i}`,`Smallest in positions ${i}..${n-1} is <b>${a[m]}</b> (index ${m}).`,[1,2,3],a.slice(),{cur:m,hit:range(0,i-1)},{i,min:m}));
     if(m!==i){const t=a[i];a[i]=a[m];a[m]=t;}o.push(S("place",m!==i?`Swap it into position ${i}.`:`Already in place.`,[4],a.slice(),{hit:range(0,i)},{i}));}
   o.push(S("sorted","Sorted.",[0],a.slice(),{hit:range(0,n-1)},{},a.join(" ")));return o;}},
 insertion:{n:"Insertion sort (slide into place)",use:"Sort like arranging cards; good for nearly sorted data.",in:{k:"nums",d:"5 1 4 2 8",l:"array"},code:["for (int i = 1; i < n; i++) {","    int key = a[i], j = i - 1;","    while (j >= 0 && a[j] > key) {","        a[j + 1] = a[j]; j--;","    }","    a[j + 1] = key;","}"],
  make(x){const a=nums(x,[5,1,4,2,8]);const n=a.length;const o=[];o.push(S("start","The left part is always sorted. Take the next value and slide it into place.",[0],a.slice(),{},{}));
   for(let i=1;i<n;i++){const key=a[i];let j=i-1;o.push(S(`key=${key}`,`Take <b>${key}</b> and compare leftwards.`,[1],a.slice(),{cur:i,hit:range(0,i-1)},{i,key}));
    while(j>=0&&a[j]>key){a[j+1]=a[j];o.push(S("shift",`${a[j]} &gt; ${key}: shift it right.`,[2,3],a.slice(),{cmp:[j,j+1]},{j,key}));j--;}
    a[j+1]=key;o.push(S("insert",`Place ${key} at index ${j+1}.`,[5],a.slice(),{hit:[j+1]},{key}));}
   o.push(S("sorted","Sorted.",[0],a.slice(),{hit:range(0,n-1)},{},a.join(" ")));return o;}},
 fileloop:{n:"Read a file until the end",use:"Total, count or search over everything in a file.",in:{k:"nums",d:"10 20 30 40",l:"numbers in the file"},code:["int x, sum = 0;","while (fscanf(fp, \"%d\", &x) == 1) {","    sum += x;","}","fclose(fp);"],
  make(x){const a=nums(x,[10,20,30,40]);let s=0;const o=[];o.push(S("start","Test the <b>return value</b> of the read, not <code>feof</code>.",[0],a,{},{sum:0}));
   a.forEach((v,i)=>{s+=v;o.push(S(`read ${v}`,`<code>fscanf</code> returns 1 (one number read), so the loop body runs. sum = ${s}.`,[1,2],a,{cur:i,dim:range(0,i-1)},{x:v,sum:s}));});
   o.push(S("EOF",`Nothing left: <code>fscanf</code> returns <b>EOF</b>, not 1, so the loop ends. sum = <b>${s}</b>.`,[1,3],a,{hit:range(0,a.length-1)},{sum:s},String(s)));return o;}},
 recbest:{n:"Best record (array of structures)",use:"Topper, highest salary, oldest person: pick the best record.",in:{k:"nums",d:"72 91 65 88",l:"marks of each student"},code:["int best = 0;","for (int i = 1; i < n; i++)","    if (s[i].marks > s[best].marks)","        best = i;","printf(\"%d\", s[best].roll);"],
  make(x){const a=nums(x,[72,91,65,88]);let b=0;const o=[];const L=a.map((_,i)=>"s["+i+"]");o.push(S("start",`Remember the <b>index</b> of the best record, not just the number. best = 0 (${a[0]}).`,[0],a,{labs:L,hit:[0]},{best:0}));
   for(let i=1;i<a.length;i++){const up=a[i]>a[b];if(up)b=i;o.push(S(`i=${i}`,`s[${i}].marks = ${a[i]} ${up?"is higher: best = "+i+".":"is not higher."}`,up?[1,2,3]:[1,2],a,{labs:L,cur:i,hit:[b]},{i,best:b}));}
   o.push(S("done",`Topper is record <b>${b}</b> with ${a[b]} marks. Use its other fields too: <code>s[best].roll</code>.`,[4],a,{labs:L,hit:[b]},{best:b},String(a[b])));return o;}},
};
window.LB_LIB=P;

/* ---------- engine ---------- */
function init(){
  const keys=window.LB_KEYS||[]; const sel=$("#lbSel"); if(!sel||!keys.length)return;
  keys.forEach(k=>sel.insertAdjacentHTML("beforeend",`<option value="${k}">${esc(P[k].n)}</option>`));
  $("#lbCards").innerHTML=keys.map(k=>`<button class="lbcard" data-p="${k}"><b>${esc(P[k].n)}</b><span>${esc(P[k].use)}</span></button>`).join("");
  const inA=$("#lbA"),inB=$("#lbB"),bw=$("#lbBw");
  function setCode(code){const pre=$("#lbCode");pre.textContent=code.join("\n");KIOT.highlight(pre);pre.classList.add("nums");}
  function build(){
    const p=P[sel.value]; $$cards();
    setCode(p.code);
    const old=$("#lbPlayer"),h=document.createElement("div");h.id="lbPlayer";old.replaceWith(h);
    const steps=p.make(inA.value,inB.value);
    KIOT.player(h,{code:$("#lbCode"),steps,auto:1400,render(i,s){draw($("#lbCells"),s.cells,s.o);tiles($("#lbVars"),s.vars);$("#lbOut").innerHTML=s.out!==""?`Output: <b>${esc(String(s.out))}</b>`:"";}});
  }
  function $$cards(){document.querySelectorAll("#lbCards .lbcard").forEach(b=>b.classList.toggle("on",b.dataset.p===sel.value));}
  function change(){
    const p=P[sel.value]; const hasIn=!!p.in;
    $("#lbInWrap").style.display=hasIn?"":"none";
    if(hasIn){$("#lbAl").textContent=p.in.l;inA.value=p.in.d;inA.style.width=(p.in.k==="str"?"200px":"170px");}
    bw.style.display=p.in2?"":"none"; if(p.in2){$("#lbBl").textContent=p.in2.l;inB.value=p.in2.d;}
    build();
  }
  sel.onchange=change; inA.oninput=build; inB.oninput=build;
  document.querySelectorAll("#lbCards .lbcard").forEach(b=>b.onclick=()=>{sel.value=b.dataset.p;change();$("#lbLab").scrollIntoView({behavior:"smooth",block:"center"});});
  change();
}
init();
})();
