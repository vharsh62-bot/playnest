
/* ===================== 🎬 Dumb Charades + 🎨 Draw Drama team mode (one phone, 2 teams, offline) ===================== */
const CHPICK=30000;
let CH=null,CHM=null,CHAC=null,CHWL=null,CHS=[],CHPEN={c:"#1d1340",w:5};
const chKey=m=>m=="draw"?"pn_dteam":"pn_charades";
const chSave=()=>{try{CH?localStorage.setItem(chKey(CH.mode),JSON.stringify(CH)):localStorage.removeItem(chKey(CHM))}catch(e){}};
function chLoad(m){CHM=m;try{CH=JSON.parse(localStorage.getItem(chKey(m)))}catch(e){CH=null}if(CH){CH.mode=m;CH.types=CH.types||["m"];CH.used=(CH.used||[]).map(x=>typeof x=="number"?"m:"+x:x);if(typeof CH.pick=="number")CH.pick="m:"+CH.pick;CH.opts=(CH.opts||[]).map(x=>typeof x=="number"?"m:"+x:x);(CH.hist||[]).forEach(h=>{if(typeof h.m=="number")h.m="m:"+h.m})}}
const chRK=()=>"pn_chr_recent_"+(CHM||"act");
const chRecent=()=>{try{return(JSON.parse(localStorage.getItem(chRK()))||[]).filter(x=>typeof x=="string")}catch(e){return[]}};
const CHERA={all:["All years",()=>true],old:["Before 1990",y=>y<1990],n90:["1990s",y=>y>=1990&&y<2000],n00:["2000s",y=>y>=2000&&y<2010],new:["2010 onwards",y=>y>=2010]};
/* item types */
const CHTY={m:{n:"Bollywood Movies",e:"🎬",c:"#dc2626",L:()=>MOV,y:x=>x[1]},i:{n:"Hindi Muhavare",e:"💬",c:"#7c3aed",L:()=>MUH},a:{n:"Actors & Actresses",e:"🌟",c:"#d97706",L:()=>ACT},s:{n:"Bollywood Songs",e:"🎵",c:"#0891b2",L:()=>SNG,y:x=>x[2]}};
const chDC=()=>DCATS.filter(c=>!["bmov","bact","bsong"].includes(c.id));
const chTypes=m=>m=="draw"?["m","i","a","s"].concat(chDC().map(c=>"d"+c.id)):["m","i","a","s"];
const chTyInfo=t=>t[0]=="d"&&t.length>1?(()=>{const c=DCATS.find(x=>"d"+x.id==t);return c?{n:c.n,e:c.e,c:"#16a34a",L:()=>c.w}:null})():CHTY[t];
function chIt(id){const p=id.indexOf(":"),t=id.slice(0,p),n=+id.slice(p+1),T=chTyInfo(t),x=T?T.L()[n]:null;if(!x)return{t:"?",h:"",ty:T||{n:"",e:"",c:"#999"}};
  if(t=="m")return{ty:T,t:x[0],h:`<div class=chmh><span>📅 ${x[1]}</span>${chVb(x[2])}</div><div class=chmc>⭐ ${E(x[3])}</div>`};
  if(t=="i")return{ty:T,t:x[0],h:`<div class=chmc style="font-size:15px;font-weight:800">${E(x[1])}</div><div class=chmc>💡 Meaning: ${E(x[2])}</div>`};
  if(t=="a")return{ty:T,t:x[0],h:`<div class=chmh><span>${x[1]=="Actress"?"👩 Actress":"👨 Actor"}</span><span>🎬 Debut ${x[2]}</span></div><div class=chmc>⭐ Famous for: ${E(x[3])}</div>`};
  if(t=="s")return{ty:T,t:x[0],h:`<div class=chmh><span>🎬 ${E(x[1])}</span><span>📅 ${x[2]}</span></div><div class=chmc>🎤 ${E(x[3])}</div>`};
  return{ty:T,t:String(x),h:`<div class=chmc>${T.e} ${E(T.n)}</div>`}}
