import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler);await c.add_init_script("window.__rtSend=()=>{}")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto(URL);await pg.wait_for_timeout(800)
        await pg.evaluate("go('dhome')");await pg.fill('#drn','Friday Fun');await pg.fill('#dnm','Harsh');await pg.evaluate("dCreate()");await pg.wait_for_timeout(1800);await pg.screenshot(path='sh_draw.png')
        await pg.evaluate("go('chome');V.cg='npat';render()");await pg.fill('#crn','Word Race');await pg.fill('#dnm','Harsh');await pg.evaluate("cCreate()");await pg.wait_for_timeout(1800);await pg.screenshot(path='sh_chit.png')
        await pg.evaluate("cDoFlip()");await pg.wait_for_timeout(500);await pg.screenshot(path='sh_chit_play.png')
        print('errors',e);await b.close()
asyncio.run(run())
