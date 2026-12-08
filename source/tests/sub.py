import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(me=None):
            c=await b.new_context(viewport={'width':390,'height':900});await c.route('**/*supabase.co/**',handler)
            if me: await c.add_init_script(f"localStorage.setItem('pn_me',JSON.stringify({json.dumps(me)}))")
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(700);return pg,e
        B,eb=await phone();await B.evaluate("go('setup')");await B.fill('#f','Book Club');await B.fill('#n','Anita Rao');await B.fill('#d','1985-05-05');await B.evaluate("setup1()");await B.wait_for_timeout(1400);other=await B.evaluate("SY.code")
        A,ea=await phone()
        for g in ['Design Team','Sharma Family']:
            await A.evaluate("go('setup')");await A.fill('#f',g);await A.fill('#n','Harsh Sharma');await A.fill('#d','1990-01-01');await A.evaluate("setup1()");await A.wait_for_timeout(1400)
        await A.evaluate(f"joinGroup('{other}','Harsh Sharma','1990-01-01')");await A.wait_for_timeout(1200)
        await A.evaluate("ALLF.t=0;go('land')");await A.wait_for_timeout(2200)
        print('rows:',await A.evaluate("[...document.querySelectorAll('#app .ttg')].map(x=>x.textContent.replace(/\\s+/g,' ').trim())"))
        print('gears:',await A.evaluate("document.querySelectorAll('#app .ttgear').length"))
        await A.screenshot(path='/home/claude/pn/tests/sub.png',clip={'x':0,'y':150,'width':390,'height':560})
        await A.emulate_media(color_scheme='dark');await A.wait_for_timeout(600);await A.screenshot(path='/home/claude/pn/tests/sub_dark.png',clip={'x':0,'y':150,'width':390,'height':560})
        print('errors',ea,eb);await b.close()
asyncio.run(run())
