
/* ===================== 🎬 Dumb Charades: Bollywood (one phone, 2 teams) ===================== */
const CHK="pn_charades",CHPICK=30000;
let CH=null,CHT=null,CHAC=null,CHWL=null;
try{CH=JSON.parse(localStorage.getItem(CHK))}catch(e){CH=null}
const chSave=()=>{try{CH?localStorage.setItem(CHK,JSON.stringify(CH)):localStorage.removeItem(CHK)}catch(e){}};
const chRecent=()=>{try{return JSON.parse(localStorage.getItem("pn_chr_recent"))||[]}catch(e){return[]}};
const CHERA={all:["All movies",()=>true],old:["Classics (before 1990)",m=>m[1]<1990],n90:["1990s",m=>m[1]>=1990&&m[1]<2000],n00:["2000s",m=>m[1]>=2000&&m[1]<2010],new:["2010 onwards",m=>m[1]>=2010]};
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
async function chWake(on){try{if(on&&!CHWL&&navigator.wakeLock)CHWL=await navigator.wakeLock.request("screen");if(!on&&CHWL){CHWL.release();CHWL=null}}catch(e){}}
/* ---- game flow ---- */
function chStart(){const t1=($("cht1").value||"").trim()||"Team A",t2=($("cht2").value||"").trim()||"Team B",r=Math.max(1,Math.min(20,+$("chr").value||5)),mins=+(V.chm||2);
  chAudio();CH={t:[t1.slice(0,20),t2.slice(0,20)],sc:[0,0],rounds:r,secs:Math.round(mins*60),era:V.chera||"all",r:1,turn:0,ph:"ready",opts:[],pick:null,t0:0,pa:0,used:[],hist:[],w:0,e:0};chSave();render()}
function chPool(){const f=CHERA[CH.era]?CHERA[CH.era][1]:()=>true,rec=chRecent();let L=MOV.map((m,i)=>i).filter(i=>f(MOV[i])&&!CH.used.includes(i));const fresh=L.filter(i=>!rec.includes(i));if(fresh.length>=3)L=fresh;if(L.length<3)L=MOV.map((m,i)=>i).filter(i=>!CH.used.includes(i));return L}
function chShow(){chAudio();const L=chPool(),o=[];while(o.length<3&&L.length){o.push(L.splice(Math.floor(Math.random()*L.length),1)[0])}CH.opts=o;CH.ph="pick";CH.t0=Date.now();chSave();render()}
function chPick(i){if(!CH||CH.ph!="pick")return;CH.pick=i;CH.used.push(i);CH.opts.filter(x=>x!=i).forEach(x=>{});CH.ph="act";CH.t0=Date.now();CH.pa=0;CH.w=0;CH.e=0;CH.hide=0;
  try{const rec=chRecent().filter(x=>x!=i);rec.unshift(i);localStorage.setItem("pn_chr_recent",JSON.stringify(rec.slice(0,150)))}catch(e){}chWake(1);chSave();render()}
function chLeft(){if(!CH)return 0;if(CH.ph=="pick")return CHPICK-(Date.now()-CH.t0);if(CH.ph=="act")return CH.secs*1000-((CH.pa||Date.now())-CH.t0);return 0}
function chPause(){if(!CH||CH.ph!="act")return;if(CH.pa){CH.t0+=Date.now()-CH.pa;CH.pa=0}else CH.pa=Date.now();chSave();render()}
function chMark(ok){if(!CH||CH.ph!="act")return;const m=MOV[CH.pick];CH.hist.push({tm:CH.turn,m:CH.pick,ok:ok?1:0,s:Math.min(CH.secs,Math.round(((CH.pa||Date.now())-CH.t0)/1000))});if(ok){CH.sc[CH.turn]++;chYay()}
  chWake(0);CH.pick=null;CH.opts=[];CH.pa=0;if(CH.turn==1){CH.r++}CH.turn=1-CH.turn;CH.ph=CH.r>CH.rounds?"over":"ready";chSave();render();toast(ok?"✅ +1 for "+CH.t[CH.hist[CH.hist.length-1].tm]:"❌ No point this time")}
