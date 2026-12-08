
/* ===================== 🎴 Chit Games: Raja Mantri Chor Sipahi + Name Place Animal Thing (live rooms) ===================== */
const CGAMES={rmcs:{n:"Raja Mantri Chor Sipahi",e:"👑",d:"Exactly 4 players. Draw chits, the Raja reveals, the Mantri must find the Chor.",p:"4 players"},
  npat:{n:"Name Place Animal Thing",e:"🔤",d:"Flip a letter chit, then race to write a Name, Place, Animal and Thing starting with it.",p:"Any number"}};
const RM={raja:["👑","Raja",1000],mantri:["🧠","Mantri",800],sipahi:["🛡️","Sipahi",500],chor:["🦹","Chor",0]};
const NPF=["Name","Place","Animal","Thing"],NPT=30000;
const cTok=c=>{try{return localStorage.getItem("pn_chost_"+c)}catch(e){return null}};
const cRooms=()=>{try{return JSON.parse(localStorage.getItem("pn_crooms"))||[]}catch(e){return[]}},cRoomAdd=(c,n,g,h)=>{const L=cRooms().filter(x=>x.c!=c);L.unshift({c:c,n:n,g:g,h:h?1:0});try{localStorage.setItem("pn_crooms",JSON.stringify(L.slice(0,12)))}catch(e){}};
const cBlank=g=>g=="rmcs"?{g:g,phase:"lobby",pl:{},seats:[],rd:0,rounds:5,pub:{},roles:null,res:null,t0:0,win:null}:{g:g,phase:"lobby",pl:{},rd:0,letter:"",used:[],t0:0,subs:{},res:null,flipBy:""};
let CG=null;
S.chome=()=>{const P=dProf()||{},R=cRooms(),g=V.cg||"rmcs";return`<button class=back onclick="go('land')">🏠 Home</button><h1>🎴 Chit Games</h1><p class=mu>Classic paper-chit games, played live on your phones. Create a room and share the link.</p>
  ${Object.keys(CGAMES).map(k=>`<button class="opt ${g==k?"on":""}" style="display:flex;gap:12px;align-items:center" onclick="V.cg='${k}';V.dnm=($('dnm')||{}).value;render()"><span style="font-size:30px">${CGAMES[k].e}</span><span style="flex:1"><b>${CGAMES[k].n}</b><br><span style="font-size:13px;font-weight:600;opacity:.85">${CGAMES[k].d} · ${CGAMES[k].p}</span></span></button>`).join("")}
  <div class=card><b>Create a ${E(CGAMES[g].n)} room</b><input id=crn placeholder="Room name, e.g. Cousins Night" maxlength=40 value="${E(V.crn||"")}" oninput="V.crn=this.value"><input id=dnm placeholder="Your name" maxlength=24 value="${E(V.dnm!=null?V.dnm:(P.n||(ME&&ME.n)||""))}" oninput="V.dnm=this.value"><div class=mu style="margin:4px 0">Your avatar</div>${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="cCreate()">➕ Create room</button></div>
  ${R.length?`<h2>Your chit rooms</h2>${R.map(x=>`<button class="btn l" style="text-align:left;display:flex;gap:10px;align-items:center" onclick="openChit('${x.c}')"><span style="font-size:22px">${(CGAMES[x.g]||{}).e||"🎴"}</span><span style="flex:1"><b>${E(x.n)}</b><br><small style="font-weight:600">${E((CGAMES[x.g]||{}).n||"")} · ${x.h?"👑 You created it":"Joined"} · ${x.c}</small></span>›</button>`).join("")}`:""}
  <div class=card><b>Got a code?</b><div style="display:flex;gap:8px"><input id=crc placeholder="Room code" autocapitalize=characters style="flex:1;margin:0"><button class="btn l" style="width:auto;margin:0;padding:0 18px" onclick="openChit(exCode($('crc').value))">Open</button></div></div>`};
