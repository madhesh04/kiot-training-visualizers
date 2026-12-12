const fa=(s,def)=>parseNums(s,def,12);
/* ===== search & sort labs ===== */
function row(arr,o){ const host=document.createElement("div"); bars(host,arr,o); return host.innerHTML; }
function barsView(arr,o,extra){ return h=>{ const d=document.createElement("div"); bars(d,arr,o); h.innerHTML=`<div class="bars">${d.innerHTML}</div>`+(extra?`<div class="eqline" style="margin-top:8px">${extra}</div>`:""); }; }
const sortedCopy=a=>[...a].sort((x,y)=>x-y);
lab("sr",{
 lin:{name:"Linear search",b:true,bl:"target",al:"array",def:["8 3 7 1 9 4","9"],auto:1000,code:"for (int i = 0; i < n; i++) {\n    if (a[i] == key) {\n        pos = i;\n        break;\n    }\n}",steps(A,B){
   const a=fa(A,[8,3,7,1,9,4]), k=+B; const S=[{label:"start",cap:`Look for <b>${k}</b>. Check each element from the left.`,hl:[0],view:barsView(a,{},""),vars:{key:k,i:"-",compares:0}}];
   for(let i=0;i<a.length;i++){ const eq=a[i]===k; S.push({label:`i=${i}`,cap:`<code>a[${i}] == ${k}</code>? ${a[i]} vs ${k}: <b>${eq?"yes":"no"}</b>.`,hl:[0,1],view:barsView(a,{cmp:[i],hit:eq?[i]:[],dim:range(0,i-1)},""),vars:{key:k,i,compares:i+1}});
     if(eq){ S.push({label:"found",cap:`Found at index <b>${i}</b> after ${i+1} comparison${i?"s":""}.`,hl:[2,3],view:barsView(a,{hit:[i]},`Found at index ${i}`),vars:{pos:i,compares:i+1}}); return S; } }
   S.push({label:"not found",cap:`Reached the end after <b>${a.length}</b> comparisons: not in the array.`,hl:[0],view:barsView(a,{dim:range(0,a.length-1)},"Not found"),vars:{pos:-1,compares:a.length}}); return S; }},
 bin:{name:"Binary search (sorted)",b:true,bl:"target",al:"array (auto-sorted)",def:["2 5 8 12 16 23 38 56","23"],auto:1300,code:"int low = 0, high = n - 1;\nwhile (low <= high) {\n    int mid = (low + high) / 2;\n    if (a[mid] == key) { pos = mid; break; }\n    else if (a[mid] < key) low = mid + 1;\n    else high = mid - 1;\n}",steps(A,B){
   const a=sortedCopy(fa(A,[2,5,8,12,16,23,38,56])), k=+B; return binSteps(a,k); }},
 bad:{name:"Binary on UNSORTED array",b:true,bl:"target",al:"array (not sorted!)",def:["9 3 7 1 8 2 6","1"],auto:1300,code:"int low = 0, high = n - 1;\nwhile (low <= high) {\n    int mid = (low + high) / 2;\n    if (a[mid] == key) { pos = mid; break; }\n    else if (a[mid] < key) low = mid + 1;\n    else high = mid - 1;\n}",steps(A,B){
   const a=fa(A,[9,3,7,1,8,2,6]), k=+B; const S=binSteps(a,k); const inArr=a.includes(k); const last=S[S.length-1];
   if(inArr&&last.vars.pos===-1) last.cap+=` <span class="warnline">But ${k} IS in the array: binary search needs sorted data.</span>`; return S; }},
});
function binSteps(a,k){ const S=[]; let low=0,high=a.length-1,c=0;
  S.push({label:"start",cap:`Search <b>${k}</b>. low = 0, high = ${high}.`,hl:[0],view:barsView(a,{},""),vars:{low,high,mid:"-",compares:0}});
  while(low<=high){ const mid=Math.floor((low+high)/2); c++;
    const out=[...range(0,low-1),...range(high+1,a.length-1)];
    S.push({label:`mid=${mid}`,cap:`mid = (${low} + ${high}) / 2 = <b>${mid}</b>. Compare <code>a[${mid}]</code> = ${a[mid]} with ${k}.`,hl:[1,2],view:barsView(a,{cur:mid,dim:out},""),vars:{low,high,mid,compares:c}});
    if(a[mid]===k){ S.push({label:"found",cap:`Equal: found at index <b>${mid}</b> in ${c} comparison${c>1?"s":""}.`,hl:[3],view:barsView(a,{hit:[mid]},`Found at index ${mid}`),vars:{pos:mid,compares:c}}); return S; }
    if(a[mid]<k){ S.push({label:"go right",cap:`${a[mid]} &lt; ${k}: the target is on the right. <code>low = ${mid+1}</code>.`,hl:[4],view:barsView(a,{cmp:[mid],dim:range(0,mid)},""),vars:{low:mid+1,high,compares:c}}); low=mid+1; }
    else { S.push({label:"go left",cap:`${a[mid]} &gt; ${k}: the target is on the left. <code>high = ${mid-1}</code>.`,hl:[5],view:barsView(a,{cmp:[mid],dim:range(mid,a.length-1)},""),vars:{low,high:mid-1,compares:c}}); high=mid-1; } }
  S.push({label:"not found",cap:`low &gt; high: the range is empty. <b>${k}</b> is not found (${c} comparisons).`,hl:[1],view:barsView(a,{dim:range(0,a.length-1)},"Not found"),vars:{pos:-1,compares:c}}); return S; }

