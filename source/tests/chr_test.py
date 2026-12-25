import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
AUDIT=open('/home/claude/pn/tests/contrast.py').read().split('AUDIT=r"""')[1].split('"""')[0]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for sch in ['light','dark']:
            c=await b.new_context(viewport={'width':390,'height':844},color_scheme=sch);await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
            await pg.evaluate("""window.__snd=[];const _w=chWarn,_e=chEnd;chWarn=()=>{__snd.push('warn');_w()};chEnd=()=>{__snd.push('end');_e()};0""")
            bad=[]
            async def aud(n):
                await pg.evaluate("document.querySelectorAll('#app *').forEach(x=>x.style.animation='none')");bad.extend(await pg.evaluate(AUDIT,n))
            await pg.evaluate("go('chr')");await pg.wait_for_timeout(400);await aud('setup');await pg.screenshot(path=f'chr_setup_{sch}.png',full_page=True)
            await pg.fill('#cht1','Mummy Team');await pg.fill('#cht2','Papa Team');await pg.fill('#chr','2');await pg.evaluate("V.chm=2;V.chera='all';chStart()");await pg.wait_for_timeout(300)
            await aud('ready');await pg.screenshot(path=f'chr_ready_{sch}.png')
            await pg.evaluate("chShow()");await pg.wait_for_timeout(400);await aud('pick');await pg.screenshot(path=f'chr_pick_{sch}.png',full_page=True)
            opts=await pg.evaluate("CH.opts.map(i=>MOV[i][0])");print(sch,'3 movies offered:',opts)
            await pg.click('.chmv');await pg.wait_for_timeout(500);await aud('act');await pg.screenshot(path=f'chr_act_{sch}.png',full_page=True)
            print(' timer shows',await pg.evaluate("$('chr-t').textContent"),'| acting:',await pg.evaluate("MOV[CH.pick][0]"))
            await pg.evaluate("CH.t0-=106000");await pg.wait_for_timeout(600);print(' at 1:46 ->',await pg.evaluate("$('chr-t').textContent"),'sounds',await pg.evaluate("__snd"),'| warning style:',await pg.evaluate("$('chr-t').className"))
            await pg.screenshot(path=f'chr_warn_{sch}.png')
            await pg.evaluate("CH.t0-=15000");await pg.wait_for_timeout(600);print(' at 2:00 ->',await pg.evaluate("$('chr-t').textContent"),'sounds',await pg.evaluate("__snd"),"| time's up shown:",await pg.evaluate("$('chr-up').style.display"))
            await pg.screenshot(path=f'chr_up_{sch}.png')
            await pg.evaluate("chMark(1)");await pg.wait_for_timeout(300);print(' after guessed:',await pg.evaluate("CH.sc"),'turn ->',await pg.evaluate("CH.t[CH.turn]"),'round',await pg.evaluate("CH.r"))
            # Papa team: pick timeout -> auto pick
            await pg.evaluate("chShow();CH.t0-=30500");await pg.wait_for_timeout(600);print(' pick timer ran out -> phase',await pg.evaluate("CH.ph"),'auto-picked',await pg.evaluate("MOV[CH.pick][0]"))
            await pg.evaluate("chPause()");t1=await pg.evaluate("$('chr-t').textContent");await pg.wait_for_timeout(1500);print(' paused clock stays:',t1,'->',await pg.evaluate("$('chr-t').textContent"));await pg.evaluate("chPause()")
            await pg.evaluate("chMark(0)");await pg.evaluate("chShow();chPick(CH.opts[0]);chMark(1);chShow();chPick(CH.opts[1]);chMark(1)");await pg.wait_for_timeout(400)
            print(' final:',await pg.evaluate("CH.ph"),await pg.evaluate("CH.sc"),'| no repeats:',await pg.evaluate("new Set(CH.hist.map(x=>x.m)).size==CH.hist.length"))
            await aud('over');await pg.screenshot(path=f'chr_over_{sch}.png',full_page=True)
            print(' reload keeps game:',await (pg.reload()) is not None and await pg.evaluate("go('chr');CH&&CH.ph"))
            seen=set()
            for x in bad:
                k=(x['s'],x['t'])
                if k not in seen:seen.add(k);print('  LOW CONTRAST',x['s'],x['c'],x['fg'],'on',x['bg'],'|',x['t'])
            print(' errors',e);await c.close()
        await b.close()
asyncio.run(run())
