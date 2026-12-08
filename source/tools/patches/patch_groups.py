import sys
P='/home/claude/pn/playnest.html'
s=open(P).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:100],s.count(old)); s=s.replace(old,new)
def repall(old,new):
    global s
    assert s.count(old)>=1,(old[:100],0); s=s.replace(old,new)

# ---------- group types + helpers ----------
rep('const subDone=(c,sid,m)=>{',r'''const GT={family:["👪","Family"],extended:["🏡","Extended family"],friends:["🧑‍🤝‍🧑","Friends"],office:["💼","Office"],college:["🎓","College"],other:["✨","Other"]};
const gEm=f=>(GT[(f&&f.type)||"family"]||GT.family)[0],gTy=f=>(GT[(f&&f.type)||"family"]||GT.family)[1],gNm=f=>gEm(f)+" "+E((f&&f.name)||"Group");
/* people who have joined (have a date of birth); names entered at creation but not joined yet have none */
const JM=()=>DB.mem.filter(x=>x.dob),MAXM=30;
const subDone=(c,sid,m)=>{''')
rep('allDone=(c,sid)=>DB.mem.length>0&&DB.mem.every(x=>subDone(c,sid,x.id));','allDone=(c,sid)=>JM().length>0&&JM().every(x=>subDone(c,sid,x.id));')

# ---------- create group ----------
i=s.find('S.setup=()=>`');j=s.find('\nfunction setup1(){',i);k=s.find('\n',j+1)
assert i>0 and j>i and k>j
s=s[:i]+r'''S.setup=()=>{V.gt=V.gt||"family";V.pp=V.pp||[];return`<button class=back onclick="go('land')">← All games</button><h1>📖 Create a group</h1><p class=mu>Play Together Tales with family, friends, office or college groups. The group is saved online and you get a link to share.</p>
<div class=card><b>What kind of group?</b><div class="chips fill" style="margin-top:8px">${Object.keys(GT).map(k=>`<button class="chip ${V.gt==k?"on":""}" onclick="V.f0=svF();V.gt='${k}';render()">${GT[k][0]} ${GT[k][1]}</button>`).join("")}</div>
<input id=f placeholder="Group name, e.g. ${({family:"Sharma Family",extended:"Sharma Clan",friends:"School Buddies",office:"Design Team",college:"Class of 2015",other:"Book Club"})[V.gt]}" value="${E((V.f0||{}).f||"")}"></div>
<div class=card><b>About you</b> <span class=mu>(organizer)</span><input id=n placeholder="Your full name" value="${E((V.f0||{}).n||(ME&&ME.n)||"")}"><label class=mu>Your date of birth</label><input id=d type=date value="${E((V.f0||{}).d||(ME&&ME.d)||"")}"><input id=p type=tel placeholder="Phone (optional)" value="${E((V.f0||{}).p||"")}"><input id=e type=email placeholder="Email (optional)" value="${E((V.f0||{}).e||"")}"></div>
<div class=card><b>People in this group</b><p class=mu style="margin:4px 0">Their names become the answer choices in every game. They join later from your link.</p><div class=chips>${V.pp.map((x,i)=>`<button class="chip on" onclick="V.f0=svF();V.pp.splice(${i},1);render()">${E(x)} ✕</button>`).join("")}</div><div style="display:flex;gap:8px"><input id=pn placeholder="Name, e.g. Priya" style="flex:1;margin:0" onkeydown="if(event.key=='Enter')addPP()"><button class="btn l" style="width:auto;margin:0;padding:0 18px" onclick="addPP()">+ Add</button></div><p class=mu style="font-size:12px;margin:6px 0 0">${V.pp.length+1}/${MAXM} people including you</p></div>
<button class=btn onclick="setup1()">Create group</button>`};
const svF=()=>({f:$("f")?$("f").value:"",n:$("n")?$("n").value:"",d:$("d")?$("d").value:"",p:$("p")?$("p").value:"",e:$("e")?$("e").value:""});
function addPP(){const el=$("pn"),n=(el.value||"").trim().replace(/\s+/g," ");if(!n)return toast("Type a name first");V.f0=svF();const me0=V.f0.n.trim();if(V.pp.concat([me0]).some(x=>nrm(x)==nrm(n)))return toast("That name is already in the list");if(V.pp.length+1>=MAXM)return toast("Up to "+MAXM+" people");V.pp.push(n);render();setTimeout(()=>{const p=$("pn");if(p)p.focus()},50)}
function setup1(){const f=Object.assign(svF(),{t:V.gt||"family"});f.f=f.f.trim();f.n=f.n.trim().replace(/\s+/g," ");if(!f.f)return toast("Give your group a name");if(!f.n||!f.d||isLate(f.d))return toast("Enter your name and date of birth");if(f.e&&!f.e.includes("@"))return toast("Check the email");
  const pend=$("pn")&&$("pn").value.trim();if(pend)return toast("Tap + Add to add "+pend+" first");V.f=f;V.r=[];V.pps=(V.pp||[]).filter(x=>nrm(x)!=nrm(f.n));finish()}'''+s[k:]
