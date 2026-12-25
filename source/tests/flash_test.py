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
            vis=lambda: pg.evaluate("document.querySelector('#app').innerText.includes(chIt(CH.pick).t)")
            bad=[]
            async def aud(n):
                await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>x.style.animation='none')");bad.extend(await pg.evaluate(AUDIT,n))
            for mode,surf in [('act',None),('draw','paper'),('draw','phone')]:
                await pg.evaluate(f"go('chr',{{chmode:'{mode}'}})");await pg.wait_for_timeout(200)
                if surf:await pg.evaluate(f"V.chsurf='{surf}';V.chtv=false;render()")
                await pg.evaluate("chStart();chShow()");await pg.wait_for_timeout(150);await pg.evaluate("chPick(CH.opts[0])");await pg.wait_for_timeout(300)
                tag=mode+('/'+surf if surf else '');a=await vis()
                if sch=='light':await pg.screenshot(path=f'fl_hidden_{mode}{surf or ""}.png')
                await aud(tag+' hidden')
                await pg.click('text=Show for 2 seconds');await pg.wait_for_timeout(500);bb=await vis()
                if sch=='light':await pg.screenshot(path=f'fl_shown_{mode}{surf or ""}.png')
                await aud(tag+' shown')
                await pg.wait_for_timeout(1900);cc=await vis()
                print(f'{sch} {tag:11} hidden at start: {not a} | shown after tap: {bb} | hidden again after 2s: {not cc}')
                if surf=='phone':
                    await pg.click('text=Start drawing');await pg.wait_for_timeout(300);print('   drawing board:',await pg.evaluate("!!$('chcv')"))
                    await pg.click('text=Show word for 2 seconds');await pg.wait_for_timeout(300);x=await pg.evaluate("$('chpk').style.display");await pg.wait_for_timeout(2000);y=await pg.evaluate("$('chpk').style.display")
                    print('   peek while drawing:',x,'->',y,'| drawing kept:',await pg.evaluate("!!$('chcv')"))
                await pg.evaluate("chQuit()")
            for x in bad:print('  LOW',x['s'],x['c'],x['fg'],x['bg'],x['t'])
            print(' errors',e);await c.close()
        await b.close()
asyncio.run(run())
