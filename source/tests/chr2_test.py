import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
AUDIT=open('/home/claude/pn/tests/contrast.py').read().split('AUDIT=r"""')[1].split('"""')[0]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for sch in ['light','dark']:
            c=await b.new_context(viewport={'width':390,'height':844},color_scheme=sch,has_touch=True);await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
            await pg.evaluate("window.__snd=[];const _w=chWarn,_e=chEnd;chWarn=()=>{__snd.push('warn');_w()};chEnd=()=>{__snd.push('end');_e()};0")
            bad=[]
            async def aud(n):
                await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>x.style.animation='none')");bad.extend(await pg.evaluate(AUDIT,n))
            # ---- charades with all 4 types
            await pg.evaluate("gOpen('charades')");await pg.wait_for_timeout(400)
            await pg.evaluate("chTog('i');chTog('a');chTog('s')");await pg.wait_for_timeout(200);await aud('chr-setup');await pg.screenshot(path=f'c2_setup_{sch}.png',full_page=True)
            print(sch,'charades types picked:',await pg.evaluate("chSel()"))
            await pg.fill('#chr','2');await pg.evaluate("chStart()");types=set()
            for k in range(4):
                await pg.evaluate("chShow()");await pg.wait_for_timeout(150);types|=set(await pg.evaluate("CH.opts.map(x=>x.split(':')[0])"))
                if k==0:await aud('chr-pick');await pg.screenshot(path=f'c2_pick_{sch}.png',full_page=True);print(' offered:',await pg.evaluate("CH.opts.map(x=>chIt(x).ty.n+': '+chIt(x).t)"))
                await pg.evaluate("chPick(CH.opts[0])");await pg.wait_for_timeout(150)
                if k==0:await aud('chr-act');await pg.screenshot(path=f'c2_act_{sch}.png',full_page=True)
                await pg.evaluate("chMark(1)")
            print(' types seen across turns:',sorted(types),'| phase',await pg.evaluate("CH.ph"),await pg.evaluate("CH.sc"))
            # ---- draw team mode
            await pg.evaluate("go('dhome')");await pg.wait_for_timeout(300);await pg.screenshot(path=f'c2_dhome_{sch}.png');await pg.click('.opt.dteam');await pg.wait_for_timeout(300)
            print(' draw mode setup types:',await pg.evaluate("chSel().map(t=>chTyInfo(t).n)"),'| charades game kept separately:',await pg.evaluate("!!localStorage.getItem('pn_charades')"))
            await aud('dt-setup');await pg.screenshot(path=f'c2_dsetup_{sch}.png',full_page=True)
            await pg.evaluate("V.chsurf='phone';render()");await pg.fill('#cht1','Kids');await pg.fill('#cht2','Parents');await pg.evaluate("chStart()");await pg.evaluate("chShow()");await pg.wait_for_timeout(200)
            print(' draw options:',await pg.evaluate("CH.opts.map(x=>chIt(x).ty.n+': '+chIt(x).t)"));await aud('dt-pick')
            await pg.click('.chmv');await pg.wait_for_timeout(300);await aud('dt-word');await pg.screenshot(path=f'c2_dword_{sch}.png')
            await pg.click('text=Hide word & start drawing');await pg.wait_for_timeout(300);await pg.click('text=Turn off TV for this game');await pg.wait_for_timeout(400)
            bx=await (await pg.query_selector('#chcv')).bounding_box()
            await pg.mouse.move(bx['x']+40,bx['y']+40);await pg.mouse.down();
            for i in range(20):await pg.mouse.move(bx['x']+40+i*12,bx['y']+40+i*6)
            await pg.mouse.up();await pg.evaluate("chPen('#dc2626')");await pg.mouse.move(bx['x']+200,bx['y']+200);await pg.mouse.down();await pg.mouse.move(bx['x']+300,bx['y']+120);await pg.mouse.up()
            print(' strokes drawn:',await pg.evaluate("CHS.length"),'| word hidden:',await pg.evaluate("$('chpk').style.display"))
            await pg.dispatch_event('text=Hold to peek the word','pointerdown');print(' peek shows:',await pg.evaluate("$('chpk').style.display+' '+$('chpk').textContent"));await pg.dispatch_event('text=Hold to peek the word','pointerup')
            await aud('dt-draw');await pg.screenshot(path=f'c2_ddraw_{sch}.png',full_page=True)
            await pg.evaluate("CH.t0-=106000");await pg.wait_for_timeout(500);await pg.evaluate("CH.t0-=15000");await pg.wait_for_timeout(500);print(' sounds:',await pg.evaluate("__snd.slice(-2)"),'| drawing survived:',await pg.evaluate("CHS.length"))
            await pg.evaluate("chMark(1)");print(' score:',await pg.evaluate("CH.sc"),'turn',await pg.evaluate("CH.t[CH.turn]"))
            seen=set()
            for x in bad:
                k=(x['s'],x['t'])
                if k not in seen:seen.add(k);print('  LOW CONTRAST',x['s'],x['c'],x['fg'],'on',x['bg'],'|',x['t'])
            print(' errors',e);await c.close()
        await b.close()
asyncio.run(run())