rep('''const s0=seed(),st={fam:{name:f.f,k:fk},mem:[{id:id,name:f.n,dob:f.d,phone:f.p,email:f.e,org:1}].concat((V.r||[]).map(x=>({id:uid(),name:x.n,dob:x.d}))),''',
    '''const s0=seed(),st={fam:{name:f.f,k:fk,type:f.t||"family"},mem:[{id:id,name:f.n,dob:f.d,phone:f.p,email:f.e,org:1}].concat((V.pps||[]).map(x=>({id:uid(),name:x}))),''')
rep('return toast((w?w.n:"A member")+" with this date of birth is already in another family")}return net()}','return toast((w?w.n:"A member")+" with this date of birth is already registered as an organizer elsewhere")}return net()}')
rep('if(sbOn()){setMe(f.n,f.d);try{await pxAdd(f.n,f.d,SY.code,f.f)}catch(e){}}','if(sbOn()){setMe(f.n,f.d);try{await pxAdd(f.n,f.d,SY.code,f.f,f.t)}catch(e){}}')
rep('toast("Family registered 🎉 Your family code: "+(SY.code||""));go("home")}','toast("Group created 🎉 Share the link so people can join");go("home")}')

# ---------- join: claim a name from the list, or add yourself ----------
rep('''async function joinGroup(code,nm,dob){code=exCode(code);if(code.length<8||code==CATC)return toast("Enter the 8-letter family code");''',
    '''async function joinGroup(code,nm,dob){code=exCode(code);if(code.length<8||code==CATC)return toast("Enter the 8-letter group code");''')
rep('''if(!mm){nm=String(nm).trim().replace(/\\s+/g," ");if(isLate(dob))return toast("Check your date of birth");if((st.mem||[]).some(x=>nrm(x.name)==nrm(nm)))return toast("Someone in this family already has that name with a different date of birth. Check your date of birth, or add your surname.");if((st.mem||[]).length>=10)return toast("This family is full (10 members)");
toast("Adding you to the family…");''',
'''if(!mm){nm=String(nm).trim().replace(/\\s+/g," ");if(isLate(dob))return toast("Check your date of birth");const ph=(st.mem||[]).find(x=>!x.dob&&nrm(x.name)==nrm(nm));if(!ph&&(st.mem||[]).some(x=>nrm(x.name)==nrm(nm)))return toast("Someone in this group already has that name with a different date of birth. Check your date of birth, or add your surname.");if(!ph&&(st.mem||[]).length>=MAXM)return toast("This group is full ("+MAXM+" people)");
toast("Adding you to the group…");''')
rep('''if(!r.ok)return toast(r.error=="net"?"Internet is needed to join. Please try again.":nm+" with this date of birth is already in another family");
mm={id:uid(),name:nm,dob:dob};let ok=0;for(let i=0;i<4&&!ok;i++){if(i){const g2=await rpc("get_state",{p_code:code});st=g2.state;g.version=g2.version;const ex=(st.mem||[]).find(x=>nrm(x.name)==nrm(nm)&&x.dob==dob);if(ex){mm=ex;ok=1;break}}const M=JSON.parse(JSON.stringify(st));M.mem=(M.mem||[]).concat([mm]);''',
'''if(!r.ok&&r.error=="net")return toast("Internet is needed to join. Please try again.");
mm={id:uid(),name:nm,dob:dob};let ok=0;for(let i=0;i<4&&!ok;i++){if(i){const g2=await rpc("get_state",{p_code:code});st=g2.state;g.version=g2.version;const ex=(st.mem||[]).find(x=>nrm(x.name)==nrm(nm)&&x.dob==dob);if(ex){mm=ex;ok=1;break}}const M=JSON.parse(JSON.stringify(st)),p2=(M.mem||[]).find(x=>!x.dob&&nrm(x.name)==nrm(nm));if(p2){p2.dob=dob;mm=p2}else M.mem=(M.mem||[]).concat([mm]);''')
rep('try{await pxAdd(mm.name,mm.dob,code,st.fam.name)}catch(e){}','try{await pxAdd(mm.name,mm.dob,code,st.fam.name,st.fam.type)}catch(e){}')
rep('''toast(was?"You're already part of the "+st.fam.name+" family 👪 Opening it.":"Joined! 🎉");go(DB.fam?"home":"land")}catch(e){toast("Could not reach the server. Check your internet.")}}''',
    '''go("tjoined",{was:was})}catch(e){toast("Could not reach the server. Check your internet.")}}''')