/* ---- sounds (made in the app, no internet needed) ---- */
function chAudio(){try{if(!CHAC)CHAC=new(window.AudioContext||window.webkitAudioContext)();if(CHAC.state=="suspended")CHAC.resume()}catch(e){}return CHAC}
function chTone(f0,f1,t,d,type,vol){const a=chAudio();if(!a)return;const o=a.createOscillator(),g=a.createGain(),s=a.currentTime+t;o.type=type||"sine";o.frequency.setValueAtTime(f0,s);if(f1)o.frequency.exponentialRampToValueAtTime(f1,s+d);g.gain.setValueAtTime(.0001,s);g.gain.exponentialRampToValueAtTime(vol||.35,s+.02);g.gain.exponentialRampToValueAtTime(.0001,s+d);o.connect(g);g.connect(a.destination);o.start(s);o.stop(s+d+.05)}
function chWarn(){[0,.32,.64].forEach(t=>{chTone(500,1100,t,.16,"square",.18);chTone(1100,600,t+.16,.12,"triangle",.22)});try{navigator.vibrate&&navigator.vibrate([120,80,120,80,120])}catch(e){}}
function chEnd(){const a=chAudio();if(!a)return;/* sad trombone: wah wah wah waaaah */
  const n=[[392,0,.42],[370,.46,.42],[349,.92,.42],[330,1.38,1.5]];n.forEach(([f,t,d],i)=>{const o=a.createOscillator(),g=a.createGain(),lp=a.createBiquadFilter(),s=a.currentTime+t;o.type="sawtooth";o.frequency.setValueAtTime(f,s);
    if(i==3){const l=a.createOscillator(),lg=a.createGain();l.frequency.value=6;lg.gain.value=9;l.connect(lg);lg.connect(o.frequency);l.start(s);l.stop(s+d);o.frequency.linearRampToValueAtTime(f*.92,s+d)}
    lp.type="lowpass";lp.frequency.setValueAtTime(700,s);lp.frequency.linearRampToValueAtTime(1600,s+.12);lp.frequency.linearRampToValueAtTime(600,s+d);
    g.gain.setValueAtTime(.0001,s);g.gain.exponentialRampToValueAtTime(.3,s+.05);g.gain.setValueAtTime(.3,s+d-.12);g.gain.exponentialRampToValueAtTime(.0001,s+d);o.connect(lp);lp.connect(g);g.connect(a.destination);o.start(s);o.stop(s+d+.05)});
  try{navigator.vibrate&&navigator.vibrate([400,150,400,150,800])}catch(e){}}
function chYay(){[523,659,784,1047].forEach((f,i)=>chTone(f,0,i*.09,.18,"triangle",.28))}
function chWake(on){setTimeout(awkUpd,0)}
/* ---- game flow ---- */
const chSel=()=>{const m=CHM||"act";V.chty=V.chty||{};if(!V.chty[m])V.chty[m]=m=="draw"?["m","dobj","dani","djob","i"].filter(t=>chTyInfo(t)):["m"];return V.chty[m]};
function chTog(t){const L=chSel(),i=L.indexOf(t);if(i>=0){if(L.length<=1)return toast("Pick at least one type");L.splice(i,1)}else L.push(t);render()}
function chStart(){chFull(1);const t1=($("cht1").value||"").trim()||"Team A",t2=($("cht2").value||"").trim()||"Team B",r=Math.max(1,Math.min(20,+$("chr").value||5)),mins=+(V.chm||2);
  chAudio();const surf=CHM=="draw"&&V.chsurf!="phone"?"paper":"phone";CH={mode:CHM||"act",surf:surf,tvm:(CHM=="draw"&&surf=="phone"&&V.chtv!==false)?1:0,types:chSel().slice(),t:[t1.slice(0,20),t2.slice(0,20)],sc:[0,0],rounds:r,secs:Math.round(mins*60),era:V.chera||"all",r:1,turn:0,ph:"ready",opts:[],pick:null,t0:0,pa:0,used:[],hist:[],w:0,e:0};chSave();render()}
