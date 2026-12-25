def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    rep('function chDraw(){CHF=0;if(!CH)return;if(CH.tvm){CH.ask=1;chSave();render();return}chGo()}','''const chNat=()=>{try{return!!(window.PlaynestApp&&PlaynestApp.tvCount)}catch(e){return false}};
const chCasting=()=>{try{return chNat()&&+PlaynestApp.castState()>0}catch(e){return false}};
function chDraw(){CHF=0;if(!CH)return;if(CH.tvm){if(chNat()){if(chCasting()){toast("📺 Already showing on the TV. Timer started");return chGo()}
      if(!(+PlaynestApp.tvCount()>0)){toast("📱 No TV found nearby. Drawing on the phone");return chGo()}
      CH.nat=1;try{PlaynestApp.openCast()}catch(e){}}else CH.nat=0;CH.ask=1;chSave();render();return}chGo()}
function chStopCast(){try{PlaynestApp.openCast()}catch(e){}}''')
    # auto-start when the TV starts showing the screen (Android app)
    rep('function chTick(){if(V.s!="chr"||!CH)return;','''function chTick(){if(V.s!="chr"||!CH)return;if(CH.ph=="act"&&CH.ask&&CH.nat&&chCasting()){chGo();toast("📺 TV connected. Timer started");return}
  if(CH.ph=="ready"&&CH.tvm&&chNat()){const c=chCasting(),el=$("chsc");if(el)el.style.display=c?"":"none"}''')
    # after a turn: offer to stop sharing
    rep('chWake(0);CH.pick=null;CH.opts=[];CH.pa=0;CHS=[];','const wasCast=CH.mode=="draw"&&CH.tvm&&chCasting();chWake(0);CH.pick=null;CH.opts=[];CH.pa=0;CHS=[];if(wasCast)setTimeout(chStopCast,600);')
    rep('''${dr&&CH.tvm?`<div class="cue wait">📺 Casting to the TV? Stop it now, so the TV doesn't show the next word.</div>`:""}''','''${dr&&CH.tvm?(chNat()?`<div id=chsc class="card chdnd" style="${chCasting()?"":"display:none"}"><b>📺 Still sharing to the TV</b><p style="margin:4px 0 6px;font-size:14px">Stop it before the next ${W.who} looks, so the TV can't show the word.</p><button class=btn onclick="chStopCast()">⏹ Stop sharing (tap Disconnect)</button></div>`:`<div class="cue wait">📺 Casting to the TV? Stop it now, so the TV doesn't show the next word.</div>`):""}''')
    # cast card text when the app opened Smart View
    rep('''<b style="font-size:17px;display:block;margin:4px 0 6px">Share this phone's screen on the TV now</b><div class=chsteps>''','''${CH.nat?`<b style="font-size:17px;display:block;margin:4px 0 6px">Smart View is open: tap your TV</b><p style="font-size:14px;margin:0 0 6px">⏱️ The timer starts by itself as soon as the TV shows this screen.</p><button class="btn l" onclick="chStopCast()">📺 Open Smart View again</button>`:`<b style="font-size:17px;display:block;margin:4px 0 6px">Share this phone's screen on the TV now</b>`}<div class=chsteps style="${CH.nat?"display:none":""}">''')
    rep('function chFull(on){try{','function chFull(on){try{if(window.PlaynestApp&&PlaynestApp.fullscreen){PlaynestApp.fullscreen(!!on);return}')
    if path.endswith('.html'):
        rep('async function awkOn(){AWK.on=true;let ok=false;','async function awkOn(){AWK.on=true;let ok=false;try{if(window.PlaynestApp&&PlaynestApp.keepAwake){PlaynestApp.keepAwake(true);return}}catch(e){}')
        rep('function awkOff(){AWK.on=false;','function awkOff(){AWK.on=false;try{window.PlaynestApp&&PlaynestApp.keepAwake&&PlaynestApp.keepAwake(false)}catch(e){}')
        rep('function awkUpd(){const n=awkNeed();if(n&&(!AWK.on||','function awkUpd(){const n=awkNeed();if(n&&window.PlaynestApp&&PlaynestApp.keepAwake){if(!AWK.on)awkOn();return}if(n&&(!AWK.on||')
        rep('if(V.s!="chr"&&typeof chFull=="function"&&(document.fullscreenElement||document.webkitFullscreenElement))chFull(0);','if(V.s!="chr"&&typeof chFull=="function"&&(document.fullscreenElement||document.webkitFullscreenElement||window.PlaynestApp))chFull(0);')
        s=s.replace('const APPV="6.8";','const APPV="7.0";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
