def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    rep('const surf=CHM=="draw"&&V.chsurf=="paper"?"paper":"phone";','const surf=CHM=="draw"&&V.chsurf!="phone"?"paper":"phone";')
    rep('''<button class="chip ${V.chsurf!="paper"?"on":""}" onclick="V.chsurf='phone';render()">📱 On the phone</button><button class="chip ${V.chsurf=="paper"?"on":""}" onclick="V.chsurf='paper';render()">🖍️ On paper or a board</button>''','''<button class="chip ${V.chsurf!="phone"?"on":""}" onclick="V.chsurf='paper';render()">🖍️ On paper or a board</button><button class="chip ${V.chsurf=="phone"?"on":""}" onclick="V.chsurf='phone';render()">📱 On the phone</button>''')
    rep('''${V.chsurf=="paper"?"The phone shows only the hidden word and the timer.''','''${V.chsurf!="phone"?"The phone shows only the hidden word and the timer.''')
    rep('''${dr&&V.chsurf!="paper"?`<div class=mu style="margin:8px 0 4px">Show the drawing on a TV</div>''','''${dr&&V.chsurf=="phone"?`<div class=mu style="margin:8px 0 4px">Show the drawing on a TV</div>''')
    if path.endswith('.html'):s=s.replace('const APPV="6.3";','const APPV="6.4";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
