P='/home/claude/pn/playnest.html'
s=open(P).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:100],s.count(old)); s=s.replace(old,new)

# ---------- Play / Continue button on every game ----------
rep('''<br><span class=mu style="font-size:13px">${st?st+" · ":""}${d&&q.length?"you're done ✅":`you: ${n}/${q.length} answered`}</span></div>${played?''',
    '''<br><span class=mu style="font-size:13px">${st?st+" · ":""}${d&&q.length?"you're done ✅":`you: ${n}/${q.length} answered`}</span></div>${can?`<button onclick="quiz('${s.id}')" style="flex:0 0 auto;height:40px;padding:0 16px;border-radius:20px;border:0;background:#7c3aed;color:#fff;font-size:15px;font-weight:900;box-shadow:0 3px 0 rgba(0,0,0,.2)">▶ ${n?"Continue":"Play"}</button>`:""}${played?''')

# ---------- rename group (organizer only) ----------
rep('''<h1>Hi ${E(m.name.split(" ")[0])} 👋</h1><div class=mu>${E(DB.fam.name)} · <a''',
    '''<h1>Hi ${E(m.name.split(" ")[0])} 👋</h1><div class=mu>${gNm(DB.fam)}${m.org?` <a href="#" style="color:var(--pr)" onclick="go('rename');return false">✏️ Edit</a>`:""} · <a''')
rep('''${m.org?`<button class="btn l" onclick="go('manage')">👥 Manage people</button>''',
    '''${m.org?`<button class="btn l" onclick="go('rename')">✏️ Edit group name</button><button class="btn l" onclick="go('manage')">👥 Manage people</button>''')
rep('''<p class=mu>${gNm(DB.fam)} · ${DB.mem.length}/${MAXM} people · their names are the answer choices.</p>''',
    '''<p class=mu>${gNm(DB.fam)} <a href="#" style="color:var(--pr)" onclick="go('rename');return false">✏️ Edit</a> · ${DB.mem.length}/${MAXM} people · their names are the answer choices.</p>''')
rep('const TCTX=["home","quiz","res","love","all","manage","admin","who"]','const TCTX=["home","quiz","res","love","all","manage","admin","who","rename"]')
rep('S.manage=()=>`',r'''S.rename=()=>{const m=me();if(!m||!m.org)return`<button class=back onclick="go('home')">← Back</button><div class=card>Only the group's organizer can edit its name.</div>`;V.rt=V.rt||DB.fam.type||"family";
  return`<button class=back onclick="go('home')">← Back</button><h1>✏️ Edit group</h1><div class=card><label class=mu>Group name</label><input id=rn maxlength=40 value="${E(V.rn!=null?V.rn:DB.fam.name)}" oninput="V.rn=this.value"><b>Kind of group</b><div class="chips fill nopack" style="margin-top:8px">${Object.keys(GT).map(k=>`<button class="chip ${V.rt==k?"on":""}" onclick="V.rn=$('rn').value;V.rt='${k}';render()">${GT[k][0]} ${GT[k][1]}</button>`).join("")}</div></div><button class=btn onclick="saveRename()">Save</button><p class=mu style="font-size:13px">Everyone in the group sees the new name. The group code and link stay the same.</p>`};
function saveRename(){const m=me(),n=($("rn").value||"").trim().replace(/\s+/g," ");if(!m||!m.org)return;if(!n)return toast("Enter a group name");if(sbOn()&&SY.code&&roT())return toast("📡 Needs internet to rename the group");
  DB.fam=Object.assign({},DB.fam,{name:n,type:V.rt||DB.fam.type||"family"});save();if(sbOn()&&SY.code)JM().forEach(x=>{if(x.id==DB.me)pxAdd(x.name,x.dob,SY.code,n,DB.fam.type).catch(()=>{})});toast("✅ Group renamed to "+n);go("home")}
S.manage=()=>`''')

# everyone's list of groups follows the current name
rep('''SY.code=c;try{localStorage.setItem("pn_code",c)}catch(e){}importState(st);saveBase(st);DB.me=m.id;saveLocal();''',
    '''SY.code=c;try{localStorage.setItem("pn_code",c)}catch(e){}importState(st);saveBase(st);DB.me=m.id;saveLocal();{const fe=(V.fl||[]).find(x=>x.c==c);if(!fe||fe.n!=st.fam.name||fe.t!=(st.fam.type||"family"))pxAdd(m.name,m.dob,c,st.fam.name,st.fam.type).catch(()=>{})}''')
rep('''<span style="font-size:26px">${(GT[x.t]||GT.family)[0]}</span><span style="flex:1"><b>${E(x.n||"Group")}</b>''',
    '''<span style="font-size:26px">${(GT[((ALLF.st[x.c]||{}).fam||{}).type||x.t]||GT.family)[0]}</span><span style="flex:1"><b>${E(((ALLF.st[x.c]||{}).fam||{}).name||x.n||"Group")}</b>''')
open(P,'w').write(s);print('ok')
