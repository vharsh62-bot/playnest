import asyncio,sys,json
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
AUDIT=r"""(name)=>{const P=s=>{const m=s.match(/rgba?\(([^)]+)\)/);if(!m)return null;const a=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return[a[0],a[1],a[2],a.length>3?a[3]:1]};
const L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const CR=(a,b)=>{const x=L(a),y=L(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const bgOf=el=>{let e=el;const st=[];while(e&&e.nodeType==1){const cs=getComputedStyle(e);if(cs.backgroundImage&&cs.backgroundImage.includes("gradient")){const c=P(cs.backgroundImage);if(c&&c[3]>.4){st.push(c);if(c[3]>.85)break}}const c=P(cs.backgroundColor);if(c&&c[3]>0){st.push(c);if(c[3]>.85)break}e=e.parentElement}
  let base=[255,255,255];if(!st.length||st[st.length-1][3]<=.85){const hb=P(getComputedStyle(document.body).backgroundColor)||P(getComputedStyle(document.documentElement).backgroundColor);base=hb&&hb[3]>0?hb.slice(0,3):(matchMedia('(prefers-color-scheme: dark)').matches?[20,16,40]:[255,255,255])}
  let col=base;for(let i=st.length-1;i>=0;i--){const c=st[i];if(i==st.length-1&&c[3]>.85){col=c.slice(0,3);continue}col=[0,1,2].map(k=>c[k]*c[3]+col[k]*(1-c[3]))}return col};
const out=[];document.querySelectorAll('#app *').forEach(el=>{const t=[...el.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join(' ').trim();if(!t||!/[A-Za-z0-9]/.test(t))return;const r=el.getBoundingClientRect();if(r.width<2||r.height<2)return;const cs=getComputedStyle(el);if(cs.visibility=='hidden'||+cs.opacity<.3)return;
  const fg=P(cs.color);if(!fg)return;const bg=bgOf(el);const c=CR(fg,bg);if(c<3)out.push({s:name,t:t.slice(0,50),c:+c.toFixed(2),fg:cs.color,bg:'rgb('+bg.map(Math.round).join(',')+')'})});return out}"""
async def run(scheme):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},color_scheme=scheme);await c.route('**/*supabase.co/**',handler);await c.add_init_script("window.__rtSend=()=>{}")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(900)
        res=[]
        async def chk(name,js=None,wait=500):
            if js:await pg.evaluate(js)
            await pg.wait_for_timeout(wait)
            await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>{x.style.animation='none'})");await pg.wait_for_timeout(100)
            res.extend(await pg.evaluate(AUDIT,name))
        await chk('land',"localStorage.setItem('pn_gx',JSON.stringify(['tt','fun','party','doodle','chit']));render()")
        await chk('tme',"go('tme')");await chk('tjoin',"go('tjoin')");await chk('setup',"go('setup')")
        await pg.fill('#f','Home Sweet Home');await pg.fill('#n','Harsh');await pg.fill('#d','1990-01-01');await pg.evaluate("setup1()");await pg.wait_for_timeout(1500)
        await chk('home','window.scrollTo(0,0)')
        sid=await pg.evaluate("(DB.sub.find(s=>DB.qs.some(q=>q.s==s.id))||{}).id")
        await chk('quiz-rules',f"quiz('{sid}')");await chk('quiz-q',"V.rules=0;render()")
        await pg.evaluate("document.querySelector('.opt')&&document.querySelector('.opt').click()");await chk('quiz-after')
        await chk('home2',"go('home')");await chk('all',"go('all')");await chk('gman',"go('gman')");await chk('manage',"go('manage')");await chk('qman',"go('qman')");await chk('rename',"go('rename')")
        await chk('tpick',"go('tpick');loadFams()",1200);await chk('love',"go('love')")
        await chk('fun-mode',"go('gsel',{k:'fun',pl:[]})");await chk('fun-steps',"V.md='off';render()")
        await pg.evaluate("try{startGame()}catch(e){}");await chk('fun-game')
        await chk('party-mode',"go('gsel',{k:'party',pl:[]})");await chk('party-steps',"V.md='off';render()");await pg.evaluate("try{startGame()}catch(e){}");await chk('party-game')
        await chk('dhome',"go('dhome')");await pg.fill('#drn','Fun');await pg.fill('#dnm','Harsh');await pg.evaluate("dCreate()");await pg.wait_for_timeout(1500);await chk('draw-lobby')
        await chk('draw-live',"(()=>{const S0=DG.st;S0.pl.x={n:'Priya',av:'🐼',s:10};S0.phase='draw';S0.dr='x';S0.word='Samosa';S0.cat='Sweets';S0.t0=Date.now();S0.gs=[];S0.hints=[];render()})()")
        await chk('chome',"go('chome')");await pg.evaluate("V.cg='rmcs';render()");await pg.fill('#crn','R');await pg.fill('#dnm','Harsh');await pg.evaluate("cCreate()");await pg.wait_for_timeout(1500);await chk('rmcs-lobby')
        await chk('npat-home',"go('chome');V.cg='npat';render()");await pg.fill('#crn','W');await pg.fill('#dnm','Harsh');await pg.evaluate("cCreate()");await pg.wait_for_timeout(1500);await chk('npat-lobby')
        await chk('npat-play',"cDoFlip()");await chk('npat-res',"npScore()")
        await chk('alog',"go('alog')");await chk('adm',"ADM=1;go('adm')")
        await b.close();return res,e
async def main():
    allr=[]
    for sch in ['dark','light']:
        r,e=await run(sch);print(sch,'errors',e[:3]);[x.update(m=sch) for x in r];allr+=r
    seen=set()
    for x in allr:
        k=(x['m'],x['s'],x['t'],x['fg'])
        if k in seen:continue
        seen.add(k);print(f"{x['m']:5} {x['s']:12} {x['c']:5} {x['fg']:24} on {x['bg']:18} | {x['t']}")
    json.dump(allr,open('/home/claude/pn/tests/contrast.json','w'))
asyncio.run(main())
