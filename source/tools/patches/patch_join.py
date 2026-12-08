P='/home/claude/pn/playnest.html'
s=open(P).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:100],s.count(old)); s=s.replace(old,new)

# ---------- join screens ----------
i=s.find('S.tjoin=()=>`');j=s.find('\nS.tload=',i)
s=s[:i]+r'''S.tjoin=()=>`<button class=back onclick="go('land')">← All games</button><h1>🔑 Join a group</h1><p class=mu>The easiest way is the link the organizer shares: tap it and you're in. No link? Enter the group code here.</p><div class=card><input id=jc placeholder="Group code (or paste the invite message)" value="${E(V.jc||"")}" oninput="jcIn(this)" autocapitalize=characters><button class=btn onclick="openLink($('jc').value)">Continue</button></div><div class=card><b>New to Playnest?</b><p class=mu>Create a group and share the link.</p><button class="btn l" onclick="go('setup')">➕ Create a group</button></div>`;
/* opening an invite link: join with one tap when this phone already knows who you are */
async function openLink(code){code=exCode(code);if(code.length<8||code==CATC)return toast("Enter the 8-letter group code");go("tlink",{jc:code,lg:null});
  let g=null;try{g=await rpc("get_state",{p_code:code})}catch(e){if(V.s=="tlink"){V.le="net";render()}return}
  if(V.s!="tlink"||V.jc!=code)return;if(!g||!g.state||!g.state.fam){V.le="nf";return render()}
  V.lg=g.state;if(ME&&!V.pickOther){const st=g.state,m=(st.mem||[]).find(x=>x.dob&&nrm(x.name)==nrm(ME.n)&&x.dob==ME.d),ph=(st.mem||[]).find(x=>!x.dob&&nrm(x.name)==nrm(ME.n)),clash=(st.mem||[]).find(x=>x.dob&&nrm(x.name)==nrm(ME.n)&&x.dob!=ME.d);
    if(m||ph||!clash){V.auto=1;render();return joinGroup(code,ME.n,ME.d)}}
  render()}
S.tlink=()=>{const st=V.lg,h=`<button class=back onclick="go('land')">← All games</button>`;
  if(V.le=="net")return h+`<h1>🔑 Join a group</h1><div class=card>📡 <b>No internet.</b> Connect and try again.</div><button class=btn onclick="openLink('${V.jc}')">Try again</button>`;
  if(V.le=="nf")return h+`<h1>🔑 Join a group</h1><div class=card>We couldn't find a group with code <b>${E(V.jc)}</b>. Check the link with the person who shared it.</div><button class="btn l" onclick="go('tjoin')">Enter a code</button>`;
  if(!st||V.auto)return h+`<div style="text-align:center;padding:50px 0"><div style="font-size:52px">⏳</div><h2>${st?"Joining "+gNm(st.fam)+"…":"Opening invite…"}</h2></div>`;
  const free=(st.mem||[]).filter(x=>!x.dob);
  return h+`<div style="text-align:center;margin:8px 0 6px"><div style="font-size:54px">${gEm(st.fam)}</div><h1 style="margin:4px 0">${E(st.fam.name)}</h1><div class=mu>${gTy(st.fam)} group · ${(st.mem||[]).filter(x=>x.dob).length} joined</div></div>
  <div class=card><b>Who are you?</b>${free.length?`<div class="chips fill" style="margin-top:8px">${free.map(x=>`<button class="chip ${nrm(V.jn||"")==nrm(x.name)?"on":""}" onclick="V.jn='${E(x.name).replace(/'/g,"&#39;")}';render()">${E(x.name)}</button>`).join("")}</div><p class=mu style="font-size:13px;margin:6px 0">Tap your name, or type it if it's not listed.</p>`:""}
  <input id=jn placeholder="Your full name" value="${E(V.jn||(ME&&ME.n)||"")}" oninput="V.jn=this.value"><label class=mu>Your date of birth <span style="font-size:12px">(so we know it's you on any phone)</span></label><input id=jd type=date value="${E(V.jd||(ME&&ME.d)||"")}" oninput="V.jd=this.value">
  <button class=btn onclick="joinGroup('${V.jc}',$('jn').value,$('jd').value)">Join ${E(st.fam.name)}</button></div>`};
/* after joining */
S.tjoined=()=>{const f=DB.fam,m=me();setTimeout(()=>{if(V.s=="tjoined"&&!V.tst){V.tst=1;toast(V.was?"👍 You're already in "+f.name:"🎉 Welcome to "+f.name+"!")}},250);
  return`<div style="text-align:center;padding-top:40px"><div style="font-size:64px">${V.was?"👍":"🎉"}</div><h1>${V.was?"You're already part of":"You joined"}<br>${gNm(f)}</h1><p class=mu>${V.was?"Welcome back":"Welcome"}, ${E(m?m.name.split(" ")[0]:"friend")}! ${JM().length} ${JM().length==1?"person has":"people have"} joined so far.</p><button class=btn onclick="go('home')">▶ Start playing</button></div>`};
'''+s[j:]
rep('if(jq){const c=exCode(jq);if(c.length==8){V={s:"tjoin",jc:c};setTimeout(()=>toast("Family code "+c+" filled in. Add your name and date of birth."),400);try{history.replaceState(null,"",location.pathname)}catch(e){}}}',
    'if(jq){const c=exCode(jq);if(c.length==8){try{history.replaceState(null,"",location.pathname)}catch(e){}setTimeout(()=>openLink(c),0)}}')
