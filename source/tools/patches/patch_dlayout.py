def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    # 1) drawing board keeps its shape when the phone rotates
    a=s.find('function chMount(){');b=s.find('cv.onpointerup=cv.onpointercancel=()=>{cur=null}}',a)+len('cv.onpointerup=cv.onpointercancel=()=>{cur=null}}')
    assert a>0 and b>a
    s=s[:a]+'''let CHREF=null;
function chMount(){const cv=$("chcv");if(!cv)return;const r=cv.getBoundingClientRect();if(r.width<10||r.height<10)return;const dpr=Math.min(2,window.devicePixelRatio||1);cv.width=Math.round(r.width*dpr);cv.height=Math.round(r.height*dpr);const x=cv.getContext("2d");x.scale(dpr,dpr);x.lineCap="round";x.lineJoin="round";
  const W=r.width,H=r.height;if(!CHREF||!CHS.length)CHREF={w:W,h:H};const k=Math.min(W/CHREF.w,H/CHREF.h),ox=(W-CHREF.w*k)/2,oy=(H-CHREF.h*k)/2,X=q=>[q[0]*CHREF.w*k+ox,q[1]*CHREF.h*k+oy];
  const seg=s=>{x.strokeStyle=s.c;x.lineWidth=s.w*k;x.beginPath();s.p.forEach((q,i)=>{const p=X(q);i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1])});if(s.p.length==1){const p=X(s.p[0]);x.lineTo(p[0]+.1,p[1])}x.stroke()};
  x.fillStyle="#fff";x.fillRect(0,0,W,H);CHS.forEach(seg);let cur=null;
  const pt=e=>{const b=cv.getBoundingClientRect();return[((e.clientX-b.left)-ox)/(CHREF.w*k),((e.clientY-b.top)-oy)/(CHREF.h*k)]};
  cv.onpointerdown=e=>{e.preventDefault();cv.setPointerCapture(e.pointerId);cur={c:CHPEN.c,w:CHPEN.w,p:[pt(e)]};CHS.push(cur);seg(cur)};
  cv.onpointermove=e=>{if(!cur)return;e.preventDefault();cur.p.push(pt(e));x.strokeStyle=cur.c;x.lineWidth=cur.w*k;x.beginPath();const n=cur.p.length,p0=X(cur.p[n-2]),p1=X(cur.p[n-1]);x.moveTo(p0[0],p0[1]);x.lineTo(p1[0],p1[1]);x.stroke()};
  cv.onpointerup=cv.onpointercancel=()=>{cur=null}}
if(!window.__chRs){window.__chRs=1;let t=0;addEventListener("resize",()=>{clearTimeout(t);t=setTimeout(()=>{if($("chcv"))chMount()},150)})}'''+s[b:]
    rep('function chWipe(){CHS=[];chMount()}','function chWipe(){CHS=[];CHREF=null;chMount()}')
    rep('CH.ask=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];CHF=0;','CH.ask=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];CHF=0;CHREF=null;')
    # 2) roomy drawing view (portrait) / side column (landscape)
    a=s.find('if(pb&&CH.hide){');b=s.find('setTimeout(chMount,0)}',a)+len('setTimeout(chMount,0)}')
    assert a>0 and b>a
    s=s[:a]+'''if(pb&&CH.hide){const tools=`<div class=chtools>${["#1d1340","#dc2626","#2563eb","#16a34a","#f59e0b","#7c3aed"].map(c=>`<button class="chcol ${CHPEN.c==c?"on":""}" data-c="${c}" aria-label="Colour" style="background:${c}" onclick="chPen('${c}')"></button>`).join("")}<button class="chcol ${CHPEN.c=="#ffffff"?"on":""}" data-c="#ffffff" aria-label="Eraser" style="background:#fff" onclick="chPen('#ffffff',22)">🧽</button><button class=chip onclick="chPen(CHPEN.c,CHPEN.w==5?11:5)">✏️/🖌️</button><button class=chip onclick="chUndo()">↩️</button><button class=chip onclick="chWipe()">🗑️</button></div>`,
      peek=CH.tvm?`<div class=mu style="font-size:11.5px;text-align:center;margin:4px 0">📺 Word stays hidden while casting</div><div id=chpk style="display:none"></div>`:`<button class="chip chpkb" onclick="chPeek()">👁 Show word 2s</button><div id=chpk class=chpeek style="display:none">${it.ty.e} ${E(it.t)}</div>`;
      setTimeout(()=>{document.body.classList.add("chd");chMount()},0);
      return`<div class=chdv><div class=chdmain><div class=chdtop><span class=chmini><b>${E(CH.t[0])}</b> ${CH.sc[0]} · <b>${E(CH.t[1])}</b> ${CH.sc[1]} · R${Math.min(CH.r,CH.rounds)}/${CH.rounds}</span><span class=chdname>${E(CH.t[CH.turn])} drawing</span><span id=chr-t class="chdt ${left<=0?"up":left<=15000?"warn":""}">${chFmt(left)}</span></div><div class=chdraw><canvas id=chcv></canvas></div><div id=chr-up class=chup style="display:${left<=0?"block":"none"};text-align:center">⏰ Time's up!</div></div>
      <div class=chdside>${tools}${peek}<div class=chbtns><button class="btn chok" onclick="chMark(1)">✅ Guessed! +1</button><button class="btn chno" onclick="chMark(0)">❌ Not guessed</button></div><button class="btn l" onclick="chPause()">${CH.pa?"▶ Resume":"⏸ Pause"}</button><button class="btn l" onclick="cfm('chq',chQuit)">${V.cf=="chq"?"Confirm: end game":"🛑 End game"}</button></div></div>`}'''+s[b:]
    # 3) cast tip
    rep('''<p class=mu style="font-size:12.5px;margin:6px 0">🙈 The word is hidden now, so the TV won't show it.</p>''','''<p class=mu style="font-size:12.5px;margin:6px 0">🙈 The word is hidden now, so the TV won't show it.<br>🔄 <b>Tip:</b> turn your phone sideways for a full-screen picture on the TV.</p>''')
    if path.endswith('.html'):
        rep('function render(){if(V.s!="draw"){','function render(){document.body.classList.remove("chd");if(V.s!="draw"){')
        rep('.chpeek{','''body.chd #app{max-width:none!important;padding:6px 8px!important}body.chd #app>*{animation:none!important}
.chdv{display:flex;flex-direction:column;gap:6px}.chdtop{display:flex;align-items:center;gap:8px;padding:2px 2px 4px}.chmini{font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1;min-width:0}.chdname{display:none}
#chr-t.chdt{font-size:30px;letter-spacing:1px;flex:0 0 auto}
.chdv .chdraw{height:calc(100svh - 205px);min-height:240px}.chdv .chdraw canvas{width:100%;height:100%;aspect-ratio:auto}
.chdside .chtools{margin-top:0}.chdside .chbtns .btn{margin:4px 0}.chdside .btn.l{margin:4px 0}.chpkb{display:block;margin:4px auto}
@media (orientation:landscape) and (max-height:600px){.chdv{display:grid;grid-template-columns:1fr 200px;gap:8px;height:calc(100svh - 12px)}.chdmain{display:flex;flex-direction:column;min-height:0}.chdv .chdraw{flex:1;height:auto;min-height:0}
  .chdside{display:flex;flex-direction:column;gap:4px;overflow:auto}.chdside .chtools{gap:4px}.chdside .chcol{width:28px;height:28px}.chdside .chbtns{flex-direction:column;gap:0}.chdside .btn{padding:9px 8px;font-size:14px}.chdname{display:inline;font-size:12px;font-weight:800;opacity:.8}}
.chpeek{''')
        s=s.replace('const APPV="6.6";','const APPV="6.7";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
