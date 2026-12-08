s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
rep('const dnrm=x=>String(x||"").toLowerCase().replace(/[^a-z0-9]/g,"");','''const dnrm=x=>String(x||"").toLowerCase().replace(/[^a-z0-9]/g,"");
const lev=(a,b)=>{const m=a.length,n=b.length,d=[];for(let i=0;i<=m;i++){d[i]=[i];for(let j=1;j<=n;j++)d[i][j]=i?0:j}
  for(let i=1;i<=m;i++)for(let j=1;j<=n;j++){const c=a[i-1]==b[j-1]?0:1;d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+c);if(i>1&&j>1&&a[i-1]==b[j-2]&&a[i-2]==b[j-1])d[i][j]=Math.min(d[i][j],d[i-2][j-2]+1)}return d[m][n]};
const near=(a,b)=>{if(!a||!b)return false;if(a==b)return true;const n=Math.max(a.length,b.length),t=n>=9?2:n>=4?1:0;return t>0&&Math.abs(a.length-b.length)<=t&&lev(a,b)<=t};
const spA=on=>on?'spellcheck=true autocorrect=on autocapitalize=words':'spellcheck=false autocorrect=off autocapitalize=off';''')
rep('const dBlank=()=>({phase:"lobby",','const dBlank=()=>({sp:1,phase:"lobby",')
rep('if(dnrm(t)&&dnrm(t)==dnrm(S0.word)){S0.gs.push(pid);S0.pl[pid].s+=10;dSys("✅ "+S0.pl[pid].n+" guessed it! +10","ok");dBroadcast(0)}',
    'const ex=dnrm(t)&&dnrm(t)==dnrm(S0.word),cl=!ex&&S0.sp!==0&&near(dnrm(t),dnrm(S0.word));if(ex||cl){S0.gs.push(pid);S0.pl[pid].s+=10;dSys("✅ "+S0.pl[pid].n+" guessed it! +10"+(cl?" ✨ (close spelling)":""),"ok");dBroadcast(0)}')
rep('S0={phase:T.phase=="over"?"over":"lobby",pl:','S0={sp:T.sp===0?0:1,phase:T.phase=="over"?"over":"lobby",pl:')
rep('<label class=mu style="display:block;margin-top:10px">Points to win</label>','<button class="chip ${S0.sp!==0?"on":""}" style="margin-top:10px" onclick="DG.st.sp=DG.st.sp===0?1:0;dBroadcast(0);render()">✨ Spell check: ${S0.sp!==0?"On (small typos count)":"Off (exact spelling)"}</button><label class=mu style="display:block;margin-top:10px">Points to win</label>')
rep('''else h+=`<div class=card style="text-align:center">⏳ Waiting for the room's creator to start the game…</div>`}''','''else h+=`<div class=card style="text-align:center">⏳ Waiting for the room's creator to start the game…<div class=mu style="font-size:12px;margin-top:4px">✨ Spell check ${S0.sp!==0?"on: small typos still count":"off: exact spelling only"}</div></div>`}''')
rep('<input id=dgi placeholder="Type your guess…" autocomplete=off autocorrect=off enterkeyhint=send','<input id=dgi placeholder="Type your guess…" autocomplete=off ${spA(S0.sp!==0)} enterkeyhint=send')
rep(':{g:g,phase:"lobby",pl:{},rd:0,letter:"",used:[],t0:0,subs:{},res:null,flipBy:""};',':{g:g,sp:1,phase:"lobby",pl:{},rd:0,letter:"",used:[],t0:0,subs:{},res:null,flipBy:""};')
rep('''  for(let f=0;f<4;f++){const cnt={};Object.entries(S0.subs).forEach(([p,s])=>{const w=s.a[f];if(ok(w)){const n=dnrm(w);cnt[n]=(cnt[n]||0)+1}});
    Object.entries(S0.subs).forEach(([p,s])=>{const w=s.a[f];if(ok(w)){const v=cnt[dnrm(w)]>1?5:10;res[p].pts[f]=v;res[p].tot+=v}})}''',
'''  const sp=S0.sp!==0;for(let f=0;f<4;f++){const L=Object.entries(S0.subs).filter(([p,s])=>ok(s.a[f])).map(([p,s])=>[p,dnrm(s.a[f])]);
    L.forEach(([p,n])=>{const dup=L.some(([q,m])=>q!=p&&(m==n||(sp&&near(m,n)))),v=dup?5:10;res[p].pts[f]=v;res[p].tot+=v})}''')
rep('<input id=np${i} placeholder="${f} starting with ${E(S0.letter)}" autocomplete=off maxlength=40>','<input id=np${i} placeholder="${f} starting with ${E(S0.letter)}" autocomplete=off ${spA(S0.sp!==0)} maxlength=40>')
rep('''<p class=mu style="margin:0 0 6px">${Object.keys(S0.pl).length} players here · anyone can flip the next chit</p>''','''<p class=mu style="margin:0 0 6px">${Object.keys(S0.pl).length} players here · anyone can flip the next chit</p>${CG.host?`<button class="chip ${S0.sp!==0?"on":""}" style="margin:0 0 8px" onclick="CG.st.sp=CG.st.sp===0?1:0;cBroadcast(1);render()">✨ Spell check: ${S0.sp!==0?"On":"Off"}</button>`:`<div class=mu style="font-size:12px;margin-bottom:6px">✨ Spell check ${S0.sp!==0?"on":"off"}</div>`}''')
rep('10 points for a unique answer, 5 if someone wrote the same, 0 if empty or not starting with ${E(S0.letter)}.','10 points for a unique answer, 5 if someone wrote the same${S0.sp!==0?" (small spelling slips count as the same)":""}, 0 if empty or not starting with ${E(S0.letter)}.')
rep('"Hint after 30s. First to 100 wins. Drawings are never saved."]','"Hint after 30s. First to 100 wins. Drawings are never saved.","✨ Spell check on? Small typos still count."]')
rep('"Fastest to submit gets the 🥇."]','"Fastest to submit gets the 🥇.","✨ Spell check on? Small spelling slips count as the same answer."]')
s=s.replace("Chit Games","Childhood Classics")
open('playnest.html','w').write(s);print('ok')