function chPool(){const f=CHERA[CH.era]?CHERA[CH.era][1]:()=>true,rec=chRecent(),by={};
  CH.types.forEach(t=>{const T=chTyInfo(t);if(!T)return;by[t]=T.L().map((x,i)=>t+":"+i).filter((id,i)=>!CH.used.includes(id)&&(!T.y||f(T.y(T.L()[i]))));if(by[t].filter(id=>!rec.includes(id)).length>=3)by[t]=by[t].filter(id=>!rec.includes(id))});return by}
function chShow(){chAudio();chFull(1);if(CH&&CH.mode=="draw"&&chCasting()){if(!CH.waitStop){CH.waitStop=1;chStopCast();render()}return}if(CH)CH.waitStop=0;const by=chPool(),ks=Object.keys(by).filter(k=>by[k].length).sort(()=>Math.random()-.5),o=[];
  for(let n=0;o.length<3&&n<30;n++){const k=ks[n%Math.max(1,ks.length)];if(!k)break;const L=by[k];if(!L.length)continue;o.push(L.splice(Math.floor(Math.random()*L.length),1)[0])}
  if(o.length<3){CH.used=[];return chShow()}CH.opts=o;CH.ph="pick";CH.t0=Date.now();chSave();render()}
function chPick(id){if(!CH||CH.ph!="pick")return;CH.pick=id;CH.used.push(id);CH.ph="act";CH.t0=Date.now();CH.pa=CH.mode=="draw"&&CH.surf!="paper"?CH.t0:0;CH.wait=CH.mode=="draw"&&CH.surf!="paper"?1:0;CH.ask=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];CHF=0;CHREF=null;
  try{const rec=chRecent().filter(x=>x!=id);rec.unshift(id);localStorage.setItem(chRK(),JSON.stringify(rec.slice(0,200)))}catch(e){}chWake(1);chSave();render()}
function chLeft(){if(!CH)return 0;if(CH.ph=="pick")return CHPICK-(Date.now()-CH.t0);if(CH.ph=="act")return CH.secs*1000-((CH.pa||Date.now())-CH.t0);return 0}
let CHF=0;
function chFlash(){if(chCasting())return toast("📺 Not while sharing to the TV");CHF=Date.now()+2000;render();clearTimeout(window.__chfT);window.__chfT=setTimeout(()=>{CHF=0;if(V.s=="chr")render()},2050)}
function chPeek(){if(chCasting())return;const p=$("chpk");if(!p)return;p.style.display="block";clearTimeout(window.__chpT);window.__chpT=setTimeout(()=>{const q=$("chpk");if(q)q.style.display="none"},2000)}
const chNat=()=>{try{return!!(window.PlaynestApp&&PlaynestApp.tvCount)}catch(e){return false}};
const chCasting=()=>{try{return chNat()&&+PlaynestApp.castState()>0}catch(e){return false}};
function chDraw(){CHF=0;if(!CH)return;if(CH.tvm){if(chNat()){if(chCasting()){toast("📺 Already showing on the TV. Timer started");return chGo()}
      if(!(+PlaynestApp.tvCount()>0)){toast("📱 No TV found nearby. Drawing on the phone");return chGo()}
      CH.nat=1;try{PlaynestApp.openCast()}catch(e){}}else CH.nat=0;CH.ask=1;chSave();render();return}chGo()}
