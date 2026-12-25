def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    rep('function chQuit(){','''function chFull(on){try{const d=document,fe=d.fullscreenElement||d.webkitFullscreenElement;if(on&&!fe){const el=d.documentElement,rq=el.requestFullscreen||el.webkitRequestFullscreen;if(rq){const p=rq.call(el,{navigationUI:"hide"});p&&p.catch&&p.catch(()=>{})}}if(!on&&fe){const ex=d.exitFullscreen||d.webkitExitFullscreen;ex&&ex.call(d)}}catch(e){}}
function chDnd(){if(!CH)return;CH.dnd=1;chSave();render()}
function chQuit(){chFull(0);''')
    # go full screen on taps that start a turn (needs a tap)
    rep('function chShow(){chAudio();','function chShow(){chAudio();chFull(1);')
    rep('function chStart(){','function chStart(){chFull(1);')
    # leave full screen at game over
    rep('CH.ph=CH.r>CH.rounds?"over":"ready";','CH.ph=CH.r>CH.rounds?"over":"ready";if(CH.ph=="over")chFull(0);')
    # DND reminder on the ready screen (once per game, dismissible)
    rep('''if(CH.ph=="ready"){h+=`<div class=cue>''','''if(CH.ph=="ready"&&!CH.dnd)h+=`<div class="card chdnd"><b style="font-size:16px">🔕 Turn on Do Not Disturb</b><p style="margin:4px 0 6px;font-size:14px">So messages and calls don't pop up during the timer${CH.tvm?", or show on the TV":""}.</p><div class=chsteps><div>🤖 <b>Android:</b> swipe down from the top, tap <b>Do Not Disturb</b>.</div><div>🍎 <b>iPhone:</b> open Control Center, tap <b>Focus</b>, then <b>Do Not Disturb</b>.</div></div><button class="btn l" style="margin-top:8px" onclick="chDnd()">👍 Done, hide this</button></div>`;
  if(CH.ph=="ready"){h+=`<div class=cue>''')
    rep('''🔄 <b>Tip:</b> turn your phone sideways for a full-screen picture on the TV.</p>''','''🔄 <b>Tip:</b> turn your phone sideways for a full-screen picture on the TV.<br>🔕 Turn on <b>Do Not Disturb</b> first, so messages don't pop up on the TV.</p>''')
    if path.endswith('.html'):
        rep('function render(){document.body.classList.remove("chd");','function render(){document.body.classList.remove("chd");if(V.s!="chr"&&typeof chFull=="function"&&(document.fullscreenElement||document.webkitFullscreenElement))chFull(0);')
        rep('.chpeek{','.chdnd{border:2px dashed #f59e0b!important}\n.chpeek{')
        s=s.replace('const APPV="6.7";','const APPV="6.8";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
