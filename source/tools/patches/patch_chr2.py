s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
a=s.find('\n/* ===================== 🎬 Dumb Charades: Bollywood (one phone, 2 teams) ===================== */')
b=s.find('\ntry{const cq=new URLSearchParams(location.search).get("chit");')
assert a>0 and b>a
s=s[:a]+'\n'+open('extras.js').read()+open('chr.js').read()+s[b:]
rep('''onclick="go('chr')"''','''onclick="go('chr',{chmode:'act'})"''')
rep('charades:["Make 2 teams. Each turn one actor takes the phone.","Pick 1 of 3 movies in 30s. Hints show year, hit or flop and cast."','charades:["Make 2 teams. Each turn one actor takes the phone.","Pick 1 of 3 in 30s: movies, muhavare, stars or songs, with hints."')
rep('charades:[','dteam:["Make 2 teams. Each turn one drawer takes the phone.","Pick 1 of 3 in 30s: movies, objects, professions, muhavare and more.","Hide the word and draw! Your team guesses before time runs out. 🎨","Guessed = 1 point. A beep warns you 15s before the end."],\ncharades:[')
# Draw Drama home: offline team mode entry
rep('''<h1>🎨 Draw Drama</h1><p class=mu><b>Bad drawings, big laughs!</b> One person scribbles, everyone else shouts guesses, all live on your phones. Create a room and share the link.</p>${DRULES()}''','''<h1>🎨 Draw Drama</h1><p class=mu><b>Bad drawings, big laughs!</b> One person scribbles, everyone else shouts guesses, all live on your phones. Create a room and share the link.</p><button class="opt dteam" onclick="go('chr',{chmode:'draw'})"><span style="font-size:30px">👥</span><span style="flex:1"><b>Play in 2 teams on one phone</b><br><span style="font-size:13px;font-weight:600;opacity:.85">No internet needed · pick, draw, your team guesses</span></span><span class=dtgo>▶</span></button>${DRULES()}''')
rep('.sgtag{','''.chty{display:inline-block;color:#fff;font-size:11.5px;font-weight:900;padding:3px 9px;border-radius:99px;margin-bottom:4px}
.chclock.sm #chr-t{font-size:40px}.chdraw{background:#fff;border-radius:16px;border:2px solid var(--bd);overflow:hidden;touch-action:none}.chdraw canvas{display:block;width:100%;aspect-ratio:4/3;touch-action:none}
.chtools{display:flex;flex-wrap:wrap;gap:6px;align-items:center;justify-content:center;margin-top:8px}.chcol{width:34px;height:34px;border-radius:50%;border:2px solid #ccc;font-size:15px}.chcol.on{border:3px solid #7c3aed;transform:scale(1.1)}
.chpeek{text-align:center;font-size:22px;font-weight:900;padding:8px;border-radius:12px;background:#fde68a;color:#3b2a00}
.opt.dteam{display:flex!important;align-items:center;gap:12px;border:2px solid #16a34a!important}.dtgo{flex:0 0 40px;height:40px;border-radius:50%;background:#16a34a;color:#fff;display:flex;align-items:center;justify-content:center;font-size:17px}
.sgtag{''')
open('playnest.html','w').write(s);print('ok')