function chStopCast(){try{PlaynestApp.openCast()}catch(e){}}
function chGo(){if(!CH||CH.ph!="act")return;CH.ask=0;CH.hide=1;CH.wait=0;CH.t0=Date.now();CH.pa=0;chWake(1);chSave();render()}
function chSkipTv(){chGo();toast("⏭️ No TV this turn. Timer started")}
function chNoTv(){if(CH)CH.tvm=0;chGo();toast("📱 TV sharing turned off for this game")}
function chPause(){if(!CH||CH.ph!="act"||CH.wait)return;if(CH.pa){CH.t0+=Date.now()-CH.pa;CH.pa=0}else CH.pa=Date.now();chSave();render()}
function chMark(ok){if(!CH||CH.ph!="act")return;CH.hist.push({tm:CH.turn,m:CH.pick,ok:ok?1:0,s:Math.min(CH.secs,Math.round(((CH.pa||Date.now())-CH.t0)/1000))});if(ok){CH.sc[CH.turn]++;chYay()}
  const wasCast=CH.mode=="draw"&&CH.tvm&&chCasting();chWake(0);CH.pick=null;CH.opts=[];CH.pa=0;CHS=[];if(wasCast)setTimeout(chStopCast,600);if(CH.turn==1){CH.r++}CH.turn=1-CH.turn;CH.ph=CH.r>CH.rounds?"over":"ready";if(CH.ph=="over")chFull(0);chSave();render();toast(ok?"✅ +1 for "+CH.t[CH.hist[CH.hist.length-1].tm]:"❌ No point this time")}
function chFull(on){try{if(window.PlaynestApp&&PlaynestApp.fullscreen){PlaynestApp.fullscreen(!!on);return}const d=document,fe=d.fullscreenElement||d.webkitFullscreenElement;if(on&&!fe){const el=d.documentElement,rq=el.requestFullscreen||el.webkitRequestFullscreen;if(rq){const p=rq.call(el,{navigationUI:"hide"});p&&p.catch&&p.catch(()=>{})}}if(!on&&fe){const ex=d.exitFullscreen||d.webkitExitFullscreen;ex&&ex.call(d)}}catch(e){}}
function chDnd(){if(!CH)return;CH.dnd=1;chSave();render()}
function chQuit(){chFull(0);CH=null;chSave();chWake(0);render()}
function chAgain(){const o=CH;CH={mode:o.mode,surf:o.surf,tvm:o.tvm,types:o.types,t:o.t,sc:[0,0],rounds:o.rounds,secs:o.secs,era:o.era,r:1,turn:0,ph:"ready",opts:[],pick:null,t0:0,pa:0,used:o.used.slice(-80),hist:[],w:0,e:0};chSave();render()}
const chFmt=ms=>{const s=Math.max(0,Math.ceil(ms/1000));return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")};
function chTick(){if(V.s!="chr"||!CH)return;if(CH.ph=="act"&&CH.ask&&CH.nat&&chCasting()){chGo();toast("📺 TV connected. Timer started");return}
  if(CH.ph=="ready"&&CH.waitStop&&!chCasting()){CH.waitStop=0;chShow();return}const left=chLeft(),el=$("chr-t");
  if(CH.ph=="pick"){if(el)el.textContent=Math.max(0,Math.ceil(left/1000))+"s";if(left<=0){const i=CH.opts[Math.floor(Math.random()*CH.opts.length)];toast("⏰ Time's up, one was picked for you");chPick(i)}return}
  if(CH.ph=="act"&&!CH.pa){if(el){el.textContent=chFmt(left);el.classList.toggle("warn",left<=15000&&left>0);el.classList.toggle("up",left<=0)}
    if(!CH.w&&left<=15000&&CH.secs>15){CH.w=1;chSave();chWarn();toast("⚠️ 15 seconds left!")}
    if(!CH.e&&left<=0){CH.e=1;chSave();chEnd();const u=$("chr-up");if(u)u.style.display="block"}}}
if(!window.__chrT)window.__chrT=setInterval(chTick,200);
/* ---- offline drawing board (team mode) ---- */
let CHREF=null;
function chMount(){const cv=$("chcv");if(!cv)return;const r=cv.getBoundingClientRect();if(r.width<10||r.height<10)return;const dpr=Math.min(2,window.devicePixelRatio||1);cv.width=Math.round(r.width*dpr);cv.height=Math.round(r.height*dpr);const x=cv.getContext("2d");x.scale(dpr,dpr);x.lineCap="round";x.lineJoin="round";
  const W=r.width,H=r.height;if(!CHREF||!CHS.length)CHREF={w:W,h:H};const k=Math.min(W/CHREF.w,H/CHREF.h),ox=(W-CHREF.w*k)/2,oy=(H-CHREF.h*k)/2,X=q=>[q[0]*CHREF.w*k+ox,q[1]*CHREF.h*k+oy];
  const seg=s=>{x.strokeStyle=s.c;x.lineWidth=s.w*k;x.beginPath();s.p.forEach((q,i)=>{const p=X(q);i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1])});if(s.p.length==1){const p=X(s.p[0]);x.lineTo(p[0]+.1,p[1])}x.stroke()};
  x.fillStyle="#fff";x.fillRect(0,0,W,H);CHS.forEach(seg);let cur=null;
  const pt=e=>{const b=cv.getBoundingClientRect();return[((e.clientX-b.left)-ox)/(CHREF.w*k),((e.clientY-b.top)-oy)/(CHREF.h*k)]};
  cv.onpointerdown=e=>{e.preventDefault();cv.setPointerCapture(e.pointerId);cur={c:CHPEN.c,w:CHPEN.w,p:[pt(e)]};CHS.push(cur);seg(cur)};
  cv.onpointermove=e=>{if(!cur)return;e.preventDefault();cur.p.push(pt(e));x.strokeStyle=cur.c;x.lineWidth=cur.w*k;x.beginPath();const n=cur.p.length,p0=X(cur.p[n-2]),p1=X(cur.p[n-1]);x.moveTo(p0[0],p0[1]);x.lineTo(p1[0],p1[1]);x.stroke()};
  cv.onpointerup=cv.onpointercancel=()=>{cur=null}}
