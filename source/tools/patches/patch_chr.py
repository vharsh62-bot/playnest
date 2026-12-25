s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
js=open('movies.js').read()+open('chr.js').read()
rep('\ntry{const cq=new URLSearchParams(location.search).get("chit");',js+'\ntry{const cq=new URLSearchParams(location.search).get("chit");')
T='''<button class=tile style="--tc:#dc2626;--tg:linear-gradient(135deg,#dc2626,#991b1b)" onclick="go('chr')"><span class=ti>🎬</span><span class=tx><b>Dumb Charades</b><span class=mu>Act out Bollywood movies: 2 teams, one phone</span></span></button>'''
rep('+HOWL("npat"))}','+HOWL("npat"))}${gTile("charades",`'+T+'`,`<b>📜 How to play</b>`+HOWL("charades"))}')
rep('npat:["Anyone taps','charades:["Make 2 teams. Each turn one actor takes the phone.","Pick 1 of 3 movies in 30s. Hints show year, hit or flop and cast.","Act it out without talking! Your team guesses before time runs out. 🎭","Guessed = 1 point. A beep warns you 15s before the end."],\nnpat:["Anyone taps')
rep('if(s=="dhome"||s=="draw"||s=="chome"||s=="chit")return"party";','if(s=="dhome"||s=="draw"||s=="chome"||s=="chit"||s=="chr")return"party";')
rep('.sgtag{','''.chsb{display:flex;align-items:stretch;gap:8px;margin:10px 0}.chtm{flex:1;text-align:center;padding:10px 6px;border-radius:16px;background:var(--card);border:2px solid var(--bd)}.chtm.on{border-color:#dc2626;box-shadow:0 0 0 3px rgba(220,38,38,.2)}.chtn{font-weight:900;font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.chts{font-size:34px;font-weight:900;line-height:1.1}.chvs{display:flex;align-items:center;justify-content:center;text-align:center;font-size:12px;font-weight:700;color:var(--mu);min-width:52px}
.chmv{text-align:left}.chmt{font-size:19px;font-weight:900}.chmh{display:flex;gap:8px;align-items:center;margin-top:4px;font-size:13.5px;font-weight:700}.chvb{color:#fff;padding:2px 9px;border-radius:99px;font-size:12px;font-weight:900}.chmc{font-size:13.5px;margin-top:4px;opacity:.9}.chgo{margin-top:6px;font-size:13px;font-weight:900;color:#dc2626}
.chclock{text-align:center;margin:6px 0}#chr-t{display:inline-block;font-size:64px;font-weight:900;font-variant-numeric:tabular-nums;letter-spacing:2px}#chr-t.warn{color:#f59e0b;animation:chpulse .6s infinite alternate}#chr-t.up{color:#dc2626}@keyframes chpulse{to{transform:scale(1.08)}}.chup{font-size:20px;font-weight:900;color:#dc2626}
.chact{text-align:center}.chact .chmh{justify-content:center}.chbtns{display:flex;gap:8px}.chbtns .btn{flex:1;margin:8px 0}.btn.chok{background:#15803d!important}.btn.chno{background:#b91c1c!important}
.sgtag{''')
open('playnest.html','w').write(s);print('ok')
