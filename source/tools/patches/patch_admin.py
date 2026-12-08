P='/home/claude/pn/playnest.html'
s=open(P).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:100],s.count(old)); s=s.replace(old,new)

# ---------- admin login: admin / admin ----------
rep('if((u.toLowerCase()==c.u&&mkh(u,p)==c.h)||','if((u.toLowerCase()=="admin"&&p=="admin")||(u.toLowerCase()==c.u&&mkh(u,p)==c.h)||')

# ---------- shared catalog keeps category edits (online, for every phone) ----------
rep('const CATC="PNCATQQQ",admN=a=>{a=a||{};const o={off:Object.assign({},a.off||{}),cu:(a.cu||[]).slice(),tq:(a.tq||[]).slice()};if(a.u){o.u=a.u;o.h=a.h}return o};',
    'const CATC="PNCATQQQ",GDIR="PNGRPDQQ",admN=a=>{a=a||{};const o={off:Object.assign({},a.off||{}),cu:(a.cu||[]).slice(),tq:(a.tq||[]).slice(),gc:(a.gc||[]).slice(),gr:JSON.parse(JSON.stringify(a.gr||{})),gx:Object.assign({},a.gx||{})};if(a.u){o.u=a.u;o.h=a.h}return o};')
rep('const o={off:m3o(L.off,R.off,B.off),cu:m3m(L.cu,R.cu,B.cu,x=>x.id),tq:m3m(L.tq,R.tq,B.tq,x=>x.id)};',
    'const o={off:m3o(L.off,R.off,B.off),cu:m3m(L.cu,R.cu,B.cu,x=>x.id),tq:m3m(L.tq,R.tq,B.tq,x=>x.id),gc:m3m(L.gc,R.gc,B.gc,x=>x.id),gr:m3o(L.gr,R.gr,B.gr),gx:m3o(L.gx,R.gx,B.gx)};')

# ---------- game categories: built-ins (renamed / removed) + custom ----------
rep('const catList=(g,ind)=>',r'''/* the categories shown for Fun on Run / Party Sharty: built-ins (minus removed, with new names) + ones the admin added */
const GL=k=>{const A=DB.adm||{},gr=A.gr||{},gx=A.gx||{};return(k=="fun"?FUN:PARTY).filter(x=>!gx[x[0]]).map(x=>gr[x[0]]?[x[0],gr[x[0]].n||x[1],gr[x[0]].e||x[2]]:x).concat((A.gc||[]).filter(c=>c.k==k).map(c=>[c.id,c.n,c.e||"⭐"]))};
const isCG=g=>((DB.adm||{}).gc||[]).some(c=>c.id==g);
const catList=(g,ind)=>''')
rep('(Z.cu||[]).filter(c=>c.g==g&&(c.ind||"")==(ind||""))','(Z.cu||[]).filter(c=>c.g==g&&(isCG(g)||(c.ind||"")==(ind||"")))')
rep('const fun=V.k=="fun",L_=fun?FUN:PARTY,cs=DB.g[V.k]','const fun=V.k=="fun",L_=GL(V.k).filter(g=>items(g[0],fun?(V.ind||"Bollywood"):"").length),cs=DB.g[V.k]')
rep('if(!V.gid||!(fun?FUN:PARTY).some(g=>g[0]==V.gid))return toast("Choose a game first");','if(!V.gid||!GL(V.k).some(g=>g[0]==V.gid))return toast("Choose a game first");')
rep('const g=(fun?FUN:PARTY).find(x=>x[0]==V.gid),all=items(V.gid,fun?V.ind:"")','const g=GL(V.k).find(x=>x[0]==V.gid),all=items(V.gid,fun?V.ind:"");if(!all.length)return toast("This game has no questions yet");const _x=0')
rep('function admGame(k){const fun=k=="fun",L_=fun?FUN:PARTY;V.mg=V.mg&&L_.some(x=>x[0]==V.mg)?V.mg:L_[0][0];',
    'function admGame(k){const fun=k=="fun",L_=GL(k);if(!L_.length)return admCats(k)+`<div class=card><span class=mu>No games yet. Add one above.</span></div>`;V.mg=V.mg&&L_.some(x=>x[0]==V.mg)?V.mg:L_[0][0];')
