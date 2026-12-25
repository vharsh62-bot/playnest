import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
AUDIT=open('/home/claude/pn/tests/contrast.py').read().split('AUDIT=r"""')[1].split('"""')[0]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for sch in ['light','dark']:
            c=await b.new_context(viewport={'width':390,'height':844},color_scheme=sch);await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
            fs=lambda: pg.evaluate("!!document.fullscreenElement")
            await pg.evaluate("go('chr',{chmode:'act'})");await pg.wait_for_timeout(300);await pg.click('text=Start game');await pg.wait_for_timeout(500)
            print(sch,'full screen after Start:',await fs(),'| DND reminder shown:',await pg.evaluate("!!document.querySelector('.chdnd')"))
            await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>x.style.animation='none')");bad=await pg.evaluate(AUDIT,'ready')
            await pg.screenshot(path=f'dnd_{sch}.png',full_page=True)
            await pg.click('text=Done, hide this');await pg.wait_for_timeout(200);print('  reminder hidden after Done:',await pg.evaluate("!document.querySelector('.chdnd')"))
            await pg.evaluate("chShow();chPick(CH.opts[0]);chMark(1)");await pg.wait_for_timeout(200);print('  stays hidden next turn:',await pg.evaluate("!document.querySelector('.chdnd')"),'| still full screen:',await fs())
            await pg.evaluate("go('land')");await pg.wait_for_timeout(400);print('  left game -> full screen off:',not await fs())
            await pg.evaluate("go('chr',{chmode:'draw'})");await pg.wait_for_timeout(200);await pg.evaluate("chQuit();V.chsurf='phone';render()");await pg.wait_for_timeout(200);await pg.evaluate("chStart();chShow();chPick(CH.opts[0]);chDraw()");await pg.wait_for_timeout(300)
            print('  cast step mentions Do Not Disturb:',await pg.evaluate("document.querySelector('.chcast').innerText.includes('Do Not Disturb')"))
            for x in bad:print('  LOW',x['s'],x['c'],x['fg'],x['bg'],x['t'])
            print('  errors',e);await c.close()
        await b.close()
asyncio.run(run())