async function cCreate(){const g=V.cg||"rmcs",rn=(V.crn||$("crn").value||"").trim(),nm=($("dnm").value||"").trim(),av=V.dav||(dProf()||{}).av||"🐯";if(!rn)return toast("Give the room a name");if(!nm)return toast("Enter your name");if(!sbOn())return toast("Internet is needed");
  toast("Creating room…");const tok="h"+uid()+uid()+uid();let code="",ok=0;
  for(let i=0;i<8&&!ok;i++){try{code=genCode();if(code==CATC||code==GDIR||code==DGK)continue;const q=await rpc("get_state",{p_code:code});if(q&&q.state&&Object.keys(q.state).length)continue;
    const w=await rpc("put_state",{p_code:code,p_state:{room:{name:rn,at:fmt(new Date()),hk:hsh(tok),g:g},S:cBlank(g)},p_expected:q?q.version:0});if(w&&w.ok)ok=1}catch(e){}}
  if(!ok)return toast("Couldn't create the room. Check your internet.");
  try{localStorage.setItem("pn_chost_"+code,tok)}catch(e){}dSetProf({n:nm,av:av});cRoomAdd(code,rn,g,1);openChit(code)}
async function openChit(code){code=exCode(code);if(code.length!=8)return toast("Enter the 8-letter room code");cLeave();go("chit",{cc:code});V.cload=1;render();
  let q;try{q=await rpc("get_state",{p_code:code})}catch(e){V.cload=0;V.cerr="📡 No internet. Connect and try again.";return render()}
  if(V.s!="chit"||V.cc!=code)return;V.cload=0;
  if(!q||!q.state||!q.state.room){V.cerr="We couldn't find a room with code "+code+".";return render()}
  if(!q.state.room.g){dLeave();return openDraw(code)}
  const g=q.state.room.g,tok=cTok(code),host=!!(tok&&hsh(tok)==q.state.room.hk);
  CG={code:code,name:q.state.room.name,g:g,host:host,pid:dPid(),st:Object.assign(cBlank(g),q.state.S||{}),off:0,rt:null,seen:{},me:null,live:0,my:null,key:"",lastSave:0,dr:{}};
  if(host&&!["lobby","over"].includes(CG.st.phase))CG.st.phase=g=="npat"?"results":"lobby";
  cRoomAdd(code,CG.name,g,host);const P=dProf();if(P&&P.n)return cConnect();render()}
function cJoin(){const nm=($("dnm").value||"").trim(),av=V.dav||(dProf()||{}).av||"🐯";if(!nm)return toast("Enter your name");dSetProf({n:nm,av:av});cConnect()}
async function cConnect(){if(!CG)return;const P=dProf();CG.me={n:P.n,av:P.av};render();
  try{CG.rt=await rtOpen(CG.code,cOnMsg)}catch(e){CG.err="live";return render()}
  CG.live=1;cSend("hello",{pid:CG.pid,n:P.n,av:P.av});
  if(CG.host){cHello(CG.pid,P.n,P.av);CG.loop=setInterval(cTick,300)}
  CG.hb=setInterval(()=>cSend("hb",{pid:CG.pid}),3000);CG.tk=setInterval(cPatch,250);render()}
function cLeave(){if(!CG)return;try{clearInterval(CG.loop);clearInterval(CG.hb);clearInterval(CG.tk);CG.rt&&CG.rt.close()}catch(e){}CG=null}
function cSend(e,p){try{CG&&CG.rt&&CG.rt.send(e,p)}catch(e2){}}
const cnow=()=>Date.now()+(CG?CG.off:0);
const cOnline=()=>{const t=Date.now();return Object.keys(CG.st.pl).filter(p=>p==CG.pid||(CG.seen[p]&&t-CG.seen[p]<9000))};
function cBroadcast(save){if(!CG||!CG.host)return;const S0=Object.assign({},CG.st);if(S0.g=="rmcs"&&S0.phase!="result"&&S0.phase!="over")S0.roles=null;cSend("state",{S:S0,now:Date.now()});cApply();if(save||Date.now()-CG.lastSave>15000)cSave()}
async function cSave(){if(!CG||!CG.host)return;CG.lastSave=Date.now();const code=CG.code,S0=JSON.parse(JSON.stringify(CG.st));try{for(let i=0;i<3;i++){const q=await rpc("get_state",{p_code:code});if(!q||!q.state||!q.state.room)return;const w=await rpc("put_state",{p_code:code,p_state:Object.assign({},q.state,{S:S0}),p_expected:q.version});if(w&&w.ok)return}}catch(e){}}
function cHello(pid,n,av){const S0=CG.st,isNew=!S0.pl[pid];CG.seen[pid]=Date.now();
  if(S0.g=="rmcs"&&!S0.seats.includes(pid)){if(S0.seats.length>=4){cSend("full",{pid:pid});return 0}S0.seats.push(pid)}
  if(isNew)S0.pl[pid]={n:n,av:av,s:0,at:Date.now()};else Object.assign(S0.pl[pid],{n:n,av:av});
  if(S0.g=="rmcs"&&CG.roles&&CG.roles[pid]&&(S0.phase=="dealt"||S0.phase=="guess"))cSend("chit",{pid:pid,r:CG.roles[pid]});return isNew}
