
/* ===================== 🎨 Draw & Guess: live rooms, separate from Together Tales groups ===================== */
const DGK="PNDRAWWQ";/* shared word lists, saved in Supabase */
const DCATS=[
{id:"bmov",n:"Bollywood Movies",e:"🎬",w:["Sholay","Lagaan","Dangal","3 Idiots","Sultan","Dhoom","Krrish","Taare Zameen Par","Kabhi Khushi Kabhie Gham","Chennai Express","Bahubali","Padmaavat","Gully Boy","Queen","Andhadhun","Barfi","PK","Don","Devdas","Mughal-e-Azam","Mother India","Golmaal","Hera Pheri","Jab We Met","Zindagi Na Milegi Dobara","Rang De Basanti","Chak De India","Bajrangi Bhaijaan","Kal Ho Naa Ho","Om Shanti Om","Dilwale Dulhania Le Jayenge","Kuch Kuch Hota Hai","Munna Bhai MBBS","Swades","Lage Raho Munna Bhai","Stree","Drishyam","Pathaan","Jawan","Animal"]},
{id:"bact",n:"Bollywood Actors & Actresses",e:"🌟",w:["Shah Rukh Khan","Salman Khan","Aamir Khan","Amitabh Bachchan","Akshay Kumar","Hrithik Roshan","Ranbir Kapoor","Ranveer Singh","Deepika Padukone","Alia Bhatt","Priyanka Chopra","Katrina Kaif","Kareena Kapoor","Madhuri Dixit","Sridevi","Rekha","Kajol","Aishwarya Rai","Shahid Kapoor","Ajay Devgn","Varun Dhawan","Tiger Shroff","Vicky Kaushal","Kriti Sanon","Anushka Sharma","Rajinikanth","Dharmendra","Govinda","Rajesh Khanna","Dev Anand"]},
{id:"bsong",n:"Bollywood Songs",e:"🎵",w:["Chaiyya Chaiyya","Tum Hi Ho","Kajra Re","Munni Badnaam","Sheila Ki Jawani","Mere Sapno Ki Rani","Lungi Dance","Desi Girl","Nagada Sang Dhol","Chikni Chameli","London Thumakda","Gallan Goodiyaan","Kala Chashma","Tujhe Dekha To","Dola Re Dola","Kabira","Jai Ho","Zingaat","Malhari","Badtameez Dil","Balam Pichkari","Ghoomar","Jhoome Jo Pathaan","Naatu Naatu","Mehndi Laga Ke Rakhna","Pal Pal Dil Ke Paas","Chura Liya","Ek Do Teen","Choli Ke Peeche","Dil Se Re"]},
{id:"sweet",n:"Indian Sweets",e:"🍬",w:["Jalebi","Ladoo","Gulab Jamun","Rasgulla","Barfi","Kaju Katli","Halwa","Kheer","Rasmalai","Peda","Soan Papdi","Modak","Gajar Halwa","Kulfi","Sandesh","Mysore Pak","Shrikhand","Malpua","Imarti","Petha","Ghevar","Balushahi","Chikki","Payasam","Phirni","Gujiya","Cham Cham","Rabri","Jalebi Fafda","Moong Dal Halwa"]},
{id:"obj",n:"Objects",e:"📦",w:["Umbrella","Bicycle","Clock","Scissors","Ladder","Kite","Candle","Key","Lock","Glasses","Camera","Guitar","Book","Lamp","Chair","Phone","Television","Balloon","Bucket","Toothbrush","Pillow","Ring","Crown","Rocket","Bottle","Hammer","Spoon","Backpack","Mirror","Anchor","Pencil","Kettle","Fan","Mug","Bell"]},
{id:"ani",n:"Animals",e:"🐘",w:["Elephant","Giraffe","Lion","Tiger","Monkey","Snake","Peacock","Camel","Penguin","Kangaroo","Crocodile","Rabbit","Turtle","Octopus","Butterfly","Owl","Zebra","Horse","Cow","Dog","Cat","Fish","Shark","Whale","Frog","Spider","Bee","Parrot","Duck","Panda","Deer","Bat","Snail","Crab","Squirrel"]},
{id:"emo",n:"Emotions",e:"😊",w:["Happy","Sad","Angry","Surprised","Scared","Sleepy","Excited","Bored","Confused","Shy","Proud","Jealous","In Love","Nervous","Tired","Laughing","Crying","Worried","Relaxed","Embarrassed","Hungry","Sick","Silly","Grumpy","Thinking"]},
{id:"job",n:"Work & Professions",e:"🧑‍🔧",w:["Doctor","Teacher","Pilot","Chef","Police Officer","Firefighter","Farmer","Painter","Singer","Dancer","Astronaut","Dentist","Tailor","Barber","Carpenter","Plumber","Electrician","Photographer","Lawyer","Nurse","Engineer","Postman","Driver","Cricketer","Magician","Scientist","Shopkeeper","Gardener","Soldier","Judge"]},
{id:"food",n:"Indian Food",e:"🍛",w:["Samosa","Dosa","Idli","Biryani","Pani Puri","Pav Bhaji","Vada Pav","Chole Bhature","Paratha","Naan","Butter Chicken","Dal","Rajma","Pakora","Dhokla","Poha","Upma","Momos","Thali","Paneer Tikka","Chai","Lassi","Raita","Papad","Pickle"]},
{id:"place",n:"Places & Landmarks",e:"🗺️",w:["Taj Mahal","India Gate","Qutub Minar","Gateway of India","Red Fort","Lotus Temple","Charminar","Eiffel Tower","Statue of Liberty","Pyramids","Great Wall of China","Beach","Mountain","Desert","Jungle","Airport","Railway Station","Hospital","School","Temple","Zoo","Park","Market","Cinema Hall","Cricket Stadium"]},
{id:"sport",n:"Sports & Games",e:"🏏",w:["Cricket","Football","Kabaddi","Badminton","Tennis","Hockey","Chess","Carrom","Swimming","Boxing","Wrestling","Basketball","Volleyball","Table Tennis","Golf","Cycling","Running","Kho Kho","Skipping","Ludo","Snakes and Ladders","Kite Flying","Yoga","Archery","Skating"]},
{id:"home",n:"Around the House",e:"🏠",w:["Bed","Sofa","Fridge","Washing Machine","Pressure Cooker","Gas Stove","Ceiling Fan","Door","Window","Curtain","Broom","Bathtub","Shower","Tap","Sink","Mixer Grinder","Iron","Remote","Laptop","Wall Clock","Plant Pot","Shoe Rack","Doormat","Dining Table","Cupboard"]}];
const DAV=["🐯","🦁","🐼","🐨","🐸","🐵","🦊","🐶","🐱","🐰","🦄","🐙","🐧","🐢","🦋","🐝","🌻","🍕","🚀","⚽","🎸","👑","🌈","⭐"];
const DCOL=["#1d1340","#e11d48","#f97316","#facc15","#16a34a","#0891b2","#7c3aed","#8b5a2b","#ffffff"];
const DT={pick:5000,draw:60000,hint:30000,reveal:6000};
const dnrm=x=>String(x||"").toLowerCase().replace(/[^a-z0-9]/g,"");
const dProf=()=>{try{return JSON.parse(localStorage.getItem("pn_dprof"))||null}catch(e){return null}},dSetProf=p=>{try{localStorage.setItem("pn_dprof",JSON.stringify(p))}catch(e){}};
const dPid=()=>{let p=null;try{p=sessionStorage.getItem("pn_dpid")||localStorage.getItem("pn_dpid")}catch(e){}if(!p){p="p"+uid()+uid()}try{sessionStorage.setItem("pn_dpid",p);localStorage.setItem("pn_dpid",p)}catch(e){}return p};
const dTok=c=>{try{return localStorage.getItem("pn_dhost_"+c)}catch(e){return null}};
const dRooms=()=>{try{return JSON.parse(localStorage.getItem("pn_drooms"))||[]}catch(e){return[]}},dRoomAdd=(c,n,h)=>{const L=dRooms().filter(x=>x.c!=c);L.unshift({c:c,n:n,h:h?1:0,at:Date.now()});try{localStorage.setItem("pn_drooms",JSON.stringify(L.slice(0,12)))}catch(e){}};
const dLink=c=>(siteUrl()||SITE)+"?draw="+c;
let DG=null;
/* ---- live connection: Supabase Realtime broadcast (or a test bridge) ---- */
function loadSBJS(){if(window.supabase&&window.supabase.createClient)return Promise.resolve();return new Promise((res,rej)=>{const s=document.createElement("script");s.src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.49.4/dist/umd/supabase.js";s.onload=()=>res();s.onerror=()=>rej(new Error("lib"));document.head.appendChild(s)})}
function rtOpen(code,onMsg){
  if(window.__rtSend){window.__rtRecv=m=>onMsg(m.e,m.p);return Promise.resolve({send:(e,p)=>window.__rtSend({e:e,p:p}),close:()=>{window.__rtRecv=null}})}
  return loadSBJS().then(()=>new Promise((res,rej)=>{const sb=window.__sbc||(window.__sbc=window.supabase.createClient(SB.url,SB.key,{realtime:{params:{eventsPerSecond:40}}}));
    const ch=sb.channel("pn-draw-"+code,{config:{broadcast:{self:false}}});ch.on("broadcast",{event:"m"},m=>{const p=m.payload||{};onMsg(p.e,p.p)});
    let done=0;const to=setTimeout(()=>{if(!done){done=1;try{sb.removeChannel(ch)}catch(e){}rej(new Error("timeout"))}},12000);
    ch.subscribe(st=>{if(st==="SUBSCRIBED"&&!done){done=1;clearTimeout(to);res({send:(e,p)=>ch.send({type:"broadcast",event:"m",payload:{e:e,p:p}}),close:()=>{try{sb.removeChannel(ch)}catch(e){}}})}
      else if((st==="CHANNEL_ERROR"||st==="TIMED_OUT")&&!done){done=1;clearTimeout(to);rej(new Error(st))}})}))}
/* ---- screens ---- */
S.dhome=()=>{const P=dProf()||{},R=dRooms();return`<button class=back onclick="go('land')">🏠 Home</button><h1>🎨 Draw & Guess</h1><p class=mu>One person draws, everyone else races to guess. Play live on your phones: create a room and share the link.</p>
  <div class=card><b>Create a room</b><input id=drn placeholder="Room name, e.g. Friday Night Fun" maxlength=40 value="${E(V.drn||"")}" oninput="V.drn=this.value"><input id=dnm placeholder="Your name" maxlength=24 value="${E(V.dnm!=null?V.dnm:(P.n||(ME&&ME.n)||""))}" oninput="V.dnm=this.value"><div class=mu style="margin:4px 0">Your avatar</div>${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="dCreate()">➕ Create room</button><p class=mu style="font-size:12px;margin:0">These rooms are only for Draw & Guess. They're separate from Together Tales groups.</p></div>
  ${R.length?`<h2>Your rooms</h2>${R.map(x=>`<button class="btn l" style="text-align:left;display:flex;gap:10px;align-items:center" onclick="openDraw('${x.c}')"><span style="font-size:22px">🎨</span><span style="flex:1"><b>${E(x.n)}</b><br><small style="font-weight:600">${x.h?"👑 You created it":"Joined"} · code ${x.c}</small></span>›</button>`).join("")}`:""}
  <div class=card><b>Got a code?</b><div style="display:flex;gap:8px"><input id=drc placeholder="Room code" autocapitalize=characters style="flex:1;margin:0"><button class="btn l" style="width:auto;margin:0;padding:0 18px" onclick="openDraw(exCode($('drc').value))">Open</button></div></div>`};
const davPick=sel=>`<div class=chips style="gap:6px">${DAV.map(a=>`<button class="chip ${a==sel?"on":""}" style="font-size:22px;padding:4px 8px" onclick="V.dav='${a}';V.dnm=($('dnm')||{}).value!=null?$('dnm').value:V.dnm;render()">${a}</button>`).join("")}</div>`;
async function dCreate(){const rn=(V.drn||$("drn").value||"").trim(),nm=($("dnm").value||"").trim(),av=V.dav||(dProf()||{}).av||"🐯";if(!rn)return toast("Give the room a name");if(!nm)return toast("Enter your name");if(!sbOn())return toast("Internet is needed");
  toast("Creating room…");const tok="h"+uid()+uid()+uid();let code="",ok=0;
  for(let i=0;i<8&&!ok;i++){try{code=genCode();if(code==CATC||code==GDIR||code==DGK)continue;const g=await rpc("get_state",{p_code:code});if(g&&g.state&&Object.keys(g.state).length)continue;
    const w=await rpc("put_state",{p_code:code,p_state:{room:{name:rn,at:fmt(new Date()),hk:hsh(tok)},S:dBlank()},p_expected:g?g.version:0});if(w&&w.ok)ok=1}catch(e){}}
  if(!ok)return toast("Couldn't create the room. Check your internet.");
  try{localStorage.setItem("pn_dhost_"+code,tok)}catch(e){}dSetProf({n:nm,av:av});dRoomAdd(code,rn,1);openDraw(code)}
const dBlank=()=>({phase:"lobby",pl:{},order:[],dr:null,ch:[],word:"",cat:"",t0:0,hints:[],gs:[],max:100,cats:["obj","ani","emo","sweet"],used:[],rd:0,win:null});
async function openDraw(code){code=exCode(code);if(code.length!=8)return toast("Enter the 8-letter room code");dLeave();go("draw",{dc:code});V.dload=1;render();
  let g;try{g=await rpc("get_state",{p_code:code})}catch(e){V.dload=0;V.derr="📡 No internet. Connect and try again.";return render()}
  if(V.s!="draw"||V.dc!=code)return;V.dload=0;
  if(!g||!g.state||!g.state.room){V.derr="We couldn't find a Draw & Guess room with code "+code+".";return render()}
  const tok=dTok(code),host=!!(tok&&hsh(tok)==g.state.room.hk);
  DG={code:code,name:g.state.room.name,host:host,pid:dPid(),st:Object.assign(dBlank(),g.state.S||{}),off:0,rt:null,strokes:[],seen:{},chat:[],ver:g.version,key:"",live:0,db:null,lastSave:0};
  dRoomAdd(code,DG.name,host);
  if(host&&DG.st.phase!="lobby"&&DG.st.phase!="over"){DG.st.phase="lobby";DG.st.dr=null}
  const P=dProf();if(P&&P.n)return dConnect();render()}
function dJoin(){const nm=($("dnm").value||"").trim(),av=V.dav||(dProf()||{}).av||"🐯";if(!nm)return toast("Enter your name");dSetProf({n:nm,av:av});dConnect()}
async function dConnect(){if(!DG)return;const P=dProf();DG.me={n:P.n,av:P.av};render();
  try{DG.rt=await rtOpen(DG.code,dOnMsg)}catch(e){DG.err="live";return render()}
  DG.live=1;dSend("hello",{pid:DG.pid,n:P.n,av:P.av});
  if(DG.host){dAddPl(DG.pid,P.n,P.av);dLoadWords();DG.loop=setInterval(dTick,300)}
  DG.hb=setInterval(()=>dSend("hb",{pid:DG.pid}),3000);DG.tk=setInterval(dPatch,250);render()}
function dLeave(){if(!DG)return;try{clearInterval(DG.loop);clearInterval(DG.hb);clearInterval(DG.tk);clearInterval(DG.sf);DG.rt&&DG.rt.close()}catch(e){}DG=null}
function dSend(e,p){try{DG&&DG.rt&&DG.rt.send(e,p)}catch(e2){}}
const hnow=()=>Date.now()+(DG?DG.off:0);
/* ---- host: game rules ---- */
function dAddPl(pid,n,av){const S0=DG.st;if(!S0.pl[pid])S0.pl[pid]={n:n,av:av,s:0,at:Date.now()};else{S0.pl[pid].n=n;S0.pl[pid].av=av}DG.seen[pid]=Date.now();if(!S0.order.includes(pid))S0.order.push(pid)}
const dOnline=()=>{const t=Date.now();return DG.st.order.filter(p=>p==DG.pid||(DG.seen[p]&&t-DG.seen[p]<9000))};
function dBroadcast(save){if(!DG||!DG.host)return;dSend("state",{S:DG.st,now:Date.now()});dApply();if(save||Date.now()-DG.lastSave>15000)dSave()}
async function dSave(){if(!DG||!DG.host)return;DG.lastSave=Date.now();const code=DG.code,S0=JSON.parse(JSON.stringify(DG.st));try{for(let i=0;i<3;i++){const g=await rpc("get_state",{p_code:code});if(!g||!g.state||!g.state.room)return;const w=await rpc("put_state",{p_code:code,p_state:Object.assign({},g.state,{S:S0}),p_expected:g.version});if(w&&w.ok)return}}catch(e){}}
async function dLoadWords(){try{const g=await rpc("get_state",{p_code:DGK});if(g&&g.state&&g.state.cats&&g.state.cats.length){DG.db=g.state.cats}else{DG.db=DCATS;await rpc("put_state",{p_code:DGK,p_state:{cats:DCATS},p_expected:g?g.version:0})}}catch(e){DG.db=DG.db||DCATS}if(V.s=="draw")render()}
function dWords(){const db=DG.db||DCATS,out=[];db.filter(c=>DG.st.cats.includes(c.id)).forEach(c=>c.w.forEach(w=>out.push([w,c.n])));return out}
function dStart(){const S0=DG.st,on=dOnline();if(on.length<2)return toast("Wait for at least one more player to join");if(!S0.cats.length)return toast("Pick at least one category");
  const mx=Math.max(20,Math.min(1000,+(($("dmx")||{}).value)||S0.max||100));S0.max=mx;Object.values(S0.pl).forEach(p=>p.s=0);S0.used=[];S0.rd=0;S0.win=null;S0.dr=null;dNextTurn()}
function dNextTurn(){const S0=DG.st,on=dOnline();if(!on.length){S0.phase="lobby";return dBroadcast(1)}
  let i=S0.dr?S0.order.indexOf(S0.dr):-1,nx=null;for(let k=1;k<=S0.order.length;k++){const p=S0.order[(i+k)%S0.order.length];if(on.includes(p)){nx=p;break}}
  const all=dWords().filter(w=>!S0.used.includes(w[0]));const pool=all.length>=3?all:dWords();const ch=[];while(ch.length<3&&pool.length){const w=pool.splice(Math.floor(Math.random()*pool.length),1)[0];if(!ch.some(x=>x[0]==w[0]))ch.push(w)}
  Object.assign(S0,{phase:"pick",dr:nx,ch:ch.map(x=>x[0]),chc:ch.map(x=>x[1]),word:"",cat:"",t0:Date.now(),hints:[],gs:[],rd:S0.rd+1});DG.strokes=[];dSend("clear",{});dBroadcast(1)}
function dPicked(i){const S0=DG.st;if(S0.phase!="pick")return;const k=i==null?Math.floor(Math.random()*S0.ch.length):i;S0.word=S0.ch[k]||S0.ch[0];S0.cat=(S0.chc||[])[k]||"";S0.used.push(S0.word);S0.phase="draw";S0.t0=Date.now();S0.ch=[];dBroadcast(1)}
function dReveal(){const S0=DG.st;S0.phase="reveal";S0.t0=Date.now();dBroadcast(1)}
function dTick(){if(!DG||!DG.host||!DG.live)return;const S0=DG.st,t=Date.now()-S0.t0,on=dOnline();
  if(S0.phase=="pick"){if(!on.includes(S0.dr))return dNextTurn();if(t>DT.pick)dPicked(null)}
  else if(S0.phase=="draw"){const gu=on.filter(p=>p!=S0.dr);if(!on.includes(S0.dr)||t>DT.draw)return dReveal();if(gu.length&&gu.every(p=>S0.gs.includes(p))){if(S0.pl[S0.dr])S0.pl[S0.dr].s+=10;dSys("🎉 Everyone guessed it! "+(S0.pl[S0.dr]||{}).n+" gets +10 for the drawing");dReveal()}}
  else if(S0.phase=="reveal"){if(t>DT.reveal){const top=Object.entries(S0.pl).sort((a,b)=>b[1].s-a[1].s)[0];if(top&&top[1].s>=S0.max){S0.phase="over";S0.win=top[0];S0.t0=Date.now();dBroadcast(1)}else dNextTurn()}}
  if(Date.now()-(DG.lastB||0)>3000){DG.lastB=Date.now();dBroadcast(0)}}
function dSys(t,k){const m={pid:"",n:"",t:t,k:k||"sys"};dSend("chat",m);dAddChat(m)}
function dGuess(pid,t){const S0=DG.st;if(S0.phase!="draw"||pid==S0.dr||S0.gs.includes(pid)||!S0.pl[pid])return;if(dnrm(t)&&dnrm(t)==dnrm(S0.word)){S0.gs.push(pid);S0.pl[pid].s+=10;dSys("✅ "+S0.pl[pid].n+" guessed it! +10","ok");dBroadcast(0)}
  else{const m={pid:pid,n:S0.pl[pid].n,t:String(t).slice(0,60),k:dnrm(t)&&dnrm(S0.word).includes(dnrm(t))&&dnrm(t).length>=3?"close":"g"};dSend("chat",m);dAddChat(m)}}
function dHint(){const S0=DG.st;if(S0.phase!="draw")return;const L=[...S0.word].map((c,i)=>/[a-z0-9]/i.test(c)&&!S0.hints.includes(i)?i:-1).filter(i=>i>=0);if(L.length<=1||S0.hints.length>=Math.ceil(dnrm(S0.word).length/2))return;S0.hints.push(L[Math.floor(Math.random()*L.length)]);dSys("💡 Hint revealed");dBroadcast(0)}
/* ---- messages ---- */
function dOnMsg(e,p){if(!DG)return;p=p||{};
  if(e=="state"&&!DG.host){const k0=dKey();DG.st=p.S;DG.off=(p.now||Date.now())-Date.now();if(dKey()!=k0)render();else dPatch();return}
  if(e=="stroke"){DG.strokes.push(p);dDrawSeg(p);return}
  if(e=="clear"){DG.strokes=[];dClearCv();return}
  if(e=="strokes"){if(DG.st.dr!=DG.pid){DG.strokes=p.L||[];dRedraw()}return}
  if(e=="chat"){dAddChat(p);return}
  if(e=="end"){if(!DG.host){toast("The room's creator ended the game");DG.st=dBlank();DG.ended=1;render()}return}
  if(DG.host){if(e=="hello"){const isNew=!DG.st.pl[p.pid];dAddPl(p.pid,p.n,p.av);if(isNew)dSys("👋 "+p.n+" joined"+(DG.st.phase!="lobby"?" (starts at 0 points)":""));dBroadcast(0)}
    else if(e=="hb"){DG.seen[p.pid]=Date.now()}
    else if(e=="guess")dGuess(p.pid,p.t);
    else if(e=="pick"&&p.pid==DG.st.dr)dPicked(p.i);
    else if(e=="hint"&&p.pid==DG.st.dr)dHint()}
  if(e=="hello"&&DG.st.dr==DG.pid&&DG.strokes.length)dSend("strokes",{L:DG.strokes})}
function dApply(){const k0=DG.key;if(dKey()!=k0)render();else dPatch()}
const dKey=()=>!DG?"":[DG.st.phase,DG.st.dr,DG.st.word?1:0,DG.st.rd,DG.host?1:0].join("|");
function dAddChat(m){DG.chat.push(m);if(DG.chat.length>60)DG.chat.shift();dPatch()}
/* ---- player actions ---- */
function dDoGuess(){const el=$("dgi"),t=(el.value||"").trim();if(!t)return;el.value="";if(DG.host)dGuess(DG.pid,t);else dSend("guess",{pid:DG.pid,t:t})}
function dDoPick(i){if(DG.host)dPicked(i);else dSend("pick",{pid:DG.pid,i:i})}
function dDoHint(){if(hnow()-DG.st.t0<DT.hint)return toast("Hints unlock after 30 seconds");if(DG.host)dHint();else dSend("hint",{pid:DG.pid})}
async function dShare(){const t="🎨 Join my Draw & Guess room “"+DG.name+"” on Playnest!\n\n👉 Tap to join:\n"+dLink(DG.code)+"\n\nRoom code: "+DG.code;try{if(window.PlaynestApp&&PlaynestApp.share){PlaynestApp.share(t);return}if(navigator.share){await navigator.share({text:t});return}}catch(e){if(e&&e.name=="AbortError")return}try{await navigator.clipboard.writeText(t);toast("Invite copied. Paste it in WhatsApp or Messages")}catch(e){toast("Room code: "+DG.code)}}
async function dStopClear(){if(!DG||!DG.host)return;dSend("end",{});DG.st=dBlank();DG.strokes=[];DG.chat=[];dAddPl(DG.pid,DG.me.n,DG.me.av);dBroadcast(1);toast("🧹 Game stopped and cleared");render()}
async function dDelRoom(){if(!DG||!DG.host)return;const c=DG.code;dSend("end",{});try{const g=await rpc("get_state",{p_code:c});await rpc("put_state",{p_code:c,p_state:{},p_expected:g?g.version:0})}catch(e){return toast("Couldn't delete right now")}try{localStorage.removeItem("pn_dhost_"+c);localStorage.setItem("pn_drooms",JSON.stringify(dRooms().filter(x=>x.c!=c)))}catch(e){}dLeave();toast("🗑️ Room deleted");go("dhome")}
/* ---- canvas ---- */
let DCV=null,DPEN={c:"#1d1340",w:5};
function dMount(){const cv=$("dgc");if(!cv)return;DCV=cv;const r=cv.getBoundingClientRect(),dpr=Math.min(2,devicePixelRatio||1);cv.width=Math.round(r.width*dpr);cv.height=Math.round(r.height*dpr);dRedraw();
  if(DG.st.dr!=DG.pid||DG.st.phase!="draw")return;let cur=null,pend=[],last=null;
  const pt=ev=>{const b=cv.getBoundingClientRect();return[+((ev.clientX-b.left)/b.width).toFixed(4),+((ev.clientY-b.top)/b.height).toFixed(4)]};
  const flush=()=>{if(pend.length<2)return;const seg={c:DPEN.c,w:DPEN.w,p:pend};DG.strokes.push(seg);dSend("stroke",seg);pend=[pend[pend.length-1]]};
  cv.onpointerdown=ev=>{ev.preventDefault();cv.setPointerCapture(ev.pointerId);cur=1;const p=pt(ev);pend=[p,p];last=p;dDrawSeg({c:DPEN.c,w:DPEN.w,p:[p,[p[0]+.001,p[1]]]});clearInterval(DG.sf);DG.sf=setInterval(flush,90)};
  cv.onpointermove=ev=>{if(!cur)return;ev.preventDefault();const p=pt(ev);dDrawSeg({c:DPEN.c,w:DPEN.w,p:[last,p]});last=p;pend.push(p)};
  cv.onpointerup=cv.onpointercancel=()=>{if(!cur)return;cur=0;flush();clearInterval(DG.sf);pend=[]}}
function dDrawSeg(s){const cv=$("dgc");if(!cv||!s.p||s.p.length<2)return;const x=cv.getContext("2d"),W=cv.width,H=cv.height;x.strokeStyle=s.c;x.lineWidth=s.w*W/360;x.lineCap="round";x.lineJoin="round";x.beginPath();x.moveTo(s.p[0][0]*W,s.p[0][1]*H);for(let i=1;i<s.p.length;i++)x.lineTo(s.p[i][0]*W,s.p[i][1]*H);x.stroke()}
function dClearCv(){const cv=$("dgc");if(cv)cv.getContext("2d").clearRect(0,0,cv.width,cv.height)}
function dRedraw(){dClearCv();(DG?DG.strokes:[]).forEach(dDrawSeg)}
function dWipe(){if(!DG||DG.st.dr!=DG.pid)return;DG.strokes=[];dClearCv();dSend("clear",{})}
/* ---- live screen ---- */
const dMask=S0=>[...S0.word].map((c,i)=>/[a-z0-9]/i.test(c)?(S0.hints.includes(i)?c.toUpperCase():"_"):(c==" "?" ":c)).join(" ");
function dTop(){const S0=DG.st,left=S0.phase=="pick"?DT.pick:S0.phase=="draw"?DT.draw:S0.phase=="reveal"?DT.reveal:0,rem=Math.max(0,Math.ceil((left-(hnow()-S0.t0))/1000)),dr=S0.pl[S0.dr]||{},mine=S0.dr==DG.pid;
  if(S0.phase=="lobby")return`<b>Waiting to start</b> · ${dOnlineN()} here`;
  if(S0.phase=="over"){const w=S0.pl[S0.win]||{};return`🏆 <b>${E(w.av||"")} ${E(w.n||"")} wins!</b>`}
  if(S0.phase=="pick")return mine?`✏️ <b>Pick a word to draw</b> · ${rem}s`:`${E(dr.av||"")} <b>${E(dr.n||"")}</b> is choosing a word… ${rem}s`;
  if(S0.phase=="draw")return mine?`✏️ Draw: <b style="font-size:18px">${E(S0.word)}</b> <span class=mu>(${E(S0.cat)})</span> · ⏱️ <b>${rem}s</b>`:`${E(dr.av||"")} ${E(dr.n||"")} is drawing · ⏱️ <b>${rem}s</b><div style="font-size:22px;font-weight:900;letter-spacing:2px;margin-top:4px">${dMask(S0)}</div><div class=mu style="font-size:12px">${E(S0.cat)} · ${dnrm(S0.word).length} letters</div>`;
  if(S0.phase=="reveal")return`The word was <b style="font-size:20px">${E(S0.word)}</b> · ${S0.gs.length} guessed it`;return""}
const dOnlineN=()=>DG.host?dOnline().length:Object.keys(DG.st.pl).length;
function dScores(){const S0=DG.st,L=Object.entries(S0.pl).sort((a,b)=>b[1].s-a[1].s);return L.map(([p,x],i)=>`<span class="chip ${p==S0.dr?"on":""}" style="font-size:14px">${i==0&&x.s?"🥇":""}${E(x.av)} ${E(x.n)}${p==DG.pid?" (you)":""} · <b>${x.s}</b>${S0.gs.includes(p)?" ✅":""}${p==S0.dr&&S0.phase!="lobby"?" ✏️":""}</span>`).join("")}
function dChatH(){return DG.chat.slice(-8).map(m=>`<div style="font-size:14px;${m.k=="ok"?"color:#16a34a;font-weight:800":m.k=="sys"?"color:var(--mu);font-weight:700":""}">${m.n?`<b>${E(m.n)}:</b> `:""}${E(m.t)}${m.k=="close"?" <span style='color:#f97316;font-weight:800'>(close!)</span>":""}</div>`).join("")}
function dPatch(){if(!DG||V.s!="draw")return;const a=$("dg-top"),b=$("dg-sc"),c=$("dg-chat"),h=$("dg-hint");if(a)a.innerHTML=dTop();if(b)b.innerHTML=dScores();if(c){c.innerHTML=dChatH();c.scrollTop=c.scrollHeight}
  if(h){const ok=hnow()-DG.st.t0>=DT.hint;h.disabled=!ok;h.textContent=ok?"💡 Give a hint":"💡 Hint in "+Math.max(0,Math.ceil((DT.hint-(hnow()-DG.st.t0))/1000))+"s"}}
S.draw=()=>{const back=`<button class=back onclick="dLeave();go('dhome')">← Rooms</button> <button class=back onclick="dLeave();go('land')">🏠 Home</button>`;
  if(V.dload||(!DG&&!V.derr))return back+`<div style="text-align:center;padding:50px 0"><div style="font-size:48px">🎨</div><h2>Opening room…</h2></div>`;
  if(V.derr)return back+`<h1>🎨 Draw & Guess</h1><div class=card>${E(V.derr)}</div><button class=btn onclick="V.derr=null;openDraw('${V.dc}')">Try again</button>`;
  if(DG.err=="live")return back+`<h1>🎨 ${E(DG.name)}</h1><div class=card>📡 <b>Couldn't start the live connection.</b><p class=mu>Draw & Guess needs internet for everyone in the room. Check the connection and try again.</p></div><button class=btn onclick="DG.err=null;dConnect()">Try again</button>`;
  if(!DG.me){const P=dProf()||{};return back+`<div style="text-align:center"><div style="font-size:50px">🎨</div><h1 style="margin:4px 0">${E(DG.name)}</h1><div class=mu>Draw & Guess room · code ${DG.code}</div></div><div class=card><b>Join the game</b><input id=dnm placeholder="Your name" maxlength=24 value="${E(V.dnm!=null?V.dnm:(P.n||(ME&&ME.n)||""))}"><div class=mu style="margin:4px 0">Pick your avatar</div>${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="dJoin()">🎨 Join game</button></div>`}
  if(!DG.live)return back+`<div style="text-align:center;padding:50px 0"><div style="font-size:48px">📡</div><h2>Connecting live…</h2></div>`;
  const S0=DG.st,mine=S0.dr==DG.pid,host=DG.host;DG.key=dKey();
  let h=back+`<h1 style="margin:6px 0 2px">🎨 ${E(DG.name)}</h1><div class=mu style="font-size:13px">${host?"👑 You created this room · ":""}code ${DG.code} · first to ${S0.max} points</div>`;
  h+=`<div class=card id=dg-top style="text-align:center;margin-top:8px">${dTop()}</div>`;
  if(S0.phase=="lobby"||S0.phase=="over"){
    h+=`<div class=card><b>Players</b><div class=chips id=dg-sc style="margin-top:6px">${dScores()}</div><p class=mu style="font-size:12px;margin:6px 0 0">New players can join any time from the link, starting at 0 points.</p></div>`;
    if(host){const db=DG.db||DCATS;h+=`<h2>Game settings</h2><div class=card><b>Categories</b><div class="chips fill nopack" style="margin-top:6px">${db.map(c=>`<button class="chip ${S0.cats.includes(c.id)?"on":""}" onclick="dTogCat('${c.id}')">${c.e} ${E(c.n)}</button>`).join("")}</div><label class=mu style="display:block;margin-top:10px">Points to win</label><input id=dmx type=number min=20 max=1000 step=10 value="${S0.max||100}"><button class=btn onclick="dStart()">▶ ${S0.phase=="over"?"Play again":"Start game"}</button></div>`}
    else h+=`<div class=card style="text-align:center">⏳ Waiting for the room's creator to start the game…</div>`}
  else{
    if(S0.phase=="pick"&&mine)h+=`<div class=card><b>Pick one to draw:</b>${S0.ch.map((w,i)=>`<button class="opt" onclick="dDoPick(${i})">${E(w)} <span class=mu style="font-size:13px">· ${E((S0.chc||[])[i]||"")}</span></button>`).join("")}</div>`;
    h+=`<div style="position:relative;background:#fff;border-radius:18px;box-shadow:var(--sh);border:2px solid var(--bd);touch-action:none"><canvas id=dgc style="display:block;width:100%;aspect-ratio:4/3;border-radius:16px;touch-action:none;${mine&&S0.phase=="draw"?"cursor:crosshair":""}"></canvas>${S0.phase=="reveal"?`<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,.75);border-radius:16px;font-size:26px;font-weight:900;color:#1d1340;text-align:center;padding:10px">🎯 ${E(S0.word)}</div>`:""}</div>`;
    if(mine&&S0.phase=="draw")h+=`<div class=chips style="margin-top:8px;gap:6px">${DCOL.map(c=>`<button aria-label="Colour" onclick="DPEN.c='${c}';DPEN.w=${c=="#ffffff"?18:5};render()" style="width:34px;height:34px;border-radius:50%;border:${DPEN.c==c?"3px solid #7c3aed":"1px solid #bbb"};background:${c}">${c=="#ffffff"?"🧽":""}</button>`).join("")}<button class=chip onclick="DPEN.w=DPEN.w==5?10:5;render()">${DPEN.w>=10?"✏️ Thin":"🖌️ Thick"}</button><button class=chip onclick="dWipe()">🗑️ Clear</button><button class=chip id=dg-hint onclick="dDoHint()">💡 Hint</button></div>`;
    if(!mine&&S0.phase=="draw"&&!S0.gs.includes(DG.pid))h+=`<div style="display:flex;gap:8px;margin-top:8px"><input id=dgi placeholder="Type your guess…" autocomplete=off style="flex:1;margin:0" onkeydown="if(event.key=='Enter')dDoGuess()"><button class=btn style="width:auto;margin:0;padding:0 18px" onclick="dDoGuess()">Guess</button></div>`;
    else if(!mine&&S0.phase=="draw")h+=`<div class=card style="text-align:center;color:#16a34a;font-weight:800">✅ You got it! Wait for the others…</div>`;
    h+=`<div class=card id=dg-chat style="max-height:150px;overflow:auto;margin-top:8px">${dChatH()}</div><div class=card><div class=chips id=dg-sc>${dScores()}</div></div>`}
  h+=`<button class="btn l" onclick="dShare()">📨 Share room link</button>`;
  if(host)h+=`<button class="btn l" onclick="cfm('dsc',dStopClear)">${V.cf=="dsc"?"Confirm: stop and clear the game":"🧹 Stop & clear game"}</button><button class="btn l" style="color:#e11d74" onclick="cfm('ddr',dDelRoom)">${V.cf=="ddr"?"Confirm: delete this room":"🗑️ Delete room"}</button>`;
  setTimeout(()=>{dMount();dPatch()},0);return h};
function dTogCat(id){const S0=DG.st;S0.cats=S0.cats.includes(id)?S0.cats.filter(x=>x!=id):S0.cats.concat([id]);DG.st.max=+(($("dmx")||{}).value)||S0.max;dBroadcast(0);render()}