rep('const pxAdd=(n,d,c,fn)=>pxUpdate(n,d,st=>{st.fams=st.fams.filter(x=>x.c!=c);st.fams.push({c:c,n:fn})});',
    'const pxAdd=(n,d,c,fn,ft)=>pxUpdate(n,d,st=>{st.fams=st.fams.filter(x=>x.c!=c);st.fams.push({c:c,n:fn,t:ft||"family"})});')

# ---------- quiz options = the group's people ----------
rep('''${q.o.map((o,i)=>`<button class="opt ${V.pk==i?"on":""}" onclick="ans(${i})">${E(o)}</button>`).join("")}''',
    '''${DB.mem.map((x,i)=>`<button class="opt ${V.pk==i?"on":""}" onclick="ans(${i})">${E(x.name)}${x.id==DB.me?" <span class=mu>(you)</span>":""}</button>`).join("")}''')
rep('''function ans(i){if(V.pk!=null)return;const q=DB.qs.find(x=>x.id==V.qs[V.i]);DB.ans.push({c:V.ch,m:DB.me,q:q.id,p:q.p,o:q.o[i]=='Me'?'me:'+DB.me:q.o[i]});''',
    '''function ans(i){if(V.pk!=null)return;const q=DB.qs.find(x=>x.id==V.qs[V.i]),who=DB.mem[i];if(!who)return;DB.ans.push({c:V.ch,m:DB.me,q:q.id,p:q.p,o:"m:"+who.id});''')
rep('''const ansTxt=a=>{if(a.o==null)return"—";if(String(a.o).startsWith("me:")){''','''const ansTxt=a=>{if(a.o==null)return"—";if(String(a.o).startsWith("m:")){const x=DB.mem.find(y=>y.id==a.o.slice(2));return x?E(x.name):"Someone who left"}if(String(a.o).startsWith("me:")){''')
rep('''<div class=row><span style="font-size:24px">👤</span><span>"Me" is personal. Two people choosing "Me" do not match.</span></div>''','''<div class=row><span style="font-size:24px">👥</span><span>The answers are the <b>people in your group</b>. Pick who fits best, even yourself.</span></div>''')

