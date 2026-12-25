def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    rep('chAudio();CH={mode:CHM||"act",tvm:(CHM=="draw"&&V.chtv!==false)?1:0,','chAudio();const surf=CHM=="draw"&&V.chsurf=="paper"?"paper":"phone";CH={mode:CHM||"act",surf:surf,tvm:(CHM=="draw"&&surf=="phone"&&V.chtv!==false)?1:0,')
    rep('CH={mode:o.mode,tvm:o.tvm,','CH={mode:o.mode,surf:o.surf,tvm:o.tvm,')
    rep('CH.pa=CH.mode=="draw"?CH.t0:0;CH.wait=CH.mode=="draw"?1:0;','CH.pa=CH.mode=="draw"&&CH.surf!="paper"?CH.t0:0;CH.wait=CH.mode=="draw"&&CH.surf!="paper"?1:0;')
    # setup: where to draw
    rep('''${dr?`<div class=mu style="margin:8px 0 4px">Show the drawing on a TV</div>''','''${dr?`<div class=mu style="margin:8px 0 4px"><b>Where will you draw?</b></div><div class=chips><button class="chip ${V.chsurf!="paper"?"on":""}" onclick="V.chsurf='phone';render()">📱 On the phone</button><button class="chip ${V.chsurf=="paper"?"on":""}" onclick="V.chsurf='paper';render()">🖍️ On paper or a board</button></div><div class=mu style="font-size:12px;margin-top:4px">${V.chsurf=="paper"?"The phone shows only the hidden word and the timer. Draw on paper, a whiteboard or a slate.":"Draw on the phone's drawing board."}</div>`:""}
    ${dr&&V.chsurf!="paper"?`<div class=mu style="margin:8px 0 4px">Show the drawing on a TV</div>''')
    # act screen: phone-board logic only when drawing on the phone
    rep('''else if(CH.ph=="act"){const it=chIt(CH.pick),left=chLeft(),''','''else if(CH.ph=="act"){const pb=dr&&CH.surf!="paper",it=chIt(CH.pick),left=chLeft(),''')
    rep('if(dr&&CH.ask){','if(pb&&CH.ask){')
    rep('if(dr&&CH.hide){','if(pb&&CH.hide){')
    rep('''${dr?`<button class=btn style="margin-top:10px" onclick="chDraw()">✏️ Hide word & start drawing</button>`:CH.hide?"":''','''${pb?`<button class=btn style="margin-top:10px" onclick="chDraw()">✏️ Hide word & start drawing</button>`:CH.hide?"":''')
    rep('if(!dr&&CH.hide)h=h.replace(','if(!pb&&CH.hide)h=h.replace(')
    if path.endswith('.html'):
        s=s.replace('const APPV="6.2";','const APPV="6.3";')
        rep('"Hide the word, cast your screen to the TV, then draw! 🎨"','"Draw on the phone (cast it to the TV) or on paper. Your team guesses! 🎨"')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