/* ---- Raja Mantri Chor Sipahi (host) ---- */
function rmDeal(){const S0=CG.st;if(S0.seats.length<4)return toast("Waiting for 4 players");if(S0.phase=="lobby"||S0.phase=="over"){S0.rd=0;S0.win=null;Object.values(S0.pl).forEach(p=>p.s=0);S0.rounds=Math.max(1,Math.min(50,+(($("crr")||{}).value)||S0.rounds||5))}
  const r=["raja","mantri","chor","sipahi"].sort(()=>Math.random()-.5),roles={};S0.seats.forEach((p,i)=>roles[p]=r[i]);CG.roles=roles;S0.roles=roles;S0.rd++;S0.phase="dealt";S0.t0=Date.now();S0.pub={};S0.res=null;
  Object.entries(roles).forEach(([p,x])=>cSend("chit",{pid:p,r:x}));CG.my=roles[CG.pid];cBroadcast(1)}
function rmGuess(pid,t){const S0=CG.st,R=CG.roles;if(S0.phase!="guess"||!R||R[pid]!="mantri"||!["chor","sipahi"].includes(R[t]))return;
  const ok=R[t]=="chor",pts={};S0.seats.forEach(p=>{const r=R[p];pts[p]=r=="raja"?1000:r=="sipahi"?500:r=="mantri"?(ok?800:0):(ok?0:800)});S0.seats.forEach(p=>S0.pl[p].s+=pts[p]);
  S0.res={ok:ok,pick:t,pts:pts};S0.roles=R;S0.phase=S0.rd>=S0.rounds?"over":"result";if(S0.phase=="over"){S0.win=S0.seats.slice().sort((a,b)=>S0.pl[b].s-S0.pl[a].s)[0]}S0.t0=Date.now();cBroadcast(1)}
/* ---- Name Place Animal Thing (host) ---- */
function npFlip(by){const S0=CG.st;if(S0.phase=="play")return;const L="ABCDEFGHIJKLMNOPRSTUVWY".split("").filter(x=>!S0.used.includes(x));const pool=L.length?L:"ABCDEFGHIJKLMNOPRSTUVWY".split("");
  S0.letter=pool[Math.floor(Math.random()*pool.length)];S0.used=S0.used.length>=22?[S0.letter]:S0.used.concat([S0.letter]);S0.subs={};S0.res=null;S0.rd++;S0.phase="play";S0.t0=Date.now();S0.flipBy=(S0.pl[by]||{}).n||"";cBroadcast(1)}
function npSub(pid,a){const S0=CG.st;if(S0.phase!="play"||!S0.pl[pid]||S0.subs[pid])return;const t=Date.now()-S0.t0;if(t>NPT+2500)return;S0.subs[pid]={a:(a||[]).slice(0,4).map(x=>String(x||"").trim().slice(0,40)),t:Math.min(t,NPT)};cBroadcast(0)}
function npScore(){const S0=CG.st,L=S0.letter.toLowerCase(),ok=w=>{const n=dnrm(w);return n.length>=2&&n[0]==L},res={};
  Object.keys(S0.subs).forEach(p=>res[p]={pts:[0,0,0,0],tot:0});
  for(let f=0;f<4;f++){const cnt={};Object.entries(S0.subs).forEach(([p,s])=>{const w=s.a[f];if(ok(w)){const n=dnrm(w);cnt[n]=(cnt[n]||0)+1}});
    Object.entries(S0.subs).forEach(([p,s])=>{const w=s.a[f];if(ok(w)){const v=cnt[dnrm(w)]>1?5:10;res[p].pts[f]=v;res[p].tot+=v}})}
  Object.entries(res).forEach(([p,r])=>{if(S0.pl[p])S0.pl[p].s+=r.tot});S0.res=res;S0.phase="results";S0.t0=Date.now();cBroadcast(1)}
