import sys
def apply(path,strict=True):
    s=open(path).read()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(path,s.count(a),a[:90]);s=s.replace(a,b)
    # start: TV mode on by default for draw games
    rep('chAudio();CH={mode:CHM||"act",types:chSel().slice(),','chAudio();CH={mode:CHM||"act",tvm:(CHM=="draw"&&V.chtv!==false)?1:0,types:chSel().slice(),')
    rep('CH={mode:o.mode,types:o.types,','CH={mode:o.mode,tvm:o.tvm,types:o.types,')
    # pick: in draw mode the timer waits
    rep('CH.pick=id;CH.used.push(id);CH.ph="act";CH.t0=Date.now();CH.pa=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];','CH.pick=id;CH.used.push(id);CH.ph="act";CH.t0=Date.now();CH.pa=CH.mode=="draw"?CH.t0:0;CH.wait=CH.mode=="draw"?1:0;CH.ask=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];')
    rep('function chPause(){if(!CH||CH.ph!="act")return;','''function chDraw(){if(!CH)return;if(CH.tvm){CH.ask=1;chSave();render();return}chGo()}
function chGo(){if(!CH||CH.ph!="act")return;CH.ask=0;CH.hide=1;CH.wait=0;CH.t0=Date.now();CH.pa=0;chWake(1);chSave();render()}
function chSkipTv(){chGo();toast("⏭️ No TV this turn. Timer started")}
function chNoTv(){if(CH)CH.tvm=0;chGo();toast("📱 TV sharing turned off for this game")}
function chPause(){if(!CH||CH.ph!="act"||CH.wait)return;''')
    # setup toggle
    rep('''<button class=btn style="margin-top:12px" onclick="chStart()">${W.ic} Start game</button></div>`}''','''${dr?`<div class=mu style="margin:8px 0 4px">Show the drawing on a TV</div><button class="chip ${V.chtv!==false?"on":""}" onclick="V.chtv=V.chtv===false?true:false;render()">📺 Screen cast to TV: ${V.chtv!==false?"On":"Off"}</button><div class=mu style="font-size:12px;margin-top:4px">${V.chtv!==false?"Each turn, the timer waits until the drawer's screen is on the TV.":"Everyone watches the phone."}</div>`:""}
    <button class=btn style="margin-top:12px" onclick="chStart()">${W.ic} Start game</button></div>`}''')
    # ready: stop-casting reminder
    rep('''<button class=btn onclick="chShow()">🙈 I'm the ${W.who}: show me 3 options</button></div>`}''','''<button class=btn onclick="chShow()">🙈 I'm the ${W.who}: show me 3 options</button></div>${dr&&CH.tvm?`<div class="cue wait">📺 Casting to the TV? Stop it now, so the TV doesn't show the next word.</div>`:""}`}''')
    # act: waiting clock caption, cast card, hide peek in TV mode
    rep('''<div id=chr-up class=chup style="display:${left<=0?"block":"none"}">⏰ Time's up!</div></div>`;''','''<div id=chr-up class=chup style="display:${left<=0?"block":"none"}">⏰ Time's up!</div>${CH.wait?`<div class=mu style="font-weight:800">⏸ Timer starts when drawing starts</div>`:""}</div>`;''')
    rep('''if(dr&&CH.hide){''','''if(dr&&CH.ask){h+=clk+`<div class="card chcast"><div class=chnow style="background:linear-gradient(135deg,#0891b2,#0e7490);animation:none">📺 CAST TO TV</div><b style="font-size:17px;display:block;margin:4px 0 6px">Share this phone's screen on the TV now</b><div class=chsteps><div>🤖 <b>Android:</b> swipe down twice, tap <b>Screen Cast</b>, <b>Smart View</b> or <b>Cast</b>, then pick your TV.</div><div>🍎 <b>iPhone:</b> open Control Center, tap <b>Screen Mirroring</b>, then pick your TV.</div><div>📺 <b>Chromecast:</b> or use the Google Home app: your TV, then <b>Cast my screen</b>.</div></div><p class=mu style="font-size:12.5px;margin:6px 0">🙈 The word is hidden now, so the TV won't show it.</p><button class="btn chok" onclick="chGo()">✅ It's on the TV: start timer</button><button class="btn l" onclick="chSkipTv()">⏭️ Skip TV, start timer</button><button class="btn l" onclick="chNoTv()">📱 Turn off TV for this game</button></div>`;return h+`<button class="btn l" style="margin-top:14px" onclick="cfm('chq',chQuit)">${V.cf=="chq"?"Confirm: end this game":"🛑 End game"}</button>`}
    if(dr&&CH.hide){''')
    rep('''<button class="chip" style="margin:6px 0" onpointerdown=''','''${CH.tvm?`<div class=mu style="font-size:12px;text-align:center;margin:6px 0">📺 Peeking is off while casting, so the TV can't show the word.</div><div id=chpk style="display:none"></div>`:`<button class="chip" style="margin:6px 0" onpointerdown=''')
    rep('''<div id=chpk class=chpeek style="display:none">${it.ty.e} ${E(it.t)}</div>`;setTimeout(chMount,0)}''','''<div id=chpk class=chpeek style="display:none">${it.ty.e} ${E(it.t)}</div>`}`;setTimeout(chMount,0)}''')
    rep('''<button class=btn style="margin-top:10px" onclick="CH.hide=1;chSave();render()">✏️ Hide word & start drawing</button>''','''<button class=btn style="margin-top:10px" onclick="chDraw()">✏️ Hide word & start drawing</button>''')
    rep('''<button class="btn l" onclick="chPause()">${CH.pa?"▶ Resume timer":"⏸ Pause timer"}</button>`}''','''${CH.wait?"":`<button class="btn l" onclick="chPause()">${CH.pa?"▶ Resume timer":"⏸ Pause timer"}</button>`}`}''')
    if path.endswith('.html'):
        rep('"Hide the word and draw! Your team guesses before time runs out. 🎨"','"Hide the word, cast your screen to the TV, then draw! 🎨"')
        rep('.chpeek{','.chsteps{display:flex;flex-direction:column;gap:6px;font-size:14px;line-height:1.4;text-align:left}.chcast{text-align:center}\n.chpeek{')
        s=s.replace('const APPV="6.1";','const APPV="6.2";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