if(!window.__chRs){window.__chRs=1;let t=0;addEventListener("resize",()=>{clearTimeout(t);t=setTimeout(()=>{if($("chcv"))chMount()},150)})}
function chPen(c,w){CHPEN={c:c,w:w||CHPEN.w};document.querySelectorAll(".chcol").forEach(b=>b.classList.toggle("on",b.dataset.c==c))}
function chWipe(){CHS=[];CHREF=null;chMount()}
function chUndo(){CHS.pop();chMount()}
/* ---- screens ---- */
const chVb=c=>`<span class=chvb style="background:${VERD[c][1]}">${VERD[c][0]}</span>`;
const chTag=T=>`<span class=chty style="background:${T.c}">${T.e} ${E(T.n)}</span>`;
function chBoard(){return`<div class=chsb>${[0,1].map(i=>`<div class="chtm ${CH.ph!="over"&&CH.turn==i?"on":""}"><div class=chtn>${E(CH.t[i])}</div><div class=chts>${CH.sc[i]}</div></div>`).join(`<div class=chvs>${CH.ph=="over"?"🏁":"<span>Round<br><b style='font-size:15px'>"+Math.min(CH.r,CH.rounds)+"/"+CH.rounds+"</b></span>"}</div>`)}</div>`}
S.chr=()=>{const md=V.chmode=="draw"?"draw":"act",dr=md=="draw";if(CHM!=md||(CH&&CH.mode!=md))chLoad(md);
  const back=dr?`<button class="back hb" onclick="go('land')">🏡 Home</button> <button class=back onclick="go('dhome')">← Draw Drama</button>`:`<button class="back hb" onclick="go('land')">🏡 Home</button>`,badge=dr?`<div class=gbadge>🎨 Draw Drama · 2 teams</div>`:`<div class=gbadge>🎬 Dumb Charades</div>`;
  const W=dr?{who:"drawer",do:"Draw",now:"🎨 DRAW NOW!",em:"✏️",ic:"🎨"}:{who:"actor",do:"Act",now:"🎭 ACT NOW!",em:"🎭",ic:"🎭"};
  if(!CH){const m=V.chm||2,era=V.chera||"all",sel=chSel(),hasY=sel.includes("m")||sel.includes("s");
    return back+badge+`<h1 style="margin:4px 0 2px">${dr?"Draw & guess in teams":"Bollywood Charades"}</h1><p class=mu style="margin-top:0">${dr?"One phone, no internet. The drawer draws, their team guesses.":"Act it out without talking. 2 teams, one phone, no internet."}</p>${HOWTO(dr?"dteam":"charades",1)}
    <div class=card><div class=cue>Set up your game</div><label class=mu>Team 1 name</label><input id=cht1 maxlength=20 value="${E(V.cht1||"Team A")}" oninput="V.cht1=this.value"><label class=mu>Team 2 name</label><input id=cht2 maxlength=20 value="${E(V.cht2||"Team B")}" oninput="V.cht2=this.value">
    <label class=mu>Rounds (each team ${dr?"draws":"acts"} once per round)</label><input id=chr type=number min=1 max=20 value="${V.chrn||5}" oninput="V.chrn=this.value">
    <div class=mu style="margin:8px 0 4px"><b>What to ${dr?"draw":"act"}</b> · tap to pick one or more</div><div class=chips>${chTypes(md).map(t=>{const T=chTyInfo(t);return T?`<button class="chip ${sel.includes(t)?"on":""}" onclick="chTog('${t}')">${sel.includes(t)?"✓ ":""}${T.e} ${E(T.n)}</button>`:""}).join("")}</div>
    <div class=mu style="margin:8px 0 4px">Time to guess each one</div><div class=chips>${[1,1.5,2,3,4,5].map(x=>`<button class="chip ${m==x?"on":""}" onclick="V.chm=${x};render()">${x==1.5?"1½ min":x+" min"}</button>`).join("")}</div>
    ${hasY?`<div class=mu style="margin:8px 0 4px">Movies & songs from</div><div class=chips>${Object.keys(CHERA).map(k=>`<button class="chip ${era==k?"on":""}" onclick="V.chera='${k}';render()">${CHERA[k][0]}</button>`).join("")}</div>`:""}
    ${dr?`<div class=mu style="margin:8px 0 4px"><b>Where will you draw?</b></div><div class=chips><button class="chip ${V.chsurf!="phone"?"on":""}" onclick="V.chsurf='paper';render()">🖍️ On paper or a board</button><button class="chip ${V.chsurf=="phone"?"on":""}" onclick="V.chsurf='phone';render()">📱 On the phone</button></div><div class=mu style="font-size:12px;margin-top:4px">${V.chsurf!="phone"?"The phone shows only the hidden word and the timer. Draw on paper, a whiteboard or a slate.":"Draw on the phone's drawing board."}</div>`:""}
    ${dr&&V.chsurf=="phone"?`<div class=mu style="margin:8px 0 4px">Show the drawing on a TV</div><button class="chip ${V.chtv!==false?"on":""}" onclick="V.chtv=V.chtv===false?true:false;render()">📺 Screen cast to TV: ${V.chtv!==false?"On":"Off"}</button><div class=mu style="font-size:12px;margin-top:4px">${V.chtv!==false?"Each turn, the timer waits until the drawer's screen is on the TV.":"Everyone watches the phone."}</div>`:""}
    <button class=btn style="margin-top:12px" onclick="chStart()">${W.ic} Start game</button></div>`}
  let h=back+badge+chBoard();
  if(CH.ph=="ready"&&!CH.dnd)h+=`<div class="card chdnd"><b style="font-size:16px">🔕 Turn on Do Not Disturb</b><p style="margin:4px 0 6px;font-size:14px">So messages and calls don't pop up during the timer${CH.tvm?", or show on the TV":""}.</p><div class=chsteps><div>🤖 <b>Android:</b> swipe down from the top, tap <b>Do Not Disturb</b>.</div><div>🍎 <b>iPhone:</b> open Control Center, tap <b>Focus</b>, then <b>Do Not Disturb</b>.</div></div><button class="btn l" style="margin-top:8px" onclick="chDnd()">👍 Done, hide this</button></div>`;
  if(CH.ph=="ready"){h+=`<div class=cue>${E(CH.t[CH.turn])}: pick ${W.who=="actor"?"an":"a"} ${W.who} and hand them the phone</div><div class=card style="text-align:center"><div style="font-size:54px">${dr?"🖍️":"🎭"}</div><p style="margin:4px 0 10px;font-weight:700">Only the ${W.who} should look at the screen now!</p><button class=btn onclick="chShow()">${CH.waitStop?"⏳ Stopping TV sharing…":`🙈 I'm the ${W.who}: show me 3 options`}</button></div>`}
  else if(CH.ph=="pick"){h+=`<div class=cue>Pick 1 to ${W.do.toLowerCase()}, quick!</div><div class=chclock><div id=chr-t class=chpk>${Math.ceil(chLeft()/1000)}s</div></div>`+CH.opts.map(id=>{const it=chIt(id);return`<button class="opt chmv" onclick="chPick('${id}')">${chTag(it.ty)}<div class=chmt>${E(it.t)}</div>${it.h}<div class=chgo>${W.em} ${W.do} this ▶</div></button>`}).join("")}
  else if(CH.ph=="act"){const pb=dr&&CH.surf!="paper",it=chIt(CH.pick),left=chLeft(),clk=`<div class=chclock><div id=chr-t class="${left<=0?"up":left<=15000?"warn":""}">${chFmt(left)}</div><div id=chr-up class=chup style="display:${left<=0?"block":"none"}">⏰ Time's up!</div>${CH.wait?`<div class=mu style="font-weight:800">⏸ Timer starts when drawing starts</div>`:""}</div>`;
    if(pb&&CH.ask){h+=clk+`<div class="card chcast"><div class=chnow style="background:linear-gradient(135deg,#0891b2,#0e7490);animation:none">📺 CAST TO TV</div>${CH.nat?`<b style="font-size:17px;display:block;margin:4px 0 6px">Smart View is open: tap your TV</b><p style="font-size:14px;margin:0 0 6px">⏱️ The timer starts by itself as soon as the TV shows this screen.</p><button class="btn l" onclick="chStopCast()">📺 Open Smart View again</button>`:`<b style="font-size:17px;display:block;margin:4px 0 6px">Share this phone's screen on the TV now</b>`}<div class=chsteps style="${CH.nat?"display:none":""}"><div>🤖 <b>Android:</b> swipe down twice, tap <b>Screen Cast</b>, <b>Smart View</b> or <b>Cast</b>, then pick your TV.</div><div>🍎 <b>iPhone:</b> open Control Center, tap <b>Screen Mirroring</b>, then pick your TV.</div><div>📺 <b>Chromecast:</b> or use the Google Home app: your TV, then <b>Cast my screen</b>.</div></div><p class=mu style="font-size:12.5px;margin:6px 0">🙈 The word is hidden now, so the TV won't show it.<br>🔄 <b>Tip:</b> turn your phone sideways for a full-screen picture on the TV.<br>🔕 Turn on <b>Do Not Disturb</b> first, so messages don't pop up on the TV.</p><button class="btn chok" onclick="chGo()">✅ It's on the TV: start timer</button><button class="btn l" onclick="chSkipTv()">⏭️ Skip TV, start timer</button><button class="btn l" onclick="chNoTv()">📱 Turn off TV for this game</button></div>`;return h+`<button class="btn l" style="margin-top:14px" onclick="cfm('chq',chQuit)">${V.cf=="chq"?"Confirm: end this game":"🛑 End game"}</button>`}
    if(pb&&CH.hide){const tools=`<div class=chtools>${["#1d1340","#dc2626","#2563eb","#16a34a","#f59e0b","#7c3aed"].map(c=>`<button class="chcol ${CHPEN.c==c?"on":""}" data-c="${c}" aria-label="Colour" style="background:${c}" onclick="chPen('${c}')"></button>`).join("")}<button class="chcol ${CHPEN.c=="#ffffff"?"on":""}" data-c="#ffffff" aria-label="Eraser" style="background:#fff" onclick="chPen('#ffffff',22)">🧽</button><button class=chip onclick="chPen(CHPEN.c,CHPEN.w==5?11:5)">✏️/🖌️</button><button class=chip onclick="chUndo()">↩️</button><button class=chip onclick="chWipe()">🗑️</button></div>`,
      peek=CH.tvm?`<div class=mu style="font-size:11.5px;text-align:center;margin:4px 0">📺 Word stays hidden while casting</div><div id=chpk style="display:none"></div>`:`<button class="chip chpkb" onclick="chPeek()">👁 Show word 2s</button><div id=chpk class=chpeek style="display:none">${it.ty.e} ${E(it.t)}</div>`;
      setTimeout(()=>{document.body.classList.add("chd");chMount()},0);
      return`<div class=chdv><div class=chdmain><div class=chdtop><span class=chmini><b>${E(CH.t[0])}</b> ${CH.sc[0]} · <b>${E(CH.t[1])}</b> ${CH.sc[1]} · R${Math.min(CH.r,CH.rounds)}/${CH.rounds}</span><span class=chdname>${E(CH.t[CH.turn])} drawing</span><span id=chr-t class="chdt ${left<=0?"up":left<=15000?"warn":""}">${chFmt(left)}</span></div><div class=chdraw><canvas id=chcv></canvas></div><div id=chr-up class=chup style="display:${left<=0?"block":"none"};text-align:center">⏰ Time's up!</div></div>
      <div class=chdside>${tools}${peek}<div class=chbtns><button class="btn chok" onclick="chMark(1)">✅ Guessed! +1</button><button class="btn chno" onclick="chMark(0)">❌ Not guessed</button></div><button class="btn l" onclick="chPause()">${CH.pa?"▶ Resume":"⏸ Pause"}</button><button class="btn l" onclick="cfm('chq',chQuit)">${V.cf=="chq"?"Confirm: end game":"🛑 End game"}</button></div></div>`}
    else{const fl=Date.now()<CHF;h+=clk+`<div class="card chact"><div class=chnow>${W.now}</div><div>${chTag(it.ty)}</div>${fl?`<div class=chflash><div class=chmt style="font-size:26px">${E(it.t)}</div>${it.h}<div class=chbar></div></div>`:`<div class=chhid><div style="font-size:40px">🙈</div><b>Hidden so nobody else sees it</b><div class=mu style="font-size:12.5px">Only the ${W.who} should look when showing it</div></div>`}<button class="btn chshow" onclick="chFlash()">👁 Show for 2 seconds</button>${pb?`<button class=btn style="margin-top:8px" onclick="chDraw()">✏️ Start drawing</button>`:""}</div>`}
    h+=`<div class=chbtns><button class="btn chok" onclick="chMark(1)">✅ Guessed! +1</button><button class="btn chno" onclick="chMark(0)">❌ Not guessed</button></div>${CH.wait?"":`<button class="btn l" onclick="chPause()">${CH.pa?"▶ Resume timer":"⏸ Pause timer"}</button>`}`}
  else if(CH.ph=="over"){const w=CH.sc[0]==CH.sc[1]?-1:CH.sc[0]>CH.sc[1]?0:1;h+=`<div class="card" style="text-align:center"><div style="font-size:56px">${w<0?"🤝":"🏆"}</div><h2 style="margin:4px 0">${w<0?"It's a tie!":E(CH.t[w])+" wins!"}</h2><p class=mu>${CH.sc[0]} : ${CH.sc[1]}</p></div>
    <div class=card><b>Played</b>${CH.hist.map(x=>{const it=chIt(x.m);return`<div class=sbr style="padding:5px 0"><span style="flex:1">${x.ok?"✅":"❌"} ${it.ty.e} ${E(it.t)} <span class=mu style="font-size:12px">· ${E(CH.t[x.tm])} · ${x.s}s</span></span></div>`}).join("")}</div>
    <button class=btn onclick="chAgain()">🔁 Play again (same teams)</button><button class="btn l" onclick="chQuit()">⚙️ New game setup</button>`}
  if(CH.ph!="over")h+=`<button class="btn l" style="margin-top:14px" onclick="cfm('chq',chQuit)">${V.cf=="chq"?"Confirm: end this game":"🛑 End game"}</button>`;
  return h};
