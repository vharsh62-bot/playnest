P='/home/claude/pn/playnest.html'
s=open(P).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:100],s.count(old)); s=s.replace(old,new)

# ---------- deleted built-in questions stay deleted; edited ones aren't re-added ----------
rep('x[2].forEach(q=>{if(!DB.qs.some(z=>z.s==sb.id&&z.q==q)){DB.qs.push({id:hid("q",sb.id+"|"+q),s:sb.id,q:q,o:DEF,p:10});ch=1}})',
    'x[2].forEach(q=>{const qid=hid("q",sb.id+"|"+q);if(!DB.qs.some(z=>z.id==qid||(z.s==sb.id&&z.q==q))&&!XQ().includes(qid)){DB.qs.push({id:qid,s:sb.id,q:q,o:DEF,p:10});ch=1}})')
rep('const qid=hid("q",sid+"|"+x.q);if(!DB.qs.some(y=>y.id==qid)){','const qid=hid("q",sid+"|"+x.q);if(!DB.qs.some(y=>y.id==qid)&&!XQ().includes(qid)){')
rep('function ensureCat(){','const XQ=()=>((DB.fam&&DB.fam.xq)||[]);\nfunction ensureCat(){')
# games with no questions left are not shown
rep('const SB=DB.sub.filter(s=>s.t==c.t);','const SB=DB.sub.filter(s=>s.t==c.t&&DB.qs.some(q=>q.s==s.id));')

# ---------- one Manage group button for the organizer ----------
rep('''${m.org?`<button class="btn l" onclick="go('rename')">✏️ Edit group name</button><button class="btn l" onclick="go('manage')">👥 Manage people</button><button class="btn l" onclick="go('admin',{at:'Topic'})">⚙️ Admin</button>`:""}''',
    '''${m.org?`<button class="btn l" onclick="go('gman')">⚙️ Manage group</button>`:""}''')
rep('''<h1>Hi ${E(m.name.split(" ")[0])} 👋</h1><div class=mu>${gNm(DB.fam)}${m.org?` <a href="#" style="color:var(--pr)" onclick="go('rename');return false">✏️ Edit</a>`:""} · <a''',
    '''<h1>Hi ${E(m.name.split(" ")[0])} 👋</h1><div class=mu>${gNm(DB.fam)}${m.org?` <a href="#" style="color:var(--pr)" onclick="go('gman');return false">⚙️ Manage</a>`:""} · <a''')
rep('const TCTX=["home","quiz","res","love","all","manage","admin","who","rename"]','const TCTX=["home","quiz","res","love","all","manage","admin","who","rename","gman","qman","gdel"]')
# back buttons of the sub-screens return to the hub
rep('''return`<button class=back onclick="go('home')">← Back</button><h1>✏️ Edit group</h1>''','''return`<button class=back onclick="go('gman')">← Manage group</button><h1>✏️ Edit group</h1>''')
rep('''toast("✅ Group renamed to "+n);go("home")}''','''toast("✅ Group renamed to "+n);go("gman")}''')
rep('''S.manage=()=>`<button class=back onclick="go('home')">← Back</button><h1>👥 Manage people</h1>''','''S.manage=()=>`<button class=back onclick="go('gman')">← Manage group</button><h1>👥 People & answer options</h1>''')
rep('''S.admin=()=>{const T=["Topic","Sub-topic","Question","Challenge","Love Boost"];let h=`<button class=back onclick="go('home')">← Dashboard</button><h1>Admin</h1>''',
    '''S.admin=()=>{const T=["Challenge","Love Boost"];if(!T.includes(V.at))V.at="Challenge";let h=`<button class=back onclick="go('gman')">← Manage group</button><h1>More settings</h1>''')
rep('''return h+`<button class="btn l" style="margin-top:30px" onclick="cfm('reset',()=>{DB=seed();save();V={s:'setup'};render()})">${V.cf=="reset"?"Confirm: erase everything":"Reset all data"}</button>`};''','''return h};''')