# a failed join on the link screen should return to the form, not keep spinning
rep('async function joinGroup(code,nm,dob){','async function joinGroup(code,nm,dob){const r0=await joinGroup0(code,nm,dob);if(V.s=="tlink"&&V.auto){V.auto=0;render()}return r0}\nasync function joinGroup0(code,nm,dob){')

# ---------- share message ----------
i=s.find('const u=siteUrl(),t=');j=s.find('try{if(window.PlaynestApp',i)
s=s[:i]+'''const u=siteUrl(),t="Join "+DB.fam.name+" on Playnest "+gEm(DB.fam)+"🐣\\n\\n"+(u?"👉 Tap to join (one tap):\\n"+u+"?join="+SY.code+"\\n\\n📋 Or open Playnest → Together Tales → Join group, and enter this code:\\n":"📋 Open Playnest → Together Tales → Join group, and enter this code:\\n")+SY.code;'''+s[j:]

# ---------- switch player: only people who joined ----------
rep('<select id=wn>${DB.mem.map(x=>','<select id=wn>${JM().map(x=>')
rep('if(SY.code)pxAdd(m.name,m.dob,SY.code,DB.fam.name).catch(()=>{});go("home")}','if(SY.code)pxAdd(m.name,m.dob,SY.code,DB.fam.name,DB.fam.type).catch(()=>{});go("home")}')
rep('const ltRows=()=>rk(DB.mem.map(x=>','const ltRows=()=>rk(DB.mem.filter(x=>x.dob).map(x=>')

# ---------- group page: Play right under the topics, leaderboard after ----------
rep('const bd=rk(DB.mem.map(x=>Object.assign','const bd=rk(JM().map(x=>Object.assign')
rep('''h+=`<h2>Leaderboard</h2><div class=card>${bd.map(x=>`<div class="row ${x.id==m.id?"me":""}"><span style="width:34px">${MD(x.r)}</span><b>${E(x.name)}${x.id==m.id?" (you)":""}</b><span class=pts>${x.pt}</span></div>`).join("")}</div><h2>Play</h2>`;''',
    '''h+=`<h2>Play</h2>`;''')
rep('rows=DB.mem.map(x=>{const as=A(c.id,x.id).filter(a=>qi.has(a.q));','rows=JM().map(x=>{const as=A(c.id,x.id).filter(a=>qi.has(a.q));')
i=s.find('S.home=()=>');j=s.find('\n});\nreturn h+menu(m,1)};',i)
assert j>i
s=s[:j]+'''\n});\nh+=`<h2>Leaderboard</h2><div class=card>${bd.map(x=>`<div class="row ${x.id==m.id?"me":""}"><span style="width:34px">${MD(x.r)}</span><b>${E(x.name)}${x.id==m.id?" (you)":""}</b><span class=pts>${x.pt}</span></div>`).join("")}${DB.mem.some(x=>!x.dob)?`<div class=mu style="font-size:12px;margin-top:6px">Not joined yet: ${DB.mem.filter(x=>!x.dob).map(x=>E(x.name)).join(", ")}</div>`:""}</div>`;'''+s[j+len('\n});'):]

# ---------- manage people: add names, see who joined ----------
i=s.find('S.manage=()=>`');j=s.find('\nfunction rmM(',i)
s=s[:i]+r'''S.manage=()=>`<button class=back onclick="go('home')">← Back</button><h1>👥 Manage people</h1><p class=mu>${gNm(DB.fam)} · ${DB.mem.length}/${MAXM} people · their names are the answer choices.</p>${DB.mem.map(x=>{const used=DB.ans.some(a=>a.m==x.id||a.o=="m:"+x.id)||DB.love.some(l=>l.m==x.id||l.to==x.id);return`<div class="card row"><div><b>${E(x.name)}</b><br><span class=mu>${x.dob?"✅ joined":"⏳ not joined yet"}${x.org?" · 👑 Organizer":""}</span></div>${x.org||used?"":`<button class="back pts" onclick="cfm('r${x.id}',()=>rmM('${x.id}'))">${V.cf=="r"+x.id?"Confirm?":"🗑️"}</button>`}</div>`}).join("")}<h2>Add a person</h2>${DB.mem.length>=MAXM?`<p class=mu>Limit of ${MAXM} reached.</p>`:`<p class=mu>Just their name. They join later from your shared link.</p>${inp("mn","Name")}<button class=btn onclick="addM()">+ Add person</button>`}<button class="btn l" onclick="shareCode()">📨 Share group link</button>`;
function addM(){const n=v("mn").replace(/\s+/g," ");if(!n)return toast("Enter a name");if(DB.mem.some(x=>nrm(x.name)==nrm(n)))return toast("That name is already in the group");if(DB.mem.length>=MAXM)return toast("Up to "+MAXM+" people");DB.mem.push({id:uid(),name:n});save();render()}'''+s[j:]
rep("function rmM(id){const m=DB.mem.find(x=>x.id==id);if(m)regCall('unreg_member',{p_famkey:famKey(),p_mkey:MK(m.name,m.dob)});","function rmM(id){const m=DB.mem.find(x=>x.id==id);if(m&&m.dob)regCall('unreg_member',{p_famkey:famKey(),p_mkey:MK(m.name,m.dob)});")
open(P,'w').write(s);print('ok')
