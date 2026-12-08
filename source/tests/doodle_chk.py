import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':900});await c.route('**/*supabase.co/**',handler)
        await c.add_init_script("window.__rtSend=()=>{}")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)))
        await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
        print('home tile:', await pg.evaluate("[...document.querySelectorAll('.tile b')].map(x=>x.textContent)"))
        await pg.evaluate("go('dhome')");await pg.wait_for_timeout(500);await pg.evaluate("document.querySelector('details').open=true");await pg.screenshot(path='doodle_home.png',full_page=True)
        await pg.fill('#drn','Friday Fun');await pg.fill('#dnm','Harsh');await pg.evaluate("dCreate()");await pg.wait_for_timeout(1800)
        code=await pg.evaluate("DG.code")
        await pg.evaluate("DG.st.phase='draw';DG.st.word='Samosa';DG.st.gs=['x'];DG.st.hints=[1];DG.strokes=[{c:'#000',w:3,p:[[0,0],[1,1]]}];DG.st.pl[DG.pid].s=40;dSave()");await pg.wait_for_timeout(800)
        print('saved in database:',json.dumps(DB[code]['state']['S'],ensure_ascii=False))
        print('errors',e);await b.close()
asyncio.run(run())
