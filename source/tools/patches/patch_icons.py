s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
a=s.find('${gTile("tt",`<button class=tile');b=s.find('+HOWL("charades"))}',a)+len('+HOWL("charades"))}')
assert a>0 and b>a
s=s[:a]+'${gGrid()}'+s[b:]
code=r'''
/* ---- home: animated game icons (tap = details, double tap = open) ---- */
const GAMES=[
{k:"tt",n:"Together Tales",e:"📖",sh:"book",c:"#7c3aed",d:"Group trivia about each other: answer fun questions and score points",o:"openTT()",x:()=>cbLife()+cbGroups()+`<b>📜 How to play</b>`+HOWL("tt")},
{k:"fun",n:"Fun on Run",e:"🚗",sh:"wheel",c:"#ea580c",d:"Car games: guess songs, movies and actors",o:"go('gsel',{k:'fun',pl:[]})",x:()=>`<b>📜 How to play</b>`+HOWL("fun")},
{k:"party",n:"Party Sharty",e:"🥳",sh:"balloon",c:"#db2777",d:"Conversation and fun party games",o:"go('gsel',{k:'party',pl:[]})",x:()=>`<b>📜 How to play</b>`+HOWL("party")},
{k:"doodle",n:"Draw Drama",e:"🎨",sh:"blob",c:"#0891b2",d:"Bad drawings, big laughs! Draw and guess live, or in 2 teams on one phone",o:"go('dhome')",x:()=>`<b>📜 How to play</b>`+HOWL("doodle")},
{k:"chit",n:"Childhood Classics",e:"🎴",sh:"chit",c:"#16a34a",d:"Raja Mantri Chor Sipahi · Alphabet Panic!",o:"go('chome')",x:()=>`<h4>👑 Raja Mantri Chor Sipahi</h4>`+HOWL("rmcs")+`<h4>🔤 Alphabet Panic!</h4>`+HOWL("npat")},
{k:"charades",n:"Dumb Charades",e:"🎬",sh:"star",c:"#dc2626",d:"Act out Bollywood movies, songs, stars and muhavare: 2 teams, one phone",o:"go('chr',{chmode:'act'})",x:()=>`<b>📜 How to play</b>`+HOWL("charades")}];
let GT={};
const gSel=()=>{try{const k=localStorage.getItem("pn_gsel");if(k=="none")return"";if(GAMES.some(g=>g.k==k))return k}catch(e){}return"tt"};
function gOpen(k){const g=GAMES.find(x=>x.k==k);if(g)(new Function(g.o))()}
function gTap(k){const t=Date.now();if(GT.k==k&&t-GT.t<420){GT={};gOpen(k);return}GT={k:k,t:t};if(gSel()!=k){try{localStorage.setItem("pn_gsel",k)}catch(e){}render()}}
function gGrid(){const sk=gSel(),g=GAMES.find(x=>x.k==sk);
  return`<div class=ggrid>${GAMES.map(x=>`<button class="gic ${x.k==sk?"on":""}" style="--gc:${x.c}" aria-label="${E(x.n)}: tap for details, double tap to open" onclick="gTap('${x.k}')" ondblclick="event.preventDefault()"><span class="gsh sh-${x.sh}"><span class=gem2>${x.e}</span></span><span class=gl>${E(x.n)}</span></button>`).join("")}</div>
  <div class=gtip>👆 Tap a game to see details · double tap to open it</div>
  ${g?`<div class=gpanel style="--gc:${g.c}"><div class=gph><span class="gpe sh-${g.sh}">${g.e}</span><div style="flex:1;min-width:0"><b style="font-size:19px">${E(g.n)}</b><div class=mu style="font-size:13.5px">${E(g.d)}</div></div></div><button class="btn gpo" onclick="${g.o}">▶ Open ${E(g.n)}</button>${g.x()}</div>`:""}`}
'''
rep('const GX=()=>',code+'const GX=()=>')
rep('.sgtag{','''.ggrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px 6px;margin:16px 0 4px}
.gic{background:none!important;border:0!important;box-shadow:none!important;padding:8px 0 4px;display:flex;flex-direction:column;align-items:center;gap:10px;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent;font:inherit;color:var(--tx);transition:transform .2s}
.gsh{width:78px;height:78px;display:flex;align-items:center;justify-content:center;font-size:38px;background:linear-gradient(145deg,color-mix(in srgb,var(--gc) 70%,#fff),var(--gc));box-shadow:0 10px 18px -8px var(--gc),inset 0 -6px 0 rgba(0,0,0,.16),inset 0 4px 0 rgba(255,255,255,.35);position:relative}
.gl{font-size:13px;font-weight:900;text-align:center;line-height:1.15;padding:3px 8px;border-radius:99px;transition:all .2s}
.gic.on{transform:scale(1.08)}.gic.on .gl{background:var(--gc);color:#fff}.gic.on .gsh{filter:drop-shadow(0 0 10px var(--gc))}
.gtip{text-align:center;font-size:12px;font-weight:700;color:var(--mu);margin:2px 0 8px}
.sh-book{border-radius:8px 20px 20px 8px;border-left:7px solid rgba(0,0,0,.18);animation:gbook 3.2s ease-in-out infinite;transform-origin:left center}@keyframes gbook{50%{transform:perspective(220px) rotateY(-22deg)}}
.sh-wheel{border-radius:50%;animation:gwheel 2.4s ease-in-out infinite}@keyframes gwheel{25%{transform:translateX(-4px) rotate(-14deg)}75%{transform:translateX(4px) rotate(14deg)}}
.sh-balloon{width:70px;height:84px;border-radius:50% 50% 50% 50%/44% 44% 56% 56%;animation:gfloat 3s ease-in-out infinite}.sh-balloon::after{content:"";position:absolute;left:50%;bottom:-16px;width:2px;height:16px;background:var(--gc);opacity:.7}@keyframes gfloat{50%{transform:translateY(-8px) rotate(4deg)}}
.sh-blob{border-radius:42% 58% 63% 37%/45% 40% 60% 55%;animation:gblob 6s ease-in-out infinite}@keyframes gblob{33%{border-radius:60% 40% 35% 65%/55% 62% 38% 45%;transform:rotate(6deg)}66%{border-radius:35% 65% 55% 45%/40% 55% 45% 60%;transform:rotate(-6deg)}}
.sh-chit{width:62px;height:62px;margin:8px 0;border-radius:12px;transform:rotate(45deg);animation:gchit 4.5s ease-in-out infinite}.sh-chit .gem2{transform:rotate(-45deg)}@keyframes gchit{0%,70%{transform:rotate(45deg)}85%{transform:rotate(45deg) rotateY(180deg)}100%{transform:rotate(45deg) rotateY(360deg)}}
.sh-star{width:88px;height:84px;font-size:30px;clip-path:polygon(50% 0,62% 34%,98% 36%,69% 58%,80% 94%,50% 73%,20% 94%,31% 58%,2% 36%,38% 34%);animation:gstar 2.2s ease-in-out infinite}.sh-star .gem2{margin-top:10px}@keyframes gstar{50%{transform:scale(1.08) rotate(8deg)}}
.gpanel{margin:6px 0 12px;padding:14px;border-radius:20px;background:var(--card);border:2px solid var(--gc);box-shadow:0 8px 20px -10px var(--gc);animation:gpin .25s ease-out}@keyframes gpin{from{opacity:0;transform:translateY(-6px)}}
.gph{display:flex;gap:12px;align-items:center;margin-bottom:8px}.gpe{flex:0 0 52px;width:52px;height:52px;display:flex;align-items:center;justify-content:center;font-size:28px;background:var(--gc);border-radius:16px;animation:none!important;transform:none!important;clip-path:none!important}
.btn.gpo{background:var(--gc)!important;margin:6px 0 10px}
#app.quiet .gpanel{animation:none}
.sgtag{''')
s=s.replace('const APPV="5.9";','const APPV="6.0";')
open('playnest.html','w').write(s);print('ok')
