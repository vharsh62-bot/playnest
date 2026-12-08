import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler)
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(1500)
        await pg.screenshot(path='gop.png',full_page=True)
        res=[]
        for i in range(5):
            await pg.evaluate("go('land')");await pg.wait_for_timeout(300)
            await (await pg.query_selector_all('.gop'))[i].click();await pg.wait_for_timeout(400);res.append(await pg.evaluate("V.s"))
        print('› opens:',res);print('errors',e);await b.close()
asyncio.run(run())