function sortSteps(kind,a0){ const a=[...a0], n=a.length, S=[]; let cmp=0,sw=0; const snap=(o,ex)=>barsView([...a],o,ex);
  const V=()=>({compares:cmp,swaps:sw});
  S.push({label:"start",cap:"Unsorted array.",hl:[0],view:snap({}),vars:V()});
  if(kind==="bubble"){
    for(let i=0;i<n-1;i++){ let swapped=false;
      for(let j=0;j<n-1-i;j++){ cmp++;
        S.push({label:`p${i+1} j=${j}`,cap:`Pass ${i+1}: compare <code>a[${j}]</code>=${a[j]} and <code>a[${j+1}]</code>=${a[j+1]}.`,hl:[1,2],view:snap({cmp:[j,j+1],sorted:range(n-i,n-1)}),vars:{...V(),i,j}});
        if(a[j]>a[j+1]){ [a[j],a[j+1]]=[a[j+1],a[j]]; sw++; swapped=true; S.push({label:"swap",cap:`${a[j+1]} &gt; ${a[j]}: <b>swap</b>.`,hl:[3],view:snap({cur:j+1,sorted:range(n-i,n-1)}),vars:{...V(),i,j}}); } }
      S.push({label:`end p${i+1}`,cap:`End of pass ${i+1}: <b>${a[n-1-i]}</b> is now in its final place.`,hl:[0],view:snap({sorted:range(n-1-i,n-1)}),vars:{...V(),i}});
      if(!swapped){ S.push({label:"early exit",cap:"No swap in this pass: the array is already sorted, so we can stop.",hl:[0],view:snap({sorted:range(0,n-1)}),vars:V()}); return S; } }
  } else if(kind==="selection"){
    for(let i=0;i<n-1;i++){ let m=i;
      S.push({label:`i=${i}`,cap:`Find the smallest value in positions ${i}..${n-1}. Assume <code>a[${i}]</code>=${a[i]} for now.`,hl:[0,1],view:snap({cur:i,sorted:range(0,i-1)}),vars:{...V(),i,min:m}});
      for(let j=i+1;j<n;j++){ cmp++; const better=a[j]<a[m]; if(better) m=j;
        S.push({label:`j=${j}`,cap:`Compare ${a[j]} with the smallest so far (${a[m]===a[j]&&better?"new smallest!":a[m]}).`,hl:[2,3],view:snap({cur:m,cmp:[j],sorted:range(0,i-1)}),vars:{...V(),i,j,min:m}}); }
      if(m!==i){ [a[i],a[m]]=[a[m],a[i]]; sw++; }
      S.push({label:"place",cap:m!==i?`Swap the smallest (${a[i]}) into position ${i}.`:`${a[i]} is already in place.`,hl:[4],view:snap({sorted:range(0,i)}),vars:{...V(),i,min:m}}); }
  } else {
    for(let i=1;i<n;i++){ const key=a[i]; let j=i-1;
      S.push({label:`key=${key}`,cap:`Take <b>${key}</b> (index ${i}) and slide it left into the sorted part.`,hl:[0],view:snap({cur:i,sorted:range(0,i-1)}),vars:{...V(),i,key}});
      while(j>=0){ cmp++; if(a[j]>key){ a[j+1]=a[j]; sw++; S.push({label:"shift",cap:`${a[j+1]} &gt; ${key}: shift it one place right.`,hl:[1,2],view:snap({cmp:[j,j+1],sorted:range(0,i)}),vars:{...V(),j,key}}); j--; } else break; }
      a[j+1]=key; S.push({label:"insert",cap:`Drop ${key} into position ${j+1}.`,hl:[3],view:snap({hit:[j+1],sorted:range(0,i)}),vars:{...V(),key}}); }
  }
  S.push({label:"sorted",cap:`Sorted: ${a.join(" ")}. ${cmp} comparisons, ${sw} ${kind==="insertion"?"shifts":"swaps"}.`,hl:[0],view:snap({sorted:range(0,n-1)},a.join(" ")),vars:V()}); return S; }
