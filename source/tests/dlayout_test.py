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
            await pg.evaluate("go('chr',{chmode:'draw'})");await pg.wait_for_timeout(200);await pg.evaluate("V.chsurf='phone';V.chtv=false;render()")
            await pg.evaluate("chStart();chShow()");await pg.wait_for_timeout(100);await pg.evaluate("chPick(CH.opts[0])");await pg.wait_for_timeout(200);await pg.click('text=Start drawing');await pg.wait_for_timeout(500)
            box=lambda sel: pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]}})()")
            cv=await box('#chcv');g=await box('.chok');print(sch,'PORTRAIT board (x,y,w,h):',cv,'| Guessed button bottom:',g[1]+g[3],'(screen 844) | wide layout:',await pg.evaluate("document.body.classList.contains('chd')"))
            await pg.mouse.move(cv[0]+cv[2]*.2,cv[1]+cv[3]*.2);await pg.mouse.down()
            for i in range(1,11):await pg.mouse.move(cv[0]+cv[2]*(.2+.06*i),cv[1]+cv[3]*(.2+.06*i))
            await pg.mouse.up();await pg.screenshot(path=f'dl_portrait_{sch}.png')
            bad=await pg.evaluate(AUDIT,'portrait')
            await pg.evaluate("document.fullscreenElement&&document.exitFullscreen()");await pg.wait_for_timeout(300);await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(700)
            cv2=await box('#chcv');s=await box('.chdside');g2=await box('.chok')
            print('  LANDSCAPE board:',cv2,'| side column:',s,'| Guessed visible:',g2[1]+g2[3]<=390,'| strokes kept:',await pg.evaluate("CHS.length"))
            # drawn line should still be a 45-degree-ish diagonal (shape kept)
            ang=await pg.evaluate("(()=>{const s=CHS[0].p,a=s[0],z=s[s.length-1];return [(z[0]-a[0])*CHREF.w,(z[1]-a[1])*CHREF.h]})()")
            print('  line direction kept (dx,dy in px of original):',[round(x) for x in ang])
            await pg.screenshot(path=f'dl_land_{sch}.png');bad+=await pg.evaluate(AUDIT,'landscape')
            await pg.evaluate("chMark(1)");await pg.wait_for_timeout(200);print('  after turn: wide layout off:',not await pg.evaluate("document.body.classList.contains('chd')"))
            for x in bad:print('  LOW',x['s'],x['c'],x['fg'],x['bg'],x['t'])
            print('  errors',e);await c.close()
        await b.close()
asyncio.run(run())
