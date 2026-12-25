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
            bad=[]
            async def aud(n):
                await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>x.style.animation='none')");bad.extend(await pg.evaluate(AUDIT,n))
            T=lambda: pg.evaluate("($('chr-t')||{}).textContent")
            await pg.evaluate("go('chr',{chmode:'draw'})");await pg.wait_for_timeout(300);await aud('setup');await pg.screenshot(path=f'cast_setup_{sch}.png',full_page=True)
            print(sch,'default surface:',await pg.evaluate("V.chsurf!='phone'?'paper':'phone'"));await pg.evaluate("V.chsurf='phone';render()");print(' TV default when on phone:',await pg.evaluate("V.chtv!==false"))
            await pg.evaluate("chStart()");print(' game TV mode:',await pg.evaluate("CH.tvm"))
            await pg.evaluate("chShow()");await pg.evaluate("chPick(CH.opts[0])");await pg.wait_for_timeout(1500);print(' word shown, timer waits:',await T())
            await pg.click('text=Hide word & start drawing');await pg.wait_for_timeout(1500);print(' cast screen shown:',await pg.evaluate("!!document.querySelector('.chcast')"),'| word visible on screen:',await pg.evaluate("document.body.innerText.includes(chIt(CH.pick).t)"),'| timer still:',await T())
            await aud('cast');await pg.screenshot(path=f'cast_card_{sch}.png',full_page=True)
            await pg.click("text=It's on the TV: start timer");await pg.wait_for_timeout(1600);print(' after confirm: board',await pg.evaluate("!!$('chcv')"),'timer',await T(),'| peek button hidden:',await pg.evaluate("!document.body.innerText.includes('Hold to peek')"))
            await pg.screenshot(path=f'cast_draw_{sch}.png',full_page=True)
            await pg.evaluate("chMark(1)");await pg.wait_for_timeout(200);print(' ready screen reminder:',await pg.evaluate("document.body.innerText.includes('Stop it now')"));await aud('ready')
            await pg.evaluate("chShow();chPick(CH.opts[0]);chDraw()");await pg.wait_for_timeout(200);await pg.click('text=Skip TV, start timer');await pg.wait_for_timeout(1300);print(' skip this turn -> timer',await T(),'| TV mode still on:',await pg.evaluate("CH.tvm"))
            await pg.evaluate("chMark(0);chShow();chPick(CH.opts[0]);chDraw()");await pg.wait_for_timeout(200);await pg.click('text=Turn off TV for this game');await pg.wait_for_timeout(300);print(' turn off TV -> tvm',await pg.evaluate("CH.tvm"),'timer running:',await pg.evaluate("!CH.pa"))
            await pg.evaluate("chMark(0);chShow();chPick(CH.opts[0]);chDraw()");await pg.wait_for_timeout(300);print(' next turn goes straight to drawing:',await pg.evaluate("!!$('chcv')"),'| peek back:',await pg.evaluate("document.body.innerText.includes('Hold to peek')"))
            await pg.evaluate("chQuit();V.chsurf='phone';V.chtv=false;render()");await pg.wait_for_timeout(200);await pg.evaluate("chStart();chShow();chPick(CH.opts[0]);chDraw()");await pg.wait_for_timeout(300);print(' TV off in setup -> straight to drawing:',await pg.evaluate("!!$('chcv')"))
            await pg.evaluate("chQuit();go('chr',{chmode:'act'})");await pg.wait_for_timeout(200);await pg.evaluate("chStart();chShow();chPick(CH.opts[0])");await pg.wait_for_timeout(1300);print(' charades unaffected, timer runs at once:',await T())
            await pg.evaluate("chQuit();go('chr',{chmode:'draw'})");await pg.wait_for_timeout(200);await pg.evaluate("V.chsurf=undefined;render()");await pg.wait_for_timeout(200)
            print(' paper mode: TV option hidden:',await pg.evaluate("!document.body.innerText.includes('Screen cast to TV')"));await aud('paper-setup');await pg.screenshot(path=f'paper_setup_{sch}.png',full_page=True)
            await pg.evaluate("window.__snd=[];const _w=chWarn,_e=chEnd;chWarn=()=>{__snd.push('warn');_w()};chEnd=()=>{__snd.push('end');_e()};0")
            await pg.evaluate("chStart();chShow();chPick(CH.opts[0])");await pg.wait_for_timeout(1300)
            print(' paper turn: timer runs at once',await T(),'| no drawing board:',await pg.evaluate("!$('chcv')"),'| no cast screen:',await pg.evaluate("!document.querySelector('.chcast')"),'| DRAW NOW + hide button:',await pg.evaluate("document.body.innerText.includes('DRAW NOW')&&document.body.innerText.includes('Hide name')"))
            await aud('paper-act');await pg.screenshot(path=f'paper_act_{sch}.png',full_page=True)
            await pg.click('text=Hide name');await pg.wait_for_timeout(200);print(' word hidden:',await pg.evaluate("!document.body.innerText.includes(chIt(CH.pick).t)"))
            await pg.evaluate("CH.t0-=106000");await pg.wait_for_timeout(500);await pg.evaluate("CH.t0-=15000");await pg.wait_for_timeout(500);print(' sounds:',await pg.evaluate("__snd"))
            await pg.evaluate("chMark(1)");print(' score',await pg.evaluate("CH.sc"),'| no cast reminder on paper:',await pg.evaluate("!document.body.innerText.includes('Stop it now')"))
            seen=set()
            for x in bad:
                k=(x['s'],x['t'])
                if k not in seen:seen.add(k);print('  LOW',x['s'],x['c'],x['fg'],x['bg'],x['t'])
            print(' errors',e);await c.close()
        await b.close()
asyncio.run(run())
