import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler)
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
        await pg.evaluate("go('setup')");await pg.wait_for_timeout(300);await pg.screenshot(path='tt_setup.png')
        await pg.fill('#f','Sharma Family');await pg.fill('#n','Harsh Sharma');await pg.fill('#d','1990-01-01');await pg.evaluate("setup1()");await pg.wait_for_timeout(1800)
        print('after create screen:',await pg.evaluate("V.s"));await pg.screenshot(path='tt_home.png')
        await pg.evaluate("go('gman')");await pg.wait_for_timeout(300);await pg.screenshot(path='tt_gman.png')
        print('errors',e);await b.close()
asyncio.run(run())
