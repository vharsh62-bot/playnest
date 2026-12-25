def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    # no warning cards on the ready screen
    a=s.find('if(CH.ph=="ready"){h+=`${dr&&CH.tvm?');b=s.find(':""}`+`',a)+len(':""}`+`')
    assert a>0 and b>a
    s=s[:a]+'if(CH.ph=="ready"){h+=`'+s[b:]
    rep('''<button class=btn onclick="chShow()">🙈 I'm the ${W.who}: show me 3 options</button>''','''<button class=btn onclick="chShow()">${CH.waitStop?"⏳ Stopping TV sharing…":`🙈 I'm the ${W.who}: show me 3 options`}</button>''')
    # never show options while the screen is still on the TV (Android app)
    rep('function chShow(){chAudio();chFull(1);','function chShow(){chAudio();chFull(1);if(CH&&CH.mode=="draw"&&chCasting()){if(!CH.waitStop){CH.waitStop=1;chStopCast();render()}return}if(CH)CH.waitStop=0;')
    rep('''if(CH.ph=="ready"&&CH.tvm&&chNat()){const c=chCasting(),el=$("chsc");if(el)el.style.display=c?"":"none"}''','''if(CH.ph=="ready"&&CH.waitStop&&!chCasting()){CH.waitStop=0;chShow();return}''')
    # never flash the word while sharing
    rep('function chFlash(){','function chFlash(){if(chCasting())return toast("📺 Not while sharing to the TV");')
    rep('function chPeek(){','function chPeek(){if(chCasting())return;')
    if path.endswith('.html'):s=s.replace('const APPV="7.0";','const APPV="7.1";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
