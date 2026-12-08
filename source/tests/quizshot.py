import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for sch in ['dark','light']:
            c=await b.new_context(viewport={'width':390,'height':844},color_scheme=sch);await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
            await pg.evaluate("go('setup')");await pg.fill('#f','Home Sweet Home');await pg.fill('#n','Harsh');await pg.fill('#d','1990-01-01');await pg.evaluate("setup1()");await pg.wait_for_timeout(1500)
            sid=await pg.evaluate("(DB.sub.find(s=>DB.qs.some(q=>q.s==s.id))||{}).id")
            await pg.evaluate(f"quiz('{sid}');V.rules=0;render()");await pg.wait_for_timeout(1200);await pg.screenshot(path=f'quiz_{sch}.png')
            print(await pg.evaluate("(()=>{const o=[];document.querySelectorAll('#app>*').forEach(x=>o.push(x.tagName+'.'+x.className+': '+x.textContent.slice(0,60)+' | color '+getComputedStyle(x).color));return o.slice(0,6)})()"))
            await c.close()
        await b.close()
asyncio.run(run())