/* ---- host loop + messages ---- */
function cTick(){if(!CG||!CG.host||!CG.live)return;const S0=CG.st,t=Date.now()-S0.t0;
  if(S0.g=="rmcs"&&S0.phase=="dealt"&&t>4000){const R=CG.roles;S0.pub={raja:Object.keys(R).find(p=>R[p]=="raja"),mantri:Object.keys(R).find(p=>R[p]=="mantri")};S0.phase="guess";S0.t0=Date.now();cBroadcast(1)}
  if(S0.g=="npat"&&S0.phase=="play"){const on=cOnline();if(t>NPT+2500||(on.length&&on.every(p=>S0.subs[p])))npScore()}
  if(Date.now()-(CG.lastB||0)>3000){CG.lastB=Date.now();cBroadcast(0)}}
function cOnMsg(e,p){if(!CG)return;p=p||{};
  if(e=="state"&&!CG.host){const k0=cKey();CG.st=p.S;CG.off=(p.now||Date.now())-Date.now();if(cKey()!=k0)render();else cPatch();return}
  if(e=="chit"&&p.pid==CG.pid){CG.my=p.r;if(V.s=="chit")render();return}
  if(e=="full"&&p.pid==CG.pid){CG.full=1;render();return}
  if(e=="end"){if(!CG.host){toast("The room's creator ended the game");CG.st=cBlank(CG.g);CG.my=null;CG.dr={};render()}return}
  if(!CG.host)return;
  if(e=="hello"){if(cHello(p.pid,p.n,p.av)!==0)cBroadcast(0)}
  else if(e=="hb"){CG.seen[p.pid]=Date.now()}
  else if(e=="guess")rmGuess(p.pid,p.t);
  else if(e=="flip")npFlip(p.pid);
  else if(e=="sub")npSub(p.pid,p.a)}
const cKey=()=>!CG?"":[CG.st.phase,CG.st.rd,CG.host?1:0,CG.full?1:0,CG.st.seats?CG.st.seats.length:0].join("|");
function cApply(){if(cKey()!=CG.key)render();else cPatch()}
/* ---- player actions ---- */
function cDoGuess(t){if(CG.host)rmGuess(CG.pid,t);else cSend("guess",{pid:CG.pid,t:t})}
function cDoFlip(){if(CG.host)npFlip(CG.pid);else cSend("flip",{pid:CG.pid})}
function cDoSub(){if(!CG||CG.st.phase!="play"||CG.sent==CG.st.rd)return;const a=[0,1,2,3].map(i=>(($("np"+i)||{}).value||"").trim());CG.sent=CG.st.rd;if(CG.host)npSub(CG.pid,a);else cSend("sub",{pid:CG.pid,a:a});cPatch()}
async function cShare(){const t=(CGAMES[CG.g].e)+" Join my "+CGAMES[CG.g].n+" room “"+CG.name+"” on Playnest!\n\n👉 Tap to join:\n"+(siteUrl()||SITE)+"?chit="+CG.code+"\n\nRoom code: "+CG.code;try{if(window.PlaynestApp&&PlaynestApp.share){PlaynestApp.share(t);return}if(navigator.share){await navigator.share({text:t});return}}catch(e){if(e&&e.name=="AbortError")return}try{await navigator.clipboard.writeText(t);toast("Invite copied. Paste it in WhatsApp or Messages")}catch(e){toast("Room code: "+CG.code)}}
function cStopClear(){if(!CG||!CG.host)return;cSend("end",{});CG.st=cBlank(CG.g);CG.roles=null;CG.my=null;cHello(CG.pid,CG.me.n,CG.me.av);cBroadcast(1);toast("🧹 Game stopped and cleared");render()}
async function cDelRoom(){if(!CG||!CG.host)return;const c=CG.code;cSend("end",{});try{const q=await rpc("get_state",{p_code:c});await rpc("put_state",{p_code:c,p_state:{},p_expected:q?q.version:0})}catch(e){return toast("Couldn't delete right now")}try{localStorage.removeItem("pn_chost_"+c);localStorage.setItem("pn_crooms",JSON.stringify(cRooms().filter(x=>x.c!=c)))}catch(e){}cLeave();toast("🗑️ Room deleted");go("chome")}
/* ---- live screen ---- */
const cAv=p=>{const x=(CG.st.pl||{})[p]||{};return E(x.av||"")+" "+E(x.n||"?")};
function cTop(){const S0=CG.st,rem=ms=>Math.max(0,Math.ceil((ms-(cnow()-S0.t0))/1000));
  if(S0.g=="npat"){if(S0.phase=="play")return`⏱️ <b style="font-size:20px">${rem(NPT)}s</b> · letter <b style="font-size:20px">${E(S0.letter)}</b>`;if(S0.phase=="results")return`Round ${S0.rd} results · letter <b>${E(S0.letter)}</b>`;return`<b>Waiting for someone to flip a chit</b>`}
  if(S0.phase=="lobby")return`<b>${S0.seats.length}/4 players</b> ${S0.seats.length<4?"· waiting for "+(4-S0.seats.length)+" more":"· ready!"}`;
  if(S0.phase=="dealt")return`Round ${S0.rd} of ${S0.rounds} · open your chit 🤫`;
  if(S0.phase=="guess")return`Round ${S0.rd} · ${cAv(S0.pub.raja)} is the 👑 Raja!<br>🧠 Mantri ${cAv(S0.pub.mantri)}, find the Chor!`;
  if(S0.phase=="result")return S0.res&&S0.res.ok?`✅ The Mantri caught the Chor!`:`😈 Wrong guess! The Chor escaped`;
  if(S0.phase=="over"){const w=S0.pl[S0.win]||{};return`🏆 <b>${E(w.av||"")} ${E(w.n||"")} wins!</b>`}return""}
