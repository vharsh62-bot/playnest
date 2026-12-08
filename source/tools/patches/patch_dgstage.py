s=open('playnest.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:80];s=s.replace(a,b)
rep('''  if(S0.phase=="pick")return mine?`✏️ <b>Pick a word to draw</b> · ${rem}s`:`${E(dr.av||"")} <b>${E(dr.n||"")}</b> is choosing a word… ${rem}s`;
  if(S0.phase=="draw")return mine?`✏️ Draw: <b style="font-size:18px">${E(S0.word)}</b> <span class=mu>(${E(S0.cat)})</span> · ⏱️ <b>${rem}s</b>`:`${E(dr.av||"")} ${E(dr.n||"")} is drawing · ⏱️ <b>${rem}s</b><div style="font-size:22px;font-weight:900;letter-spacing:2px;margin-top:4px">${dMask(S0)}</div><div class=mu style="font-size:12px">${E(S0.cat)} · ${dnrm(S0.word).length} letters</div>`;
  if(S0.phase=="reveal")return`The word was <b style="font-size:20px">${E(S0.word)}</b> · ${S0.gs.length} guessed it`;return""}''',
'''  const L2=(a,b)=>`<div class=dgl1>${a}</div><div class=dgl2>${b}</div>`;
  if(S0.phase=="pick")return mine?L2(`✏️ Your turn · ⏱️ <b>${rem}s</b>`,`Pick a word to draw`):L2(`${E(dr.av||"")} <b>${E(dr.n||"")}</b> is choosing a word`,`⏱️ ${rem}s`);
  if(S0.phase=="draw")return mine?L2(`✏️ Your turn to draw · ${E(S0.cat)} · ⏱️ <b>${rem}s</b>`,E(S0.word)):L2(`${E(dr.av||"")} <b>${E(dr.n||"")}</b> is drawing · ${E(S0.cat)} · ${dnrm(S0.word).length} letters · ⏱️ <b>${rem}s</b>`,dMask(S0));
  if(S0.phase=="reveal")return L2(`${S0.gs.length} guessed it`,`🎯 ${E(S0.word)}`);return""}''')
rep('''  let h=back+`<h1 style="margin:6px 0 2px">🎨 ${E(DG.name)}</h1><div class=mu style="font-size:13px">${host?"👑 You created this room · ":""}code ${DG.code} · first to ${S0.max} points</div>`;
  h+=`<div class=card id=dg-top style="text-align:center;margin-top:8px">${dTop()}</div>`;
  if(S0.phase=="lobby"||S0.phase=="over"){''','''  const live=!(S0.phase=="lobby"||S0.phase=="over");
  let h=live?`<div class=dghead>${back}<span class=dgname>🎨 ${E(DG.name)} · to ${S0.max}</span></div>`:back+`<h1 style="margin:6px 0 2px">🎨 ${E(DG.name)}</h1><div class=mu style="font-size:13px">${host?"👑 You created this room · ":""}code ${DG.code} · first to ${S0.max} points</div><div class=card id=dg-top style="text-align:center;margin-top:8px">${dTop()}</div>`;
  if(!live){''')
a=s.find('    if(S0.phase=="pick"&&mine)h+=`<div class=card><b>Pick one to draw:</b>')
b=s.find('    h+=`<div class=card id=dg-chat')
assert a>0 and b>a
new='''    const pickO=S0.phase=="pick"&&mine?`<div class=dgover style="background:rgba(255,255,255,.92);flex-direction:column;gap:6px;padding:10px"><b style="font-size:15px;color:#1d1340">Pick one to draw</b>${S0.ch.map((w,i)=>`<button class=opt style="margin:0;padding:8px 12px;width:100%;font-size:16px" onclick="dDoPick(${i})">${E(w)} <span class=mu style="font-size:12px">· ${E((S0.chc||[])[i]||"")}</span></button>`).join("")}</div>`:"";
    h+=`<div id=dg-anc></div><div class=dgstage><div id=dg-top class=dgstrip>${dTop()}</div><div class=dgcv style="width:${dCvW()}px"><canvas id=dgc style="display:block;width:100%;aspect-ratio:4/3;border-radius:14px;touch-action:none;${mine&&S0.phase=="draw"?"cursor:crosshair":""}"></canvas>${S0.phase=="reveal"?`<div class=dgover style="background:rgba(255,255,255,.75);font-size:26px;font-weight:900;color:#1d1340">🎯 ${E(S0.word)}</div>`:""}${pickO}</div>`;
    if(mine&&S0.phase=="draw")h+=`<div class=chips style="margin-top:6px;gap:6px;justify-content:center">${DCOL.map(c=>`<button aria-label="Colour" onclick="DPEN.c='${c}';DPEN.w=${c=="#ffffff"?18:5};render()" style="width:32px;height:32px;border-radius:50%;border:${DPEN.c==c?"3px solid #7c3aed":"1px solid #bbb"};background:${c}">${c=="#ffffff"?"🧽":""}</button>`).join("")}<button class=chip onclick="DPEN.w=DPEN.w==5?10:5;render()">${DPEN.w>=10?"✏️ Thin":"🖌️ Thick"}</button><button class=chip onclick="dWipe()">🗑️ Clear</button><button class=chip id=dg-hint onclick="dDoHint()">💡 Hint</button></div>`;
    else if(!mine&&S0.phase=="draw"&&!S0.gs.includes(DG.pid))h+=`<div class=dgrow><input id=dgi placeholder="Type your guess…" autocomplete=off autocorrect=off enterkeyhint=send style="flex:1;margin:0" onfocus="dKbFix()" onkeydown="if(event.key=='Enter')dDoGuess()"><button class=btn style="width:auto;margin:0;padding:0 18px" onclick="dDoGuess()">Guess</button></div>`;
    else if(!mine&&S0.phase=="draw")h+=`<div class=dgrow style="justify-content:center;color:#16a34a;font-weight:800">✅ You got it! Wait for the others…</div>`;
    h+=`</div>`;
'''
s=s[:a]+new+s[b:]
rep('function dDoGuess(){const el=$("dgi"),t=(el.value||"").trim();if(!t)return;el.value="";','''const dCvW=()=>{const sh=Math.max(480,Math.max(screen.height||800,screen.width||0));return Math.round(Math.min(sh*.40*4/3,640))};
function dKbFix(){const go=()=>{const a=$("dg-anc");if(a)window.scrollTo(0,a.getBoundingClientRect().top+scrollY)};setTimeout(go,60);setTimeout(go,350)}
function dDoGuess(){const el=$("dgi"),t=(el.value||"").trim();if(!t)return;el.value="";try{el.focus()}catch(e){}''')
rep('.ttrow{display:flex;gap:6px;align-items:center;margin:6px 0}','''.ttrow{display:flex;gap:6px;align-items:center;margin:6px 0}
.dghead{display:flex;align-items:center;gap:6px;overflow:hidden}.dghead .back{margin:2px 0;white-space:nowrap}.dgname{font-size:13px;font-weight:800;opacity:.8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-left:auto}
.dgstage{position:sticky;top:0;z-index:20;background:var(--card);border-radius:0 0 20px 20px;padding:4px 6px 8px;margin:0 -6px 8px;box-shadow:0 6px 16px rgba(0,0,0,.12)}
.dgstrip{height:48px;overflow:hidden;display:flex;flex-direction:column;justify-content:center;text-align:center;line-height:1.25}
.dgl1{font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.dgl2{font-size:19px;font-weight:900;letter-spacing:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dgcv{position:relative;max-width:100%;margin:0 auto;background:#fff;border-radius:16px;border:2px solid var(--bd);touch-action:none}
.dgover{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;border-radius:14px;text-align:center;padding:10px;overflow:auto}
.dgrow{display:flex;gap:8px;margin-top:6px;min-height:46px;align-items:center}''')
open('playnest.html','w').write(s);print('ok')
