import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(me=None,url=URL):
            c=await b.new_context(viewport={'width':390,'height':900});await c.route('**/*supabase.co/**',handler)
            if me: await c.add_init_script(f"localStorage.setItem('pn_me',JSON.stringify({json.dumps(me)}))")
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)))
            await pg.goto(url);await pg.wait_for_timeout(700);return pg,e
        A,ea=await phone();await A.evaluate("go('setup')")
        await A.fill('#f','Design Team');await A.fill('#n','Harsh Sharma');await A.fill('#d','1990-01-01');await A.fill('#pn','Priya');await A.evaluate("addPP()")
        await A.evaluate("setup1()");await A.wait_for_timeout(1500);code=await A.evaluate("SY.code")
        print('game rows:',await A.evaluate("[...document.querySelectorAll('#app .opt')].slice(0,3).map(x=>x.textContent.replace(/\\s+/g,' ').trim())"))
        await A.wait_for_timeout(1200);await A.screenshot(path='/home/claude/pn/tests/playbtn.png')
        B,eb=await phone(me={'n':'Priya','d':'1995-03-03'},url=URL+'?join='+code);await B.wait_for_timeout(1500)
        print('B joined:',await B.evaluate("document.querySelector('#app h1').textContent"))
        # organizer renames
        await A.evaluate("go('rename')");await A.wait_for_timeout(200);await A.fill('#rn','Design Squad');await A.evaluate("V.rn=$('rn').value;V.rt='friends';render()");await A.evaluate("saveRename()");await A.wait_for_timeout(1000)
        print('A after rename:',await A.evaluate("document.querySelector('#app .mu').textContent"),'| toast:',await A.evaluate("$('toast').textContent"))
        print('online name:',DB[code]['state']['fam'])
        # B (not organizer) cannot rename, sees new name after sync
        await B.evaluate("go('home')");await B.evaluate("syncNow()");await B.wait_for_timeout(800);await B.evaluate("render()")
        print('B sees:',await B.evaluate("document.querySelector('#app .mu').textContent"),'| B edit link:', 'Edit' in await B.evaluate("document.querySelector('#app .mu').textContent"))
        await B.evaluate("go('rename')");print('B rename screen:',(await B.evaluate("$('app').textContent"))[:70])
        await B.evaluate("openTT()");await B.wait_for_timeout(900);print('B group list:',await B.evaluate("[...document.querySelectorAll('#app .btn.l b')].map(x=>x.textContent)"))
        # play button starts the game
        await A.evaluate("go('home')");await A.wait_for_timeout(200);await A.click("#app .opt button");await A.wait_for_timeout(300);print('play button ->',(await A.evaluate("$('app').textContent"))[:60])
        print('errors',ea,eb);await b.close()
asyncio.run(run())
