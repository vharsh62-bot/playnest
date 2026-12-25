def apply(path):
    s=open(path).read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(path,s.count(a),a[:90]);s=s.replace(a,b)
    rep('''else h+=clk+`<div class="card chact"><div class=chnow>${W.now}</div><div>${chTag(it.ty)}</div><div class=chmt style="font-size:26px">${E(it.t)}</div>${it.h}${pb?`<button class=btn style="margin-top:10px" onclick="chDraw()">✏️ Hide word & start drawing</button>`:CH.hide?"":`<button class="chip" style="margin-top:8px" onclick="CH.hide=1;render()">🙈 Hide name</button>`}</div>`;
    if(!pb&&CH.hide)h=h.replace(`<div class="card chact">`,`<div class="card chact" style="display:none">`)+`<button class="btn l" onclick="CH.hide=0;render()">👁 Show the name again</button>`;''',
    '''else{const fl=Date.now()<CHF;h+=clk+`<div class="card chact"><div class=chnow>${W.now}</div><div>${chTag(it.ty)}</div>${fl?`<div class=chflash><div class=chmt style="font-size:26px">${E(it.t)}</div>${it.h}<div class=chbar></div></div>`:`<div class=chhid><div style="font-size:40px">🙈</div><b>Hidden so nobody else sees it</b><div class=mu style="font-size:12.5px">Only the ${W.who} should look when showing it</div></div>`}<button class="btn chshow" onclick="chFlash()">👁 Show for 2 seconds</button>${pb?`<button class=btn style="margin-top:8px" onclick="chDraw()">✏️ Start drawing</button>`:""}</div>`}''')
    rep('''<button class="chip" style="margin:6px 0" onpointerdown="$('chpk').style.display='block'" onpointerup="$('chpk').style.display='none'" onpointerleave="$('chpk').style.display='none'">👁 Hold to peek the word</button>''','''<button class="chip" style="margin:6px 0" onclick="chPeek()">👁 Show word for 2 seconds</button>''')
    rep('function chDraw(){','''let CHF=0;
function chFlash(){CHF=Date.now()+2000;render();clearTimeout(window.__chfT);window.__chfT=setTimeout(()=>{CHF=0;if(V.s=="chr")render()},2050)}
function chPeek(){const p=$("chpk");if(!p)return;p.style.display="block";clearTimeout(window.__chpT);window.__chpT=setTimeout(()=>{const q=$("chpk");if(q)q.style.display="none"},2000)}
function chDraw(){CHF=0;''')
    rep('CH.ask=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];','CH.ask=0;CH.w=0;CH.e=0;CH.hide=0;CHS=[];CHF=0;')
    if path.endswith('.html'):
        rep('.chpeek{','.chhid{padding:14px 6px 10px}.chshow{margin-top:8px;background:linear-gradient(135deg,#0891b2,#0e7490)!important}.chflash{animation:chfl .25s ease-out}@keyframes chfl{from{opacity:0;transform:scale(.9)}}.chbar{height:5px;border-radius:9px;background:#0891b2;margin:10px auto 0;width:100%;animation:chbar 2s linear forwards}@keyframes chbar{to{width:0}}\n.chpeek{')
        s=s.replace('const APPV="6.5";','const APPV="6.6";')
    open(path,'w').write(s)
apply('playnest.html');apply('chr.js');print('ok')
