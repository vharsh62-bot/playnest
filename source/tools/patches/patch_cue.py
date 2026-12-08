s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
C=lambda t:'<div class=cue>'+t+'</div>'
W=lambda t:'<div class="cue wait">'+t+'</div>'
# CSS
rep('.shcard{','''.cue{display:flex;align-items:center;gap:10px;margin:14px 0 8px;padding:11px 14px;border-radius:14px;background:linear-gradient(135deg,#fff6cc,#ffe27a);color:#3b2a00;font-weight:900;font-size:16.5px;line-height:1.3;border-left:6px solid #f59e0b;box-shadow:0 3px 0 rgba(0,0,0,.08)}
.cue::before{content:"👉";font-size:20px;flex:0 0 auto}.cue.wait{background:linear-gradient(135deg,#e0f2fe,#bae6fd);color:#0c3a5c;border-left-color:#0ea5e9}.cue.wait::before{content:"⏳"}
.cue.num::before{display:none}.cuen{flex:0 0 28px;height:28px;border-radius:50%;background:#f59e0b;color:#fff;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:900}.card>.cue:first-child{margin-top:0}
.shcard{''')
# Together Tales
rep('<p class=mu>Enter your name and date of birth to see your groups.</p>',C('Enter your name and date of birth to see your groups'))
rep('else h+=`<p class=mu>Pick a group to play with.</p>`+L.map(','else h+=`'+C('Pick a group to play')+'`+L.map(')
rep('<div class=card><b>Who are you?</b>${free.length?','<div class=card>'+C('Who are you? Tap your name')+'${free.length?')
rep('<h1>Who’s playing?</h1><p class=mu>Pick your name and enter your date of birth.</p>','<h1>Who’s playing?</h1>'+C('Pick your name and enter your date of birth'))
rep('h+=`<h2>Play</h2>`;','h+=`'+C('Pick a game below and tap ▶ Play')+'`;')
# Fun on Run / Party Sharty
rep('<h2>How do you want to play?</h2>',C('How do you want to play?'))
rep('const H=t=>`<h2>${n++}. ${t}</h2>`;','const H=t=>`<div class="cue num"><span class=cuen>${n++}</span>${t}</div>`;')
# Draw Drama
rep('<div class=card><b>Create a room</b><input id=drn','<div class=card>'+C('Create a room, then share the link')+'<input id=drn')
rep('${DRULES()}<div class=card><b>Join the game</b><input id=dnm','${DRULES()}<div class=card>'+C('Enter your name and pick an avatar to join')+'<input id=dnm')
rep('if(host){const db=DG.db||DCATS;h+=`<h2>Game settings</h2>','if(host){const db=DG.db||DCATS;h+=`'+C('Pick categories, then tap ▶ Start game')+'')
rep('''else h+=`<div class=card style="text-align:center">⏳ Waiting for the room's creator to start the game…<div class=mu''','''else h+=`<div class=card style="text-align:center">'''+W("Waiting for the room's creator to start the game")+'''<div class=mu''')
# Childhood Classics
rep('<div class=card><b>Create a ${E(CGAMES[g].n)} room</b><input id=crn','<div class=card>'+C('Name your room, then tap ➕ Create room')+'<input id=crn')
rep('''Create a room and share the link.</p>
  ${Object.keys(CGAMES)''','''Create a room and share the link.</p>'''+C('Pick a game')+'''
  ${Object.keys(CGAMES)''')
rep('<div class=card><b>Join the game</b><input id=dnm placeholder="Your name" maxlength=24 value="${E(V.dnm!=null?V.dnm:(P.n||(ME&&ME.n)||""))}"><div class=mu style="margin:4px 0">Pick your avatar</div>${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="cJoin()">',
    '<div class=card>'+C('Enter your name and pick an avatar to join')+'<input id=dnm placeholder="Your name" maxlength=24 value="${E(V.dnm!=null?V.dnm:(P.n||(ME&&ME.n)||""))}"><div class=mu style="margin:4px 0">Pick your avatar</div>${davPick(V.dav||P.av||"🐯")}<button class=btn onclick="cJoin()">')
rep('''else h+=`<div class=card style="text-align:center">⏳ Waiting for the room's creator to deal the chits…</div>`''','''else h+=`'''+W("Waiting for the room's creator to deal the chits")+'''`''')
rep('''if(S0.phase=="dealt"||S0.phase=="guess"){h+=`<div style="text-align:center;margin:10px 0">''','''if(S0.phase=="dealt"||S0.phase=="guess"){h+=(open?"":`'''+C('Tap your chit to see who you are')+'''`)+`<div style="text-align:center;margin:10px 0">''')
rep('<div class=card><b>🧠 Who is the Chor?</b><p class=mu style="margin:4px 0">','<div class=card>'+C('🧠 You are the Mantri. Who is the Chor?')+'<p class=mu style="margin:4px 0">')
rep('''else h+=`<div class=card style="text-align:center">🤫 The Mantri is thinking… ${me==S0.pub.raja?"(you're the Raja)":""}</div>`}''','''else h+=`'''+W('''The Mantri is finding the Chor… ${me==S0.pub.raja?"(you're the Raja)":""}''')+'''`}''')
rep('''h+=host?`<button class=btn onclick="rmDeal()">🎲 Next round (${S0.rd+1} of ${S0.rounds})</button>`:`<div class=card style="text-align:center">⏳ Waiting for the next round…</div>`;''','''h+=host?`<button class=btn onclick="rmDeal()">🎲 Next round (${S0.rd+1} of ${S0.rounds})</button>`:`'''+W('Waiting for the next round')+'''`;''')
rep('''h+=done?`<div class=card style="text-align:center;color:#16a34a;font-weight:800">✓ Submitted! Waiting for the others…</div>`:`<div class=card>${NPF.map(''','''h+=done?`'''+W('✓ Submitted! Waiting for the others')+'''`:`<div class=card>'''+C('Write all 4, then tap ✅ Submit')+'''${NPF.map(''')
rep('''<p class=mu style="margin:0 0 6px">${Object.keys(S0.pl).length} players here · anyone can flip the next chit</p>''','''${C2('Tap 🎴 Flip a chit to start the round')}<p class=mu style="margin:0 0 6px">${Object.keys(S0.pl).length} players here · anyone can flip</p>''')
rep('const SHC=(fn,code,txt)=>','const C2=t=>`<div class=cue style="text-align:left">${t}</div>`;\nconst SHC=(fn,code,txt)=>')
open('playnest.html','w').write(s);print('ok')
