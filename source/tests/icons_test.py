import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
AUDIT=open('/home/claude/pn/tests/contrast.py').read().split('AUDIT=r"""')[1].split('"""')[0]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for sch in ['light','dark']:
            c=await b.new_context(viewport={'width':390,'height':844},color_scheme=sch,has_touch=True,is_mobile=True);await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(1200)
            print(sch,'icons:',await pg.evaluate("[...document.querySelectorAll('.gic .gl')].map(x=>x.textContent)"),'| selected:',await pg.evaluate("document.querySelector('.gic.on .gl').textContent"))
            await pg.screenshot(path=f'ic_{sch}.png',full_page=True)
            ic=await pg.query_selector_all('.gic');await ic[4].tap();await pg.wait_for_timeout(600)
            print(' single tap Childhood Classics -> screen',await pg.evaluate("V.s"),'| details for:',await pg.evaluate("document.querySelector('.gpanel b').textContent"))
            await pg.screenshot(path=f'ic_tap_{sch}.png',full_page=True)
            res=[]
            for i in range(6):
                await pg.evaluate("go('land')");await pg.wait_for_timeout(350)
                el=(await pg.query_selector_all('.gic'))[i];await el.tap();await pg.wait_for_timeout(120);el=(await pg.query_selector_all('.gic'))[i];await el.tap();await pg.wait_for_timeout(400)
                res.append(await pg.evaluate("V.s+(V.k?':'+V.k:'')+(V.chmode?':'+V.chmode:'')"))
            print(' double tap opens:',res)
            await pg.evaluate("go('land')");await pg.wait_for_timeout(300);el=(await pg.query_selector_all('.gic'))[1];await el.tap();await pg.wait_for_timeout(700);el=(await pg.query_selector_all('.gic'))[1];await el.tap();await pg.wait_for_timeout(400)
            print(' two slow taps stay on home:',await pg.evaluate("V.s"))
            await pg.click('.btn.gpo');await pg.wait_for_timeout(300);print(' Open button ->',await pg.evaluate("V.s+':'+V.k"))
            await pg.evaluate("go('land')");await pg.wait_for_timeout(600);await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>x.style.animation='none')")
            bad=await pg.evaluate(AUDIT,'land')
            for x in bad:print('  LOW',x['c'],x['fg'],x['bg'],x['t'])
            print(' errors',e);await c.close()
        await b.close()
asyncio.run(run())
