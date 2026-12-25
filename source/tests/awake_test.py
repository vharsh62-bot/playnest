import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
MOCK="""window.__wl=[];Object.defineProperty(navigator,'wakeLock',{value:{request:async t=>{const o={released:false,_l:[],addEventListener(e,f){this._l.push(f)},release:async function(){if(!this.released){this.released=true;__wl.push('release');this._l.forEach(f=>f())}}};__wl.push('lock');return o}},configurable:true});"""
NOWL="""delete Navigator.prototype.wakeLock;try{Object.defineProperty(navigator,'wakeLock',{value:undefined,configurable:true})}catch(e){};window.PlaynestApp={share(){}};"""
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler);await c.add_init_script(MOCK+"window.__rtSend=()=>{};")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
        st=lambda: pg.evaluate("(AWK.wl&&!AWK.wl.released)?'AWAKE':'off'")
        async def step(name,js,w=1300):
            await pg.evaluate(js);await pg.wait_for_timeout(w);print(f'  {name:42} -> {await st()}')
        print('Dumb Charades');await step('setup screen',"go('chr',{chmode:'act'})");await step('30s movie pick',"chStart();chShow()");await step('acting timer',"chPick(CH.opts[0])");await step('marked guessed (next team waiting)',"chMark(1)");await step('left the game',"go('land')")
        print('Draw Drama 2 teams (paper)');await step('drawing timer',"go('chr',{chmode:'draw'});setTimeout(()=>{chStart();chShow();chPick(CH.opts[0])},100)",1500);await step('turn over',"chMark(0)")
        print('Draw Drama 2 teams (phone, waiting for TV)');await step('word shown, timer waiting',"chQuit();V.chsurf='phone';render();setTimeout(()=>{chStart();chShow();chPick(CH.opts[0])},100)",1500);await step('cast step, then drawing',"chDraw();chGo()");await step('turn over',"chMark(0);go('land')")
        print('Alphabet Panic');await pg.evaluate("go('chome');V.cg='npat';render()");await pg.fill('#crn','W');await pg.fill('#dnm','H');await pg.evaluate("cCreate()");await pg.wait_for_timeout(1500)
        await step('room lobby',"0");await step('letter flipped (30s round)',"cDoFlip()");await step('results',"npScore()");await step('left',"cLeave();go('land')")
        print('Draw Drama live room');await pg.evaluate("go('dhome')");await pg.fill('#drn','F');await pg.fill('#dnm','H');await pg.evaluate("dCreate()");await pg.wait_for_timeout(1500)
        await step('lobby',"0");await step('someone drawing',"DG.st.pl.x={n:'P',av:'🐼',s:0};DG.st.phase='draw';DG.st.dr='x';DG.st.word='Samosa';DG.st.cat='Sweets';DG.st.t0=Date.now();DG.st.gs=[];DG.st.hints=[];render()");await step('game over',"DG.st.phase='over';render()")
        print(' wake lock calls:',await pg.evaluate("__wl.join(',')"),'| errors',e)
        await c.close()
        # ---- Playnest Android app: no Wake Lock API -> silent video fallback
        c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler);await c.add_init_script(NOWL)
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
        v=lambda: pg.evaluate("AWK.vid?(AWK.vid.paused?'video paused':'video PLAYING'):'no video'")
        print('Android app (no Wake Lock API): has API?',await pg.evaluate("'wakeLock' in navigator && !!navigator.wakeLock"))
        await pg.evaluate("go('chr',{chmode:'act'})");await pg.wait_for_timeout(300);await pg.evaluate("chStart();chShow();chPick(CH.opts[0])");await pg.mouse.click(200,400);await pg.wait_for_timeout(1500)
        print('  acting timer ->',await v());await pg.evaluate("chMark(1)");await pg.wait_for_timeout(1300);print('  turn over ->',await v(),'| errors',e)
        await b.close()
asyncio.run(run())
