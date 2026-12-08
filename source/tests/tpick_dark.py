import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for sch in ['dark','light']:
            c=await b.new_context(viewport={'width':390,'height':844},color_scheme=sch);await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
            for g in ['Home Sweet Home','Office Gang']:
                await pg.evaluate("go('setup')");await pg.fill('#f',g);await pg.fill('#n','Harsh');await pg.fill('#d','1990-01-01');await pg.evaluate("setup1()");await pg.wait_for_timeout(1500)
            await pg.evaluate("go('tpick');loadFams()");await pg.wait_for_timeout(1500);await pg.screenshot(path=f'tpick_{sch}.png')
            await pg.evaluate("go('land')");await pg.wait_for_timeout(900);await pg.screenshot(path=f'land_{sch}.png',full_page=True)
            print(sch,'errors',e);await c.close()
        await b.close()
asyncio.run(run())