function cScores(){const S0=CG.st,ids=S0.g=="rmcs"?S0.seats:Object.keys(S0.pl);return ids.slice().sort((a,b)=>(S0.pl[b]||{}).s-(S0.pl[a]||{}).s).map((p,i)=>`<span class=chip style="font-size:14px">${i==0&&(S0.pl[p]||{}).s?"🥇":""}${cAv(p)}${p==CG.pid?" (you)":""} · <b>${(S0.pl[p]||{}).s||0}</b></span>`).join("")}
function cStatus(){const S0=CG.st;if(S0.g!="npat"||S0.phase!="play")return"";const sub=Object.entries(S0.subs).sort((a,b)=>a[1].t-b[1].t);
  return Object.keys(S0.pl).map(p=>{const i=sub.findIndex(x=>x[0]==p);return`<div class=sbr style="padding:4px 0"><span style="flex:1">${cAv(p)}${p==CG.pid?" (you)":""}</span>${i>=0?`<b style="color:#16a34a">${i==0?"🥇 ":""}✓ Submitted · ${(sub[i][1].t/1000).toFixed(1)}s</b>`:`<span class=mu>✍️ writing…</span>`}</div>`}).join("")}
function cPatch(){if(!CG||V.s!="chit")return;const a=$("ch-top"),b=$("ch-sc"),c=$("ch-st");if(a)a.innerHTML=cTop();if(b)b.innerHTML=cScores();if(c)c.innerHTML=cStatus();
  const S0=CG.st;if(S0.g=="npat"&&S0.phase=="play"&&CG.sent!=S0.rd&&cnow()-S0.t0>NPT-400)cDoSub()}
