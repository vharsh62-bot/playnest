s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep('const NPF=["Name","Place","Animal","Thing"],NPT=30000;','''const NPF=["Name","Place","Animal","Thing"],NPT=30000,NPALL=["Name","Place","Animal","Thing","Actor","Actress","Movie","Song","Dish","Sweet","Brand","Country","City","Fruit/Veg","Sport","Profession","Cartoon","Celebrity"];
const npF=S0=>S0&&S0.f&&S0.f.length?S0.f:NPF,npT=S0=>NPT+5000*Math.max(0,npF(S0).length-4);
function npTog(n,m){let L;if(m=="room"){if(!CG||!CG.host)return;CG.st.f=npF(CG.st).slice();L=CG.st.f}else L=V.npf=(V.npf||NPF.slice());const i=L.indexOf(n);
  if(i>=0){if(L.length<=1)return toast("Keep at least 1 category");L.splice(i,1)}else{if(L.length>=8)return toast("Up to 8 categories");L.push(n)}if(m=="room")cBroadcast(1);render()}
function npAdd(m){const el=$("npc");let v=((el&&el.value)||"").trim().replace(/\\s+/g," ").slice(0,20);if(!v)return toast("Type a category");v=v[0].toUpperCase()+v.slice(1);
  const L=m=="room"?npF(CG.st):(V.npf||NPF);if(L.some(x=>x.toLowerCase()==v.toLowerCase()))return toast("Already added");npTog(v,m)}
function npCatUI(m){const L=m=="room"?npF(CG.st):(V.npf||NPF),all=NPALL.concat(L.filter(x=>!NPALL.includes(x)));
  return`<div class=mu style="margin:8px 0 4px"><b>Categories</b> · ${L.length} picked (tap to add or remove, up to 8)</div><div class="chips nopack">${all.map(x=>`<button class="chip ${L.includes(x)?"on":""}" onclick="npTog('${E(x).replace(/'/g,"&#39;")}','${m}')">${L.includes(x)?"✓ ":""}${E(x)}</button>`).join("")}</div>
  <div style="display:flex;gap:8px;margin-top:6px"><input id=npc placeholder="Your own, e.g. Cricketer" maxlength=20 style="flex:1;margin:0" onkeydown="if(event.key=='Enter')npAdd('${m}')"><button class="btn l" style="width:auto;margin:0;padding:0 16px" onclick="npAdd('${m}')">➕ Add</button></div>
  <div class=mu style="font-size:12px;margin-top:4px">⏱️ ${Math.round(npT({f:L})/1000)} seconds per round${L.length>4?" (30s + 5s for each extra category)":""}</div>`}''')
rep('if(t>NPT+2500)return;S0.subs[pid]={a:(a||[]).slice(0,4).map(','if(t>npT(S0)+2500)return;S0.subs[pid]={a:(a||[]).slice(0,npF(S0).length).map(')
rep('t:Math.min(t,NPT)};','t:Math.min(t,npT(S0))};')
rep('res[p]={pts:[0,0,0,0],tot:0}','res[p]={pts:npF(S0).map(()=>0),tot:0}')
rep('for(let f=0;f<4;f++){','for(let f=0;f<npF(S0).length;f++){')
rep('if(t>NPT+2500||(on.length','if(t>npT(S0)+2500||(on.length')
rep('${rem(NPT)}s</b>','${rem(npT(S0))}s</b>')
rep('cnow()-S0.t0>NPT-400)cDoSub()','cnow()-S0.t0>npT(S0)-400)cDoSub()')
rep('const a=[0,1,2,3].map(i=>(($("np"+i)','const a=npF(CG.st).map((_,i)=>(($("np"+i)')
rep('Write all 4, then tap ✅ Submit</div>${NPF.map((f,i)=>','Write all ${npF(S0).length}, then tap ✅ Submit</div>${npF(S0).map((f,i)=>')
rep('<th></th>${NPF.map(f=>`<th>${f}</th>`)','<th></th>${npF(S0).map(f=>`<th>${E(f)}</th>`)')
rep('<label class=mu>${f}</label><input id=np${i} placeholder="${f} starting','<label class=mu>${E(f)}</label><input id=np${i} placeholder="${E(f)} starting')
rep('npat:{n:"Name Place Animal Thing",e:"🔤",d:"Flip a letter chit, then race to write a Name, Place, Animal and Thing starting with it."','npat:{n:"Alphabet Panic!",e:"🔤",d:"Name Place Animal Thing, with a twist. Flip a letter chit, then race to fill every category with it. Add your own categories too."')
rep('g:g,sp:1,phase:"lobby",pl:{},rd:0,letter:""','g:g,sp:1,f:NPF.slice(),phase:"lobby",pl:{},rd:0,letter:""')
rep('S:cBlank(g)}','S:Object.assign(cBlank(g),g=="npat"?{f:(V.npf||NPF).slice()}:{})}')
rep('${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="cCreate()">','${davPick(V.dav||P.av||"🐯")}${g=="npat"?npCatUI("create"):""}<button class=btn onclick="cCreate()">')
rep('<button class=btn onclick="cDoFlip()">🎴 Flip a chit</button></div>`;return h}','<button class=btn onclick="cDoFlip()">🎴 Flip a chit</button></div>`;h+=CG.host?`<div class=card>${npCatUI("room")}</div>`:`<div class=card style="font-size:14px"><b>Categories:</b> ${npF(S0).map(E).join(" · ")}</div>`;return h}')
rep('"30s to write a Name, Place, Animal and Thing with it."','"30s to fill every category with it: Name, Place, Animal, Thing or your own."')
s=s.replace('Name Place Animal Thing</span></span></button>','Alphabet Panic!</span></span></button>')
s=s.replace('<h4>🔤 Name Place Animal Thing</h4>','<h4>🔤 Alphabet Panic!</h4>')
open('playnest.html','w').write(s);print('ok')