# ---------- wording: family -> group ----------
W=[('When family members pick the <b>same answer</b>','When group members pick the <b>same answer</b>'),
('until every family member finishes. Then everyone','until every group member finishes. Then everyone'),
('and every family member who picks the same answer adds','and every group member who picks the same answer adds'),
('<p class=mu>🔒 Answers will show when every family member finishes.</p>','<p class=mu>🔒 Answers will show when every group member finishes.</p>'),
('Locked in! 🎯 Matches with family earn more','Locked in! 🎯 Matches with your group earn more'),
('🔒 Answers are shown when every family member has finished this game.','🔒 Answers are shown when every group member has finished this game.'),
('return toast("Pick a family member")','return toast("Pick someone")'),
('''onclick="go('setup')">➕ Create family</button>''','''onclick="go('setup')">➕ Create group</button>'''),
('''onclick="go('tjoin')">🔑 Join family</button>''','''onclick="go('tjoin')">🔑 Join group</button>'''),
('" · ⏳ loading your families…":ALLF.err?" · 📡 couldn\'t load your families"','" · ⏳ loading your groups…":ALLF.err?" · 📡 couldn\'t load your groups"'),
('${codes.length>1?codes.length+" families":"👪 "+E(F[codes[0]].fam.name)+" family"} · tap to see each family','${codes.length>1?codes.length+" groups":gNm(F[codes[0]].fam)} · tap to see each group'),
('align-items:center">👪 ${E(F[c].fam.name)} family${codes.length>1?','align-items:center">${gNm(F[c].fam)}${codes.length>1?'),
('class=mu>Family total <b','class=mu>Group total <b'),
("📡 Couldn't load your other families right now.","📡 Couldn't load your other groups right now."),
('?" and your family\'s scores":""} first. Scores are saved for your family.','?" and your group\'s scores":""} first. Scores are saved for your group.'),
('Create or join a family in Together Tales. You can play','Create or join a group in Together Tales. You can play'),
('toast("Opening family…")','toast("Opening group…")'),
('toast("📡 Connect to the internet to open this family")','toast("📡 Connect to the internet to open this group")'),
('return toast("That family was not found")','return toast("That group was not found")'),
('toast("You\'re not a member of that family anymore")','toast("You\'re not a member of that group anymore")'),
('Enter your name and date of birth to see your families.','Enter your name and date of birth to see your groups.'),
('onclick="findMe()">Show my families</button>','onclick="findMe()">Show my groups</button>'),
('⏳ Loading your families…','⏳ Loading your groups…'),
('Connect to see your families.','Connect to see your groups.'),
('You can still open the last family you played, read-only.','You can still open the last group you played, read-only.'),
('''onclick="go('home')">Open ${E(DB.fam.name)} family</button>''','''onclick="go('home')">Open ${gNm(DB.fam)}</button>'''),
("You're not in any family yet. Create one, or join with a family code.","You're not in any group yet. Create one, or open an invite link."),
('<p class=mu>Pick a family to play with.</p>','<p class=mu>Pick a group to play with.</p>'),
('<span style="font-size:26px">👪</span><span style="flex:1"><b>${E(x.n||"Family")} family</b>','<span style="font-size:26px">${(GT[x.t]||GT.family)[0]}</span><span style="flex:1"><b>${E(x.n||"Group")}</b>'),
("<p class=mu>Your family's challenges and scores are kept online, so everyone sees the same thing on every phone.</p>","<p class=mu>Your group's challenges and scores are kept online, so everyone sees the same thing on every phone.</p>"),
("Connect to load your family's challenges and scores.","Connect to load your group's challenges and scores."),
('"⏳ Loading your family…"','"⏳ Loading your group…"'),
('''onclick="openTT();return false">Change family</a>''','''onclick="openTT();return false">Change group</a>'''),
('h+=`<h2>Family leaderboard</h2>','h+=`<h2>Leaderboard</h2>'),
('''onclick="go('manage')">👨‍👩‍👧 Manage family</button>''','''onclick="go('manage')">👥 Manage people</button>'''),
('<div class=mu>👪 ${E(DB.fam.name)} family code</div>','<div class=mu>${gNm(DB.fam)} · group code</div>'),
('<p class=mu style="margin:4px 0">Family members join from Together Tales with this code, their name and date of birth.</p><button class="btn l" onclick="shareCode()">📨 Share code</button>','<p class=mu style="margin:4px 0">Share the link: people join with one tap.</p><button class="btn l" onclick="shareCode()">📨 Share group link</button>'),
('${V.cf=="leave"?"Confirm: leave this family":"🚪 Leave family"}','${V.cf=="leave"?"Confirm: leave this group":"🚪 Leave group"}'),
('toast("Family code found: "+c)','toast("Group code found: "+c)'),
('toast("Family code: "+SY.code)','toast("Group code: "+SY.code)'),
('<div class=mu>👪 ${E(DB.fam.name)} family</div>','<div class=mu>${gNm(DB.fam)}</div>'),
('<small>Family rank</small>','<small>Group rank</small>'),
('<h2>Family lifetime ranking</h2>','<h2>Group lifetime ranking</h2>'),
('<br>Rank in family: ${MD(r)}','<br>Rank in group: ${MD(r)}'),
('<option value=1>For a family member</option>','<option value=1>For someone in the group</option>'),
("Open this family's Together Tales admin","Open this group's Together Tales admin"),
('<h2>Questions for all families</h2>','<h2>Questions for all groups</h2>'),
('Saved online. Every family gets them the next time','Saved online. Every group gets them the next time'),
('onclick="addTq()">Add for all families</button>','onclick="addTq()">Add for all groups</button>'),
('"<span class=mu>No family set up yet</span>"','"<span class=mu>No group set up yet</span>"'),
('toast("Left the family group")','toast("Left the group")'),
("return chipBoard(\"📖 Together Tales\",\"· 👪 \"+E(DB.fam.name)+\" family · Current challenge: \"","return chipBoard(\"📖 Together Tales\",\"· \"+gNm(DB.fam)+\" · Current challenge: \""),
]
for a,b in W: repall(a,b)
open(P,'w').write(s);print('ok')