S.chit=()=>{const back=`<button class=back onclick="cLeave();go('chome')">← Chit Games</button> <button class=back onclick="cLeave();go('land')">🏠 Home</button>`;
  if(V.cload||(!CG&&!V.cerr))return back+`<div style="text-align:center;padding:50px 0"><div style="font-size:48px">🎴</div><h2>Opening room…</h2></div>`;
  if(V.cerr)return back+`<h1>🎴 Chit Games</h1><div class=card>${E(V.cerr)}</div><button class=btn onclick="V.cerr=null;openChit('${V.cc}')">Try again</button>`;
  const G=CGAMES[CG.g];
  if(CG.err=="live")return back+`<h1>${G.e} ${E(CG.name)}</h1><div class=card>📡 <b>Couldn't start the live connection.</b><p class=mu>Everyone needs internet to play. Check the connection and try again.</p></div><button class=btn onclick="CG.err=null;cConnect()">Try again</button>`;
  if(!CG.me){const P=dProf()||{};return back+`<div style="text-align:center"><div style="font-size:50px">${G.e}</div><h1 style="margin:4px 0">${E(CG.name)}</h1><div class=mu>${G.n} · ${G.p} · code ${CG.code}</div></div><div class=card><b>Join the game</b><input id=dnm placeholder="Your name" maxlength=24 value="${E(V.dnm!=null?V.dnm:(P.n||(ME&&ME.n)||""))}"><div class=mu style="margin:4px 0">Pick your avatar</div>${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="cJoin()">${G.e} Join game</button></div>`}
  if(CG.full)return back+`<div style="text-align:center;padding-top:30px"><div style="font-size:56px">🙅</div><h1>Already 4 players joined</h1><p class=mu>${E(CG.name)} is full. Raja Mantri Chor Sipahi is played by exactly 4 people. Ask the room's creator to start a new room for you.</p></div>`;
  if(!CG.live)return back+`<div style="text-align:center;padding:50px 0"><div style="font-size:48px">📡</div><h2>Connecting live…</h2></div>`;
  const S0=CG.st,host=CG.host;CG.key=cKey();
  let h=back+`<h1 style="margin:6px 0 2px">${G.e} ${E(CG.name)}</h1><div class=mu style="font-size:13px">${G.n}${host?" · 👑 You created this room":""} · code ${CG.code}</div><div class=card id=ch-top style="text-align:center;margin-top:8px;font-size:16px">${cTop()}</div>`;
  if(CG.g=="rmcs")h+=rmView();else h+=npView();
  h+=`<div class=card><div class=chips id=ch-sc>${cScores()}</div></div><button class="btn l" onclick="cShare()">📨 Share room link</button>`;
  if(host)h+=`<button class="btn l" onclick="cfm('csc',cStopClear)">${V.cf=="csc"?"Confirm: stop and clear the game":"🧹 Stop & clear game"}</button><button class="btn l" style="color:#e11d74" onclick="cfm('cdr',cDelRoom)">${V.cf=="cdr"?"Confirm: delete this room":"🗑️ Delete room"}</button>`;
  setTimeout(cPatch,0);return h};
function rmView(){const S0=CG.st,host=CG.host,me=CG.pid,seated=S0.seats.includes(me);let h="";
  if(S0.phase=="lobby"||S0.phase=="over"){h+=`<div class=card><b>Players (${S0.seats.length}/4)</b><div class=chips style="margin-top:6px">${S0.seats.map(p=>`<span class=chip>${cAv(p)}</span>`).join("")}${[...Array(Math.max(0,4-S0.seats.length))].map(()=>`<span class=chip style="opacity:.5">⏳ waiting…</span>`).join("")}</div><p class=mu style="font-size:12px;margin:6px 0 0">The first 4 people to open the link play. Points: 👑 Raja 1000 · 🧠 Mantri 800 · 🛡️ Sipahi 500 · 🦹 Chor 0. If the Mantri guesses wrong, the Chor takes the Mantri's 800.</p></div>`;
    if(host)h+=`<div class=card><label class=mu>Rounds</label><input id=crr type=number min=1 max=50 value="${S0.rounds||5}"><button class=btn ${S0.seats.length<4?"disabled":""} onclick="rmDeal()">🎲 ${S0.phase=="over"?"Play again":"Start: deal the chits"}</button></div>`;
    else h+=`<div class=card style="text-align:center">⏳ Waiting for the room's creator to deal the chits…</div>`;return h}
  if(!seated)return`<div class=card style="text-align:center">👀 You're watching. 4 players are already in this game.</div>`;
  const r=CG.my||(S0.roles||{})[me],open=CG.dr[S0.rd];
  if(S0.phase=="dealt"||S0.phase=="guess"){h+=`<div style="text-align:center;margin:10px 0"><button onclick="CG.dr[${S0.rd}]=1;render()" style="width:200px;height:150px;border:0;border-radius:18px;font:inherit;cursor:pointer;background:${open?"#fff8dc":"repeating-linear-gradient(45deg,#ffd60a,#ffd60a 12px,#ffc400 12px,#ffc400 24px)"};box-shadow:0 8px 0 rgba(0,0,0,.18);transition:transform .4s;transform:${open?"rotateY(0)":"rotateY(8deg)"}">${open&&r?`<div style="font-size:52px">${RM[r][0]}</div><div style="font-size:24px;font-weight:900;color:#1d1340">${RM[r][1]}</div><div class=mu style="font-size:13px">${RM[r][2]} points</div>`:`<div style="font-size:40px">📜</div><b style="color:#3b2a00">Tap to open your chit</b>`}</button></div>`;
    if(S0.phase=="guess"){const others=S0.seats.filter(p=>p!=S0.pub.raja&&p!=S0.pub.mantri);
      if(me==S0.pub.mantri)h+=`<div class=card><b>🧠 Who is the Chor?</b><p class=mu style="margin:4px 0">One of these two is the Chor, the other is the Sipahi.</p>${others.map(p=>`<button class=opt onclick="cDoGuess('${p}')">${cAv(p)}</button>`).join("")}</div>`;
      else h+=`<div class=card style="text-align:center">🤫 The Mantri is thinking… ${me==S0.pub.raja?"(you're the Raja)":""}</div>`}
    return h}
  if(S0.phase=="result"||S0.phase=="over"){const R=S0.roles||{},res=S0.res||{pts:{}};h+=`<div class=card>${S0.seats.map(p=>`<div class=sbr style="padding:6px 0"><span style="font-size:26px;width:36px">${RM[R[p]]?RM[R[p]][0]:"?"}</span><span style="flex:1"><b>${cAv(p)}</b><br><span class=mu style="font-size:12px">${RM[R[p]]?RM[R[p]][1]:""}${p==res.pick?" · picked by the Mantri":""}</span></span><b style="color:#16a34a">+${res.pts[p]||0}</b></div>`).join("")}</div>`;
    if(S0.phase=="result")h+=host?`<button class=btn onclick="rmDeal()">🎲 Next round (${S0.rd+1} of ${S0.rounds})</button>`:`<div class=card style="text-align:center">⏳ Waiting for the next round…</div>`;
    else if(host)h+=`<div class=card><label class=mu>Rounds</label><input id=crr type=number min=1 max=50 value="${S0.rounds||5}"><button class=btn onclick="rmDeal()">🎲 Play again</button></div>`}
  return h}
