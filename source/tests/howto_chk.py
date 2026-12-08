import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler)
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)))
        await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(1500)
        await pg.screenshot(path='h_land.png',full_page=True)
        await pg.click('.gw:nth-of-type(1) .gxb') if False else None
        btns=await pg.query_selector_all('.gxb');print('toggles:',len(btns))
        await btns[0].click();await pg.wait_for_timeout(300);await (await pg.query_selector_all('.gxb'))[4].click();await pg.wait_for_timeout(400)
        await pg.screenshot(path='h_land2.png',full_page=True)
        print('saved open:',await pg.evaluate("localStorage.getItem('pn_gx')"))
        await pg.evaluate("document.querySelectorAll('.tile')[1].click()");await pg.wait_for_timeout(500);print('tile tap opens:',await pg.evaluate("V.s"))
        await pg.screenshot(path='h_fun.png')
        await pg.evaluate("go('chome')");await pg.wait_for_timeout(500);await pg.screenshot(path='h_chit.png')
        print('errors',e);await b.close()
asyncio.run(run())