const SC={
 bubble:"for (int i = 0; i < n - 1; i++)\n    for (int j = 0; j < n - 1 - i; j++)\n        if (a[j] > a[j + 1]) {\n            int t = a[j]; a[j] = a[j+1]; a[j+1] = t;\n        }",
 selection:"for (int i = 0; i < n - 1; i++) {\n    int min = i;\n    for (int j = i + 1; j < n; j++)\n        if (a[j] < a[min]) min = j;\n    int t = a[i]; a[i] = a[min]; a[min] = t;\n}",
 insertion:"for (int i = 1; i < n; i++) {\n    int key = a[i], j = i - 1;\n    while (j >= 0 && a[j] > key) {\n        a[j + 1] = a[j]; j--;\n    }\n    a[j + 1] = key;\n}"};
lab("so",{
 bubble:{name:"Bubble sort",def:["5 1 4 2 8 3"],auto:900,code:SC.bubble,steps:A=>sortSteps("bubble",fa(A,[5,1,4,2,8,3]).slice(0,9))},
 selection:{name:"Selection sort",def:["5 1 4 2 8 3"],auto:1000,code:SC.selection,steps:A=>sortSteps("selection",fa(A,[5,1,4,2,8,3]).slice(0,9))},
 insertion:{name:"Insertion sort",def:["5 1 4 2 8 3"],auto:1000,code:SC.insertion,steps:A=>sortSteps("insertion",fa(A,[5,1,4,2,8,3]).slice(0,9))},
});
/* ===== race ===== */
function raceUpdate(){ const a=parseNums($("#rcA").value,[9,3,7,1,8,2,6,5],14);
  const R=["bubble","selection","insertion"].map(k=>{ const S=sortSteps(k,a); const v=S[S.length-1].vars; return [k,v.compares,v.swaps]; });
  const best=Math.min(...R.map(r=>r[1]));
  $("#rcTab").innerHTML=`<tr><th>sort</th><th>comparisons</th><th>swaps / shifts</th></tr>`+R.map(r=>`<tr class="${r[1]===best?"hit":""}"><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td></tr>`).join("");
  const n=a.length; const isSorted=a.every((v,i)=>!i||a[i-1]<=v);
  $("#rcNote").innerHTML=`n = <b>${n}</b>. n² = ${n*n}. `+(isSorted?"Already sorted: insertion and bubble (with early exit) finish in about n comparisons; selection still does n²/2.":"Selection sort always makes about n(n−1)/2 comparisons but very few swaps. Insertion sort shifts values instead."); }
$("#rcA").oninput=raceUpdate; raceUpdate();
$("#rcSorted").onclick=()=>{ const a=sortedCopy(parseNums($("#rcA").value,[1,2,3],14)); $("#rcA").value=a.join(" "); raceUpdate(); };
$("#rcRev").onclick=()=>{ const a=sortedCopy(parseNums($("#rcA").value,[1,2,3],14)).reverse(); $("#rcA").value=a.join(" "); raceUpdate(); };
function bgUpdate(){ const n=+$("#bgN").value; $("#bgNv").textContent=n;
  const L=[["O(1)",1],["O(log n)",Math.ceil(Math.log2(n))],["O(n)",n],["O(n log n)",Math.round(n*Math.log2(n))],["O(n²)",n*n]]; const mx=n*n;
  $("#bgTab").innerHTML=`<tr><th>growth</th><th>steps</th><th></th></tr>`+L.map(r=>`<tr><td>${r[0]}</td><td>${r[1].toLocaleString()}</td><td style="width:50%"><div style="height:10px;border-radius:5px;background:var(--accent);width:${Math.max(1,r[1]/mx*100)}%"></div></td></tr>`).join("");
  $("#bgNote").innerHTML=`With n = <b>${n}</b>, linear search takes up to ${n} steps, binary search only <b>${Math.ceil(Math.log2(n))}</b>.`; }
$("#bgN").oninput=bgUpdate; bgUpdate();