function npView(){const S0=CG.st;let h="";
  if(S0.phase=="play"){const done=CG.sent==S0.rd;
    h+=`<div style="text-align:center;margin:8px 0"><div class=npflip style="display:inline-flex;align-items:center;justify-content:center;width:120px;height:140px;border-radius:18px;background:#7c3aed;color:#fff;font-size:76px;font-weight:900;box-shadow:0 8px 0 rgba(0,0,0,.2)">${E(S0.letter)}</div><div class=mu style="font-size:12px;margin-top:4px">${S0.flipBy?"flipped by "+E(S0.flipBy):""}</div></div>`;
    h+=done?`<div class=card style="text-align:center;color:#16a34a;font-weight:800">✓ Submitted! Waiting for the others…</div>`:`<div class=card>${NPF.map((f,i)=>`<label class=mu>${f}</label><input id=np${i} placeholder="${f} starting with ${E(S0.letter)}" autocomplete=off maxlength=40>`).join("")}<button class=btn onclick="cDoSub()">✅ Submit</button></div>`;
    h+=`<div class=card id=ch-st>${cStatus()}</div>`;return h}
  if(S0.phase=="results"&&S0.res){const sub=Object.entries(S0.subs).sort((a,b)=>a[1].t-b[1].t);
    h+=`<div class=card style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px"><tr style="text-align:left"><th></th>${NPF.map(f=>`<th>${f}</th>`).join("")}<th style="text-align:right">Pts</th></tr>${sub.map(([p,s],i)=>`<tr style="border-top:1px solid var(--bd)"><td style="padding:6px 4px;white-space:nowrap">${i==0?"🥇":""}${cAv(p)}<br><span class=mu style="font-size:11px">${(s.t/1000).toFixed(1)}s</span></td>${s.a.map((w,f)=>`<td style="padding:6px 4px">${w?E(w):"<span class=mu>—</span>"}<br><span style="font-size:11px;font-weight:800;color:${(S0.res[p]||{pts:[]}).pts[f]==10?"#16a34a":(S0.res[p]||{pts:[]}).pts[f]==5?"#f97316":"#999"}">+${(S0.res[p]||{pts:[]}).pts[f]||0}</span></td>`).join("")}<td style="text-align:right;font-weight:900">${(S0.res[p]||{}).tot||0}</td></tr>`).join("")}</table><p class=mu style="font-size:12px;margin:6px 0 0">10 points for a unique answer, 5 if someone wrote the same, 0 if empty or not starting with ${E(S0.letter)}.</p></div>`}
  h+=`<div class=card style="text-align:center"><p class=mu style="margin:0 0 6px">${Object.keys(S0.pl).length} players here · anyone can flip the next chit</p><button class=btn onclick="cDoFlip()">🎴 Flip a chit</button></div>`;return h}