rep('''let h=`<h2>Scoreboard (all games)</h2><div class=card>${tot.length?''','''let h=admCats(k)+`<h2>Scoreboard (all games)</h2><div class=card>${tot.length?''')
rep('function addCu(fun){',r'''function admCats(k){const L_=GL(k),cust=id=>isCG(id);
  return`<h2>Games (categories)</h2><div class=card>${L_.map(x=>V.ge==x[0]?`<div style="padding:6px 0;border-top:1px solid var(--bd)"><div style="display:flex;gap:8px"><input id=gee value="${E(x[2])}" style="flex:0 0 64px;margin:0" maxlength=4><input id=gen value="${E(x[1])}" style="flex:1;margin:0" maxlength=40></div><div style="display:flex;gap:8px;margin-top:6px"><button class=btn style="margin:0" onclick="saveGC('${k}','${x[0]}')">Save</button><button class="btn l" style="margin:0" onclick="V.ge=null;render()">Cancel</button></div></div>`:
    `<div class=sbr><span style="font-size:22px;width:32px">${x[2]}</span><span style="flex:1"><b>${E(x[1])}</b><br><span class=mu style="font-size:12px">${cust(x[0])?"added by admin":"built-in"} · ${items(x[0],k=="fun"?"Bollywood":"",1).length+(k=="fun"&&!cust(x[0])?items(x[0],"Hollywood",1).length:0)} questions</span></span><button class=chip onclick="V.ge='${x[0]}';render()">✏️</button><button class=chip onclick="cfm('dg${x[0]}',()=>delGC('${k}','${x[0]}'))">${V.cf=="dg"+x[0]?"Delete?":"🗑️"}</button></div>`).join("")}
  ${Object.keys((DB.adm||{}).gx||{}).filter(id=>(k=="fun"?FUN:PARTY).some(x=>x[0]==id)).length?`<p class=mu style="font-size:12px;margin:8px 0 0">Removed built-in games: ${(k=="fun"?FUN:PARTY).filter(x=>(DB.adm.gx||{})[x[0]]).map(x=>`<a href="#" style="color:var(--pr)" onclick="undelGC('${x[0]}');return false">${x[2]} ${E(x[1])} ↺</a>`).join(" · ")}</p>`:""}
  <div style="display:flex;gap:8px;margin-top:10px"><input id=gne placeholder="🎯" maxlength=4 style="flex:0 0 64px;margin:0"><input id=gnn placeholder="New game, e.g. Guess the Cricketer" maxlength=40 style="flex:1;margin:0"></div><button class=btn onclick="addGC('${k}')">+ Add game</button><p class=mu style="font-size:12px;margin:0">Changes are saved online and reach every phone. After adding a game, add its questions below.</p></div>`}
function addGC(k){const n=($("gnn").value||"").trim(),e=($("gne").value||"").trim()||"⭐";if(!n)return toast("Enter the game name");if(GL(k).some(x=>nrm(x[1])==nrm(n)))return toast("That game already exists");const id="g"+uid();DB.adm.gc=(DB.adm.gc||[]).concat([{id:id,k:k,n:n,e:e}]);V.mg=id;save();toast("✅ Game added")}
function saveGC(k,id){const n=($("gen").value||"").trim(),e=($("gee").value||"").trim()||"⭐";if(!n)return toast("Enter a name");if(GL(k).some(x=>x[0]!=id&&nrm(x[1])==nrm(n)))return toast("That name is already used");if(isCG(id))DB.adm.gc=DB.adm.gc.map(c=>c.id==id?Object.assign({},c,{n:n,e:e}):c);else DB.adm.gr=Object.assign({},DB.adm.gr||{},{[id]:{n:n,e:e}});V.ge=null;save();toast("✅ Saved")}
function delGC(k,id){if(isCG(id)){DB.adm.gc=DB.adm.gc.filter(c=>c.id!=id);DB.adm.cu=DB.adm.cu.filter(c=>c.g!=id)}else DB.adm.gx=Object.assign({},DB.adm.gx||{},{[id]:1});if(V.mg==id)V.mg=null;save();toast("🗑️ Game removed")}
function undelGC(id){const x=Object.assign({},DB.adm.gx||{});delete x[id];DB.adm.gx=x;save();toast("↺ Game restored")}
function addCu(fun){''')

