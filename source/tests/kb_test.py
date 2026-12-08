import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html';PAGES=[]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(url=URL,h=844):
            c=await b.new_context(viewport={'width':390,'height':h},screen={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);await c.route('**/*supabase.co/**',handler)
            async def send(src,m):
                for pg in PAGES:
                    if pg is not src['page']:
                        try: await pg.evaluate("m=>window.__rtRecv&&window.__rtRecv(m)",m)
                        except Exception: pass
            await c.expose_binding('__rtSend',send)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));PAGES.append(pg);await pg.goto(url);await pg.wait_for_timeout(900);return pg,e
        H,eh=await phone();await H.evaluate("go('dhome')");await H.fill('#drn','Friday Fun');await H.fill('#dnm','Harsh');await H.evaluate("dCreate()");await H.wait_for_timeout(1800)
        code=await H.evaluate("DG.code")
        G,eg=await phone(URL+'?draw='+code);await G.fill('#dnm','Priya');await G.evaluate("dJoin()");await G.wait_for_timeout(1200)
        await H.evaluate("dStart()");await H.wait_for_timeout(700)
        dr=H if await H.evaluate("DG.st.dr==DG.pid") else G; gs=G if dr is H else H
        await dr.screenshot(path='kb_pick.png')
        await dr.evaluate("dDoPick(0)");await dr.wait_for_timeout(700)
        await dr.evaluate("DG.strokes.push({c:'#e11d74',w:6,p:[[.1,.1],[.5,.8],[.9,.2]]});dSend('stroke',DG.strokes[0]);dDrawSeg(DG.strokes[0])");await gs.wait_for_timeout(400)
        cv=lambda pg: pg.evaluate("(()=>{const r=$('dgc').getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),Math.round(r.width)]})()")
        before=await cv(gs);print('guesser board before keyboard (top,bottom,width):',before)
        await gs.screenshot(path='kb_before.png')
        await gs.click('#dgi');await gs.wait_for_timeout(600)
        r=await cv(gs);inp=await gs.evaluate("(()=>{const r=$('dgi').getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)]})()")
        print('TAP GUESS BOX (phone does not report keyboard): keyboard mode:',await gs.evaluate("document.body.classList.contains('kb')"),'| board',r,'| guess box',inp,'| all within top 42% (354px):',inp[1]<=354)
        await gs.screenshot(path='kb_tap.png')
        await gs.click('#dgi');await gs.set_viewport_size({'width':390,'height':430});await gs.wait_for_timeout(1100)
        after=await cv(gs);inp=await gs.evaluate("(()=>{const r=$('dgi').getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)]})()")
        print('KEYBOARD OPEN (430px visible): keyboard mode:',await gs.evaluate("document.body.classList.contains('kb')"),'| header hidden:',await gs.evaluate("getComputedStyle(document.querySelector('.dghead')).display=='none'"),'| board',after,'| guess box',inp,'| board fully visible:',after[0]>=0 and after[1]<=430,'| guess box visible:',inp[1]<=430)
        await gs.screenshot(path='kb_after.png')
        await gs.type('#dgi','abc');await gs.keyboard.press('Enter');await gs.wait_for_timeout(400);print('after sending a guess: still typing:',await gs.evaluate("document.activeElement&&document.activeElement.id"),'| board',await cv(gs))
        await gs.evaluate("document.activeElement.blur()");await gs.set_viewport_size({'width':390,'height':844});await gs.wait_for_timeout(700)
        print('KEYBOARD CLOSED: keyboard mode:',await gs.evaluate("document.body.classList.contains('kb')"),'| header visible:',await gs.evaluate("getComputedStyle(document.querySelector('.dghead')).display!='none'"),'| board',await cv(gs))
        # keyboard dismissed with back button while input still focused
        await gs.click('#dgi');await gs.set_viewport_size({'width':390,'height':430});await gs.wait_for_timeout(900);await gs.set_viewport_size({'width':390,'height':844});await gs.wait_for_timeout(700)
        print('keyboard closed by back button (box still focused): keyboard mode:',await gs.evaluate("document.body.classList.contains('kb')"))
        print('errors',eh,eg);await b.close()
asyncio.run(run())