# ---------- people: rename names that haven't joined ----------
rep('''return`<div class="card row"><div><b>${E(x.name)}</b><br><span class=mu>${x.dob?"✅ joined":"⏳ not joined yet"}${x.org?" · 👑 Organizer":""}</span></div>''',
    '''if(V.pe==x.id)return`<div class=card><input id=pe value="${E(x.name)}" maxlength=40><div style="display:flex;gap:8px"><button class=btn style="margin:0" onclick="savePe('${x.id}')">Save</button><button class="btn l" style="margin:0" onclick="V.pe=null;render()">Cancel</button></div></div>`;return`<div class="card row"><div style="flex:1"><b>${E(x.name)}</b><br><span class=mu>${x.dob?"✅ joined":"⏳ not joined yet"}${x.org?" · 👑 Organizer":""}</span></div>${x.dob?"":`<button class="back pts" style="margin-right:6px" onclick="V.pe='${x.id}';render()">✏️</button>`}''')
rep('function addM(){',r'''function savePe(id){const x=DB.mem.find(y=>y.id==id),n=($("pe").value||"").trim().replace(/\s+/g," ");if(!x||x.dob)return;if(!n)return toast("Enter a name");if(DB.mem.some(y=>y.id!=id&&nrm(y.name)==nrm(n)))return toast("That name is already in the group");x.name=n;V.pe=null;save();toast("✅ Saved");render()}
function addM(){''')
rep('''<p class=mu>Just their name. They join later from your shared link.</p>''','''<p class=mu>Just their name. It becomes an answer choice straight away, and they can join later from your shared link. Names of people who already joined can't be changed here.</p>''')