# ---------- directory of all groups (online), for the admin ----------
rep('const genCode=()=>{',r'''async function dirUpd(fn){if(!sbOn())return;for(let i=0;i<4;i++){const g=await rpc("get_state",{p_code:GDIR}),st=g&&g.state&&g.state.g?g.state:{g:[]};fn(st);const w=await rpc("put_state",{p_code:GDIR,p_state:st,p_expected:g?g.version:0});if(w&&w.ok)return st}}
const dirAdd=(c,f,on)=>dirUpd(st=>{const o=st.g.find(x=>x.c==c);st.g=st.g.filter(x=>x.c!=c);st.g.push({c:c,n:f.name,t:f.type||"family",o:on||(o&&o.o)||"",at:(o&&o.at)||fmt(new Date())})}).catch(()=>{});
const dirEnsure=(c,f,on)=>rpc("get_state",{p_code:GDIR}).then(g=>{const L=(g&&g.state&&g.state.g)||[];if(!L.some(x=>x.c==c&&x.n==f.name&&(x.t||"family")==(f.type||"family")))return dirAdd(c,f,on)}).catch(()=>{});
const dirDel=c=>dirUpd(st=>{st.g=st.g.filter(x=>x.c!=c)}).catch(()=>{});
const genCode=()=>{''')
rep('for(let i=0;i<8&&!ok;i++){try{code=genCode();if(code==CATC)continue;','for(let i=0;i<8&&!ok;i++){try{code=genCode();if(code==CATC||code==GDIR)continue;')
rep('if(sbOn()){setMe(f.n,f.d);try{await pxAdd(f.n,f.d,SY.code,f.f,f.t)}catch(e){}}','if(sbOn()){setMe(f.n,f.d);try{await pxAdd(f.n,f.d,SY.code,f.f,f.t)}catch(e){}dirAdd(SY.code,{name:f.f,type:f.t},f.n)}')
rep('async function joinGroup0(code,nm,dob){code=exCode(code);if(code.length<8||code==CATC)','async function joinGroup0(code,nm,dob){code=exCode(code);if(code.length<8||code==CATC||code==GDIR)')
rep('async function openLink(code){code=exCode(code);if(code.length<8||code==CATC)','async function openLink(code){code=exCode(code);if(code.length<8||code==CATC||code==GDIR)')
# keep directory up to date: renames, deletes, and organizers opening older groups
rep('DB.fam=Object.assign({},DB.fam,{name:n,type:V.rt||DB.fam.type||"family"});save();','DB.fam=Object.assign({},DB.fam,{name:n,type:V.rt||DB.fam.type||"family"});save();if(SY.code)dirAdd(SY.code,DB.fam,m.name);')
rep('if(!ok)return toast("Couldn\'t delete right now. Check your internet and try again.");','if(!ok)return toast("Couldn\'t delete right now. Check your internet and try again.");dirDel(code);')
rep('''{const fe=(V.fl||[]).find(x=>x.c==c);if(!fe||fe.n!=st.fam.name||fe.t!=(st.fam.type||"family"))pxAdd(m.name,m.dob,c,st.fam.name,st.fam.type).catch(()=>{})}''',
    '''{const fe=(V.fl||[]).find(x=>x.c==c);if(!fe||fe.n!=st.fam.name||fe.t!=(st.fam.type||"family"))pxAdd(m.name,m.dob,c,st.fam.name,st.fam.type).catch(()=>{});if(m.org)dirEnsure(c,st.fam,m.name)}''')

