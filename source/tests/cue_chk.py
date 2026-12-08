import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler);await c.add_init_script("window.__rtSend=()=>{}")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(1000)
        shots=[]
        async def shot(n):await pg.wait_for_timeout(700);await pg.screenshot(path=n);shots.append(n)
        await pg.evaluate("go('tme')");await shot('c1.png')
        await pg.evaluate("go('gsel',{k:'fun',pl:[]})");await shot('c2.png')
        await pg.evaluate("V.md='off';V.gid=null;render();document.querySelector('details').open=false");await shot('c3.png')
        await pg.evaluate("go('setup')");await pg.fill('#f','Sharma Family');await pg.fill('#n','Harsh Sharma');await pg.fill('#d','1990-01-01');await pg.evaluate("setup1()");await pg.wait_for_timeout(1500)
        await pg.evaluate("window.scrollTo(0,500)");await shot('c4.png')
        await pg.evaluate("go('chome')");await shot('c5.png')
        await pg.evaluate("V.cg='npat';render()");await pg.fill('#crn','Words');await pg.fill('#dnm','Harsh');await pg.evaluate("cCreate()");await pg.wait_for_timeout(1500);await pg.evaluate("window.scrollTo(0,400)");await shot('c6.png')
        print('cues seen:',await pg.evaluate("[...document.querySelectorAll('.cue')].map(x=>x.textContent)"))
        print('errors',e);await b.close()
        from PIL import Image
        ims=[Image.open(f).resize((390,844)) for f in shots];o=Image.new('RGB',(390*6,844),'white')
        for i,im in enumerate(ims):o.paste(im,(390*i,0))
        o.resize((390*6//2,422)).save('cue_all.png')
asyncio.run(run())
