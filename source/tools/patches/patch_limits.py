P='/home/claude/pn/playnest.html'
s=open(P).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:100],s.count(old)); s=s.replace(old,new)

# ---------- main screen: your groups (max 3, more on tap) ----------
rep('</svg></div>${cbLife()}<button class=tile','</svg></div>${cbLife()}${cbGroups()}<button class=tile')
rep('const cbLife=()=>{',r'''const cbGroups=()=>{const F=myFams(),codes=Object.keys(F).sort((a,b)=>(b==SY.code)-(a==SY.code)||String(F[a].fam.name).localeCompare(F[b].fam.name));if(!codes.length)return"";
  const sh=V.gall?codes:codes.slice(0,3);
  return`<div class=sbb><div class=sbt>👥 Your groups</div>${sh.map(c=>`<button class="btn l" style="text-align:left;display:flex;align-items:center;gap:10px;margin:6px 0;padding:10px 14px" onclick="ME?pickFam('${c}'):openTT()"><span style="font-size:24px">${gEm(F[c].fam)}</span><span style="flex:1;min-width:0"><b>${E(F[c].fam.name)}</b><br><small style="font-weight:600">${gTy(F[c].fam)} · ${(F[c].mem||[]).filter(x=>x.dob).length} joined</small></span>${c==SY.code&&DB.fam?"✓":"›"}</button>`).join("")}${codes.length>3?`<button class=back style="width:100%;text-align:center" onclick="V.gall=!V.gall;render()">${V.gall?"Show fewer ▴":"More groups you joined ("+(codes.length-3)+") ▾"}</button>`:""}</div>`};
const cbLife=()=>{''')
# lifetime board: max 3 groups when expanded
rep('''</summary>${codes.map(c=>{const r=famRows(F[c]),t=r.reduce((a,x)=>a+x.pt,0);''','''</summary>${(V.lgx?codes:codes.slice(0,3)).map(c=>{const r=famRows(F[c]),t=r.reduce((a,x)=>a+x.pt,0);''')
rep('''${r.map(LR).join("")}`}).join("")}${ALLF.err?''','''${r.map(LR).join("")}`}).join("")}${codes.length>3?`<button class=back style="width:100%;text-align:center" onclick="V.lgx=!V.lgx;render()">${V.lgx?"Show fewer ▴":"More groups ("+(codes.length-3)+") ▾"}</button>`:""}${ALLF.err?''')

# ---------- categories: 8 rows, then "More categories" ----------
rep('''if(a.length>1)h+=`<div class="chips fill">${a.map(x=>`<button class="chip ${x.id==c.id?"on":""}" onclick="V.ch='${x.id}';render()">${E(cn(x))}</button>`).join("")}</div>`;''',
    '''if(a.length>1)h+=`<div class="chips fill ${V.catx?"open":""}" data-rows=8>${a.map(x=>`<button class="chip ${x.id==c.id?"on":""}" onclick="V.ch='${x.id}';render()">${E(cn(x))}</button>`).join("")}</div><button class="back rowmore" style="width:100%;text-align:center;display:none" onclick="V.catx=!V.catx;render()"></button>`;''')
rep('''  const left=it.slice().sort((a,b)=>w.get(b)-w.get(a)),out=[];
  while(left.length){let room=W-w.get(left[0]);out.push(left.shift());for(let i=0;i<left.length;){if(w.get(left[i])+G<=room){room-=w.get(left[i])+G;out.push(left.splice(i,1)[0])}else i++}}
  out.forEach(e=>box.appendChild(e))})}''',
'''  const left=it.slice().sort((a,b)=>w.get(b)-w.get(a)),rows=[];
  while(left.length){let room=W-w.get(left[0]);const row=[left.shift()];for(let i=0;i<left.length;){if(w.get(left[i])+G<=room){room-=w.get(left[i])+G;row.push(left.splice(i,1)[0])}else i++}rows.push(row)}
  const mx=+box.dataset.rows||0,on=rows.findIndex(r=>r.some(e=>e.classList.contains("on")));if(mx&&on>=mx)rows.unshift(rows.splice(on,1)[0]);
  rows.forEach((r,ri)=>r.forEach(e=>{e.style.display=mx&&ri>=mx&&!box.classList.contains("open")?"none":"";box.appendChild(e)}));
  const mb=box.nextElementSibling;if(mb&&mb.classList.contains("rowmore")){const hid=mx&&rows.length>mx?rows.slice(mx).reduce((n,r)=>n+r.length,0):0;mb.style.display=hid?"":"none";mb.textContent=box.classList.contains("open")?"Fewer categories ▴":"More categories ("+hid+") ▾"}})}''')

# ---------- games (sub-categories): 3, then "More games" ----------
rep('DB.sub.filter(s=>s.t==c.t).forEach(s=>{const q=DB.qs.filter(x=>x.s==s.id)','const SB=DB.sub.filter(s=>s.t==c.t);SB.forEach((s,si)=>{if(si>=3&&!V.subx)return;const q=DB.qs.filter(x=>x.s==s.id)')
i=s.find('S.home=()=>');j=s.find("\n});\nh+=`<h2>Leaderboard</h2>",i)
assert j>i
s=s[:j]+'''\n});\nif(SB.length>3)h+=`<button class=back style="width:100%;text-align:center" onclick="V.subx=!V.subx;render()">${V.subx?"Fewer games ▴":"More games ("+(SB.length-3)+") ▾"}</button>`;'''+s[j+len('\n});'):]
# switching category closes the extra games list
rep('''onclick="V.ch='${x.id}';render()">${E(cn(x))}</button>`).join("")}</div><button class="back rowmore"''','''onclick="V.ch='${x.id}';V.subx=0;render()">${E(cn(x))}</button>`).join("")}</div><button class="back rowmore"''')
open(P,'w').write(s);print('ok')