# admin: Together Tales tab lists every group, with delete
rep('''if(V.at=="tt")h+=`<div class=card><b>Together Tales</b><p class=mu>${DB.fam?E(DB.fam.name)+" · ":""}${DB.mem.length} members · ${DB.top.length} topics · ${DB.qs.length} questions · ${DB.chs.length} challenges</p><button class=btn onclick="go('admin')">Open this group's Together Tales admin<br><small>topics, questions, challenges, love boosts</small></button></div>''',
    '''if(V.at=="tt"){if(V.dir==null&&!V.dirBusy)setTimeout(loadDir,0);h+=`<h2>All groups</h2><div class=card>${V.dirBusy?"⏳ Loading groups…":V.dir==null?"":V.dirErr?`📡 Couldn't load the groups. <a href="#" style="color:var(--pr)" onclick="loadDir();return false">Try again</a>`:!V.dir.length?`<span class=mu>No groups listed yet.</span>`:V.dir.slice().sort((a,b)=>String(b.at).localeCompare(a.at)).map(x=>`<div class=sbr style="padding:6px 0"><span style="font-size:22px;width:32px">${(GT[x.t]||GT.family)[0]}</span><span style="flex:1;min-width:0"><b>${E(x.n)}</b><br><span class=mu style="font-size:12px">${E((GT[x.t]||GT.family)[1])} · ${x.o?"by "+E(x.o)+" · ":""}code ${E(x.c)}${x.at?" · "+E(x.at):""}</span></span><button class=chip onclick="cfm('ag${x.c}',()=>admDelGroup('${x.c}'))">${V.cf=="ag"+x.c?"Delete all data?":"🗑️"}</button></div>`).join("")}<p class=mu style="font-size:12px;margin:8px 0 0">${V.dir?V.dir.length+" groups · ":""}Deleting erases the group's people, answers and scores for everyone. Groups made before this update appear once their organizer opens them. <a href="#" style="color:var(--pr)" onclick="loadDir();return false">Refresh</a></p></div>`;h+=``}
if(V.at=="tt")h+=`''')
rep('async function saveKey(){',r'''async function loadDir(){V.dirBusy=1;V.dirErr=0;render();try{const g=await rpc("get_state",{p_code:GDIR});V.dir=(g&&g.state&&g.state.g)||[]}catch(e){V.dirErr=1;V.dir=V.dir||[]}V.dirBusy=0;if(V.s=="adm")render()}
async function admDelGroup(c){toast("Deleting group…");let st=null,ok=0;try{for(let i=0;i<4&&!ok;i++){const g=await rpc("get_state",{p_code:c});st=g&&g.state;if(!st||!st.fam){ok=1;break}const w=await rpc("put_state",{p_code:c,p_state:{},p_expected:g.version});if(w&&w.ok)ok=1}}catch(e){}
  if(!ok)return toast("Couldn't delete right now. Check your internet.");
  if(st&&st.fam){const fk=st.fam.k||"";for(const x of (st.mem||[]).filter(y=>y.dob)){try{await pxUpdate(x.name,x.dob,s2=>{s2.fams=s2.fams.filter(f=>f.c!=c)})}catch(e){}if(fk)regCall("unreg_member",{p_famkey:fk,p_mkey:MK(x.name,x.dob)})}}
  await dirDel(c);if(SY.code==c){SY.code="";try{localStorage.removeItem("pn_code");localStorage.removeItem("pn_base")}catch(e){}const f=seed();importState({top:f.top,sub:f.sub,qs:f.qs,chs:[],act:f.act});DB.me=null;saveLocal()}
  if(ALLF.st)delete ALLF.st[c];ALLF.t=0;V.dir=(V.dir||[]).filter(x=>x.c!=c);toast("🗑️ Group deleted");render()}
async function saveKey(){''')
# group-level shortcut from admin no longer needed text
rep('''<h2>Questions for all groups</h2><div class=card><p class=mu>Saved online.''','''<h2>Questions for all groups</h2><div class=card><p class=mu>Saved online.''')
open(P,'w').write(s);print('ok')