function chQuit(){CH=null;chSave();chWake(0);render()}
function chAgain(){const o=CH;CH={t:o.t,sc:[0,0],rounds:o.rounds,secs:o.secs,era:o.era,r:1,turn:0,ph:"ready",opts:[],pick:null,t0:0,pa:0,used:o.used.slice(-60),hist:[],w:0,e:0};chSave();render()}
const chFmt=ms=>{const s=Math.max(0,Math.ceil(ms/1000));return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")};
function chTick(){if(V.s!="chr"||!CH)return;const left=chLeft(),el=$("chr-t");
  if(CH.ph=="pick"){if(el)el.textContent=Math.max(0,Math.ceil(left/1000))+"s";if(left<=0){const i=CH.opts[Math.floor(Math.random()*CH.opts.length)];toast("⏰ Time's up, a movie was picked for you");chPick(i)}return}
  if(CH.ph=="act"&&!CH.pa){if(el){el.textContent=chFmt(left);el.classList.toggle("warn",left<=15000&&left>0);el.classList.toggle("up",left<=0)}
    if(!CH.w&&left<=15000&&CH.secs>15){CH.w=1;chSave();chWarn();toast("⚠️ 15 seconds left!")}
    if(!CH.e&&left<=0){CH.e=1;chSave();chEnd();const u=$("chr-up");if(u)u.style.display="block"}}}
if(!window.__chrT)window.__chrT=setInterval(chTick,200);
/* ---- screens ---- */
const chVb=c=>`<span class=chvb style="background:${VERD[c][1]}">${VERD[c][0]}</span>`;
function chBoard(){return`<div class=chsb>${[0,1].map(i=>`<div class="chtm ${CH.ph!="over"&&CH.turn==i?"on":""}"><div class=chtn>${E(CH.t[i])}</div><div class=chts>${CH.sc[i]}</div></div>`).join(`<div class=chvs>${CH.ph=="over"?"🏁":"Round<br><b>"+Math.min(CH.r,CH.rounds)+"/"+CH.rounds+"</b>"}</div>`)}</div>`}
S.chr=()=>{const back=`<button class="back hb" onclick="go('land')">🏡 Home</button>`;
  if(!CH){const m=V.chm||2,era=V.chera||"all";return back+`<div class=gbadge>🎬 Dumb Charades</div><h1 style="margin:4px 0 2px">Bollywood Charades</h1><p class=mu style="margin-top:0">Act out movie names without talking. 2 teams, one phone, ${MOV.length} movies.</p>${HOWTO("charades",1)}
    <div class=card><div class=cue>Set up your game</div><label class=mu>Team 1 name</label><input id=cht1 maxlength=20 value="${E(V.cht1||"Team A")}" oninput="V.cht1=this.value"><label class=mu>Team 2 name</label><input id=cht2 maxlength=20 value="${E(V.cht2||"Team B")}" oninput="V.cht2=this.value">
    <label class=mu>Rounds (each team acts once per round)</label><input id=chr type=number min=1 max=20 value="${V.chrn||5}" oninput="V.chrn=this.value">
    <div class=mu style="margin:8px 0 4px">Time to guess each movie</div><div class=chips>${[1,1.5,2,3,4,5].map(x=>`<button class="chip ${m==x?"on":""}" onclick="V.chm=${x};render()">${x<1.5||x>1.5?x+" min":"1½ min"}</button>`).join("")}</div>
    <div class=mu style="margin:8px 0 4px">Movies from</div><div class=chips>${Object.keys(CHERA).map(k=>`<button class="chip ${era==k?"on":""}" onclick="V.chera='${k}';render()">${CHERA[k][0]}</button>`).join("")}</div>
    <button class=btn style="margin-top:12px" onclick="chStart()">🎬 Start game</button></div>`}
  let h=back+`<div class=gbadge>🎬 Dumb Charades</div>`+chBoard();
  if(CH.ph=="ready"){h+=`<div class=cue>${E(CH.t[CH.turn])}: pick an actor and hand them the phone</div><div class=card style="text-align:center"><div style="font-size:54px">🎭</div><p style="margin:4px 0 10px;font-weight:700">Only the actor should look at the screen now!</p><button class=btn onclick="chShow()">🙈 I'm the actor: show me 3 movies</button></div>`}
  else if(CH.ph=="pick"){h+=`<div class=cue><span>Pick 1 movie to act · <b id=chr-t>${Math.ceil(chLeft()/1000)}s</b></span></div>`+CH.opts.map(i=>{const m=MOV[i];return`<button class="opt chmv" onclick="chPick(${i})"><div class=chmt>${E(m[0])}</div><div class=chmh><span>📅 ${m[1]}</span>${chVb(m[2])}</div><div class=chmc>⭐ ${E(m[3])}</div><div class=chgo>Act this ▶</div></button>`}).join("")}
  else if(CH.ph=="act"){const m=MOV[CH.pick],left=chLeft();h+=`<div class=chclock><div id=chr-t class="${left<=0?"up":left<=15000?"warn":""}">${chFmt(left)}</div><div id=chr-up class=chup style="display:${left<=0?"block":"none"}">⏰ Time's up!</div></div>
    <div class="card chact">${CH.hide?`<button class="btn l" onclick="CH.hide=0;render()">👁 Show movie name</button>`:`<div class=mu style="font-size:12px">Act this movie</div><div class=chmt style="font-size:26px">${E(m[0])}</div><div class=chmh><span>📅 ${m[1]}</span>${chVb(m[2])}</div><div class=chmc>⭐ ${E(m[3])}</div><button class="chip" style="margin-top:8px" onclick="CH.hide=1;render()">🙈 Hide name</button>`}</div>
    <div class=chbtns><button class="btn chok" onclick="chMark(1)">✅ Guessed! +1</button><button class="btn chno" onclick="chMark(0)">❌ Not guessed</button></div>
    <button class="btn l" onclick="chPause()">${CH.pa?"▶ Resume timer":"⏸ Pause timer"}</button>`}
  else if(CH.ph=="over"){const w=CH.sc[0]==CH.sc[1]?-1:CH.sc[0]>CH.sc[1]?0:1;h+=`<div class="card" style="text-align:center"><div style="font-size:56px">${w<0?"🤝":"🏆"}</div><h2 style="margin:4px 0">${w<0?"It's a tie!":E(CH.t[w])+" wins!"}</h2><p class=mu>${CH.sc[0]} : ${CH.sc[1]}</p></div>
    <div class=card><b>Movies played</b>${CH.hist.map(x=>`<div class=sbr style="padding:5px 0"><span style="flex:1">${x.ok?"✅":"❌"} ${E(MOV[x.m][0])} <span class=mu style="font-size:12px">· ${E(CH.t[x.tm])} · ${x.s}s</span></span></div>`).join("")}</div>
    <button class=btn onclick="chAgain()">🔁 Play again (same teams)</button><button class="btn l" onclick="chQuit()">⚙️ New game setup</button>`}
  if(CH.ph!="over")h+=`<button class="btn l" style="margin-top:14px" onclick="cfm('chq',chQuit)">${V.cf=="chq"?"Confirm: end this game":"🛑 End game"}</button>`;
  return h};