# ---------- hub, questions, delete ----------
rep('S.manage=()=>`',r'''S.gman=()=>{const m=me();if(!m||!m.org)return`<button class=back onclick="go('home')">← Back</button><div class=card>Only the group's organizer can manage it.</div>`;const nq=DB.qs.length,nj=JM().length;
  const it=(ic,t,d,on)=>`<button class="opt" style="display:flex;align-items:center;gap:12px" onclick="${on}"><span style="font-size:26px">${ic}</span><span style="flex:1"><b>${t}</b><br><span class=mu style="font-size:13px;font-weight:600">${d}</span></span>›</button>`;
  return`<button class=back onclick="go('home')">← ${E(DB.fam.name)}</button><h1>⚙️ Manage group</h1><p class=mu>${gNm(DB.fam)} · ${nj} joined · code ${SY.code||""}</p>
  ${it("✏️","Group name & kind",E(DB.fam.name)+" · "+gTy(DB.fam),"go('rename')")}
  ${it("👥","People & answer options",DB.mem.length+" names · add, rename or remove","go('manage')")}
  ${it("❓","Questions",nq+" questions · add, edit or delete","go('qman')")}
  ${it("🗓️","Challenges & Love Boosts","Monthly challenges, love boost prompts","go('admin',{at:'Challenge'})")}
  <button class="btn l" onclick="shareCode()">📨 Share group link</button>
  <h2 style="color:#e11d74;margin-top:28px">Danger zone</h2><button class="btn l" style="color:#e11d74" onclick="go('gdel')">🗑️ Delete this group</button>`};
S.qman=()=>{const tops=DB.top.filter(t=>DB.sub.some(s=>s.t==t.id));if(!tops.some(t=>t.id==V.qt))V.qt=(cur()||{}).t&&tops.some(t=>t.id==cur().t)?cur().t:(tops[0]||{}).id;
  const subs=DB.sub.filter(s=>s.t==V.qt);if(!subs.some(s=>s.id==V.qs2))V.qs2=(subs[0]||{}).id;const qs=DB.qs.filter(q=>q.s==V.qs2);
  let h=`<button class=back onclick="go('gman')">← Manage group</button><h1>❓ Questions</h1><p class=mu>Every question's answer choices are the group's people. Changes apply to this group only.</p>
  <div class=card><label class=mu>Category</label><select onchange="V.qt=this.value;V.qs2=null;V.qe=null;render()">${tops.map(t=>`<option value="${t.id}" ${t.id==V.qt?"selected":""}>${E(t.e)} ${E(t.n)}</option>`).join("")}</select>
  <label class=mu>Game (sub-category)</label><select onchange="V.qs2=this.value;V.qe=null;render()">${subs.map(x=>`<option value="${x.id}" ${x.id==V.qs2?"selected":""}>${E(x.n)} (${DB.qs.filter(q=>q.s==x.id).length})</option>`).join("")}</select></div>`;
  h+=qs.length?qs.map((q,i)=>V.qe==q.id?`<div class=card><textarea id=qe rows=3 maxlength=200>${E(q.q)}</textarea><div style="display:flex;gap:8px"><button class=btn style="margin:0" onclick="saveQ('${q.id}')">Save</button><button class="btn l" style="margin:0" onclick="V.qe=null;render()">Cancel</button></div></div>`:
    `<div class="card row" style="align-items:flex-start"><span class=mu style="width:22px;font-weight:900">${i+1}</span><span style="flex:1;font-weight:700">${E(q.q)}${DB.ans.some(a=>a.q==q.id)?`<br><span class=mu style="font-size:12px;font-weight:600">${DB.ans.filter(a=>a.q==q.id).length} answer(s) so far</span>`:""}</span><button class="back pts" style="margin-right:6px" onclick="V.qe='${q.id}';render()">✏️</button><button class="back pts" onclick="cfm('dq${q.id}',()=>delQ('${q.id}'))">${V.cf=="dq"+q.id?"Delete?":"🗑️"}</button></div>`).join(""):`<div class=card><span class=mu>No questions in this game yet.</span></div>`;
  h+=`<h2>Add a question</h2><div class=card><textarea id=qn rows=2 maxlength=200 placeholder="e.g. Who is most likely to forget their keys?"></textarea><button class=btn onclick="addQ()">+ Add to ${E((subs.find(x=>x.id==V.qs2)||{}).n||"game")}</button><p class=mu style="font-size:12px;margin:0">Tip: start with “Who…”, since the answers are the people in the group.</p></div>
  <h2>Add a game or category</h2><div class=card><input id=sn placeholder="New game name, e.g. Office Habits" maxlength=40><button class="btn l" onclick="addSub()">+ Add game to ${E((DB.top.find(t=>t.id==V.qt)||{}).n||"category")}</button>
  <input id=tn placeholder="New category name, e.g. Work Life" maxlength=30 style="margin-top:12px"><input id=te placeholder="Emoji, e.g. 💼" maxlength=4><input id=tsn placeholder="Its first game, e.g. Meeting Moments" maxlength=40><button class="btn l" onclick="addTop()">+ Add category</button></div>`;
  return h};
function saveQ(id){const q=DB.qs.find(x=>x.id==id),t=($("qe").value||"").trim();if(!q)return;if(t.length<6)return toast("Write the question (6+ characters)");if(DB.qs.some(x=>x.id!=id&&x.s==q.s&&nrm(x.q)==nrm(t)))return toast("That question is already in this game");q.q=t;V.qe=null;save();toast("✅ Question updated");render()}
function delQ(id){DB.qs=DB.qs.filter(x=>x.id!=id);DB.ans=DB.ans.filter(a=>a.q!=id);DB.fam=Object.assign({},DB.fam,{xq:XQ().filter(x=>x!=id).concat([id])});save();toast("🗑️ Question deleted");render()}
function addQ(){const t=($("qn").value||"").trim();if(!V.qs2)return toast("Pick a game first");if(t.length<6)return toast("Write the question (6+ characters)");if(DB.qs.some(x=>x.s==V.qs2&&nrm(x.q)==nrm(t)))return toast("That question is already in this game");DB.qs.push({id:uid(),s:V.qs2,q:t,o:DEF,p:10});save();toast("✅ Question added");render()}
function addSub(){const n=($("sn").value||"").trim();if(!n)return toast("Enter a game name");if(DB.sub.some(x=>x.t==V.qt&&nrm(x.n)==nrm(n)))return toast("That game already exists here");const id=uid();DB.sub.push({id:id,t:V.qt,n:n});V.qs2=id;save();toast("✅ Game added. Now add its questions");render()}
function addTop(){const n=($("tn").value||"").trim(),e=($("te").value||"").trim()||"⭐",sn=($("tsn").value||"").trim();if(!n||!sn)return toast("Enter the category name and its first game");if(DB.top.some(x=>nrm(x.n)==nrm(n)))return toast("That category already exists");const tid=uid(),sid=uid();DB.top.push({id:tid,n:n,e:e});DB.sub.push({id:sid,t:tid,n:sn});V.qt=tid;V.qs2=sid;save();toast("✅ Category added. Add questions and it shows up as a challenge");render()}
S.gdel=()=>{const m=me();if(!m||!m.org)return`<button class=back onclick="go('home')">← Back</button><div class=card>Only the group's organizer can delete it.</div>`;
  return`<button class=back onclick="go('gman')">← Manage group</button><h1>🗑️ Delete group</h1><div class=card style="border:2px solid #e11d74"><b>This permanently deletes ${gNm(DB.fam)} for everyone.</b><p class=mu>All its people, answers, scores, challenges and questions are erased from the database. The group code and invite link stop working. This can't be undone.</p><label class=mu>Type the group name to confirm: <b>${E(DB.fam.name)}</b></label><input id=dn placeholder="${E(DB.fam.name)}"><button class=btn style="background:#e11d74" onclick="delGroup()">Delete group forever</button></div>`};
async function delGroup(){const m=me();if(!m||!m.org||!SY.code)return;if(nrm($("dn").value||"")!=nrm(DB.fam.name))return toast("Type the group name exactly to confirm");if(sbOn()&&roT())return toast("📡 Needs internet to delete the group");
  const code=SY.code,fk=famKey(),st=exportState();toast("Deleting group…");let ok=0;
  try{for(let i=0;i<4&&!ok;i++){const g=await rpc("get_state",{p_code:code}),w=await rpc("put_state",{p_code:code,p_state:{},p_expected:g?g.version:0});if(w&&w.ok)ok=1}}catch(e){}
  if(!ok)return toast("Couldn't delete right now. Check your internet and try again.");
  for(const x of (st.mem||[]).filter(y=>y.dob)){try{await pxUpdate(x.name,x.dob,s2=>{s2.fams=s2.fams.filter(f=>f.c!=code)})}catch(e){}regCall("unreg_member",{p_famkey:fk,p_mkey:MK(x.name,x.dob)})}
  SY.code="";SY.ok=0;SY.off=0;try{localStorage.removeItem("pn_code");localStorage.removeItem("pn_base");localStorage.removeItem("pn_fs_"+code)}catch(e){}const f=seed();importState({top:f.top,sub:f.sub,qs:f.qs,chs:[],act:f.act});DB.me=null;saveLocal();if(ALLF.st)delete ALLF.st[code];ALLF.t=0;toast("🗑️ Group deleted");go("land")}
/* open a group you organize straight into its settings */
async function manageGrp(c){if(!(SY.code==c&&DB.fam))await pickFam(c);if(SY.code==c&&DB.fam&&me()&&me().org)go("gman")}
S.manage=()=>`''')

# ---------- main screen: ⚙️ next to groups you created ----------
rep('''${sh.map(c=>`<button class="btn l" style="text-align:left;display:flex;align-items:center;gap:10px;margin:6px 0;padding:10px 14px" onclick="ME?pickFam('${c}'):openTT()">''',
    '''${sh.map(c=>{const io=ME&&(F[c].mem||[]).some(x=>x.org&&x.dob==ME.d&&nrm(x.name)==nrm(ME.n));return`<div style="display:flex;gap:6px;align-items:center"><button class="btn l" style="flex:1;min-width:0;text-align:left;display:flex;align-items:center;gap:10px;margin:6px 0;padding:10px 14px" onclick="ME?pickFam('${c}'):openTT()">''')
rep('''${c==SY.code&&DB.fam?"✓":"›"}</button>`).join("")}${codes.length>3?`<button class=back style="width:100%;text-align:center" onclick="V.gall=!V.gall;render()">''',
    '''${c==SY.code&&DB.fam?"✓":"›"}</button>${io?`<button class="btn l" aria-label="Manage ${E(F[c].fam.name)}" style="width:auto;flex:0 0 auto;margin:6px 0;padding:14px 12px;font-size:18px" onclick="manageGrp('${c}')">⚙️</button>`:""}</div>`}).join("")}${codes.length>3?`<button class=back style="width:100%;text-align:center" onclick="V.gall=!V.gall;render()">''')
open(P,'w').write(s);print('ok')
