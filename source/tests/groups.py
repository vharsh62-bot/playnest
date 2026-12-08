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
        h1=lambda pg: pg.evaluate("(document.querySelector('#app h1')||{}).textContent")
        txt=lambda pg: pg.evaluate("$('app').textContent.replace(/\\s+/g,' ')")
        A,ea=await phone()
        await A.evaluate("go('setup')");await A.wait_for_timeout(200)
        await A.evaluate("V.f0=svF();V.gt='office';render()")
        await A.fill('#f','Design Team');await A.fill('#n','Harsh Sharma');await A.fill('#d','1990-01-01')
        for n in ['Priya','Rahul']:
            await A.fill('#pn',n);await A.evaluate("addPP()");await A.wait_for_timeout(100)
        print('name chips:',await A.evaluate("[...document.querySelectorAll('#app .chips .chip.on')].map(x=>x.textContent)"),'| kept organizer name:',await A.evaluate("$('n').value"))
        await A.screenshot(path='/home/claude/pn/tests/create.png',full_page=True)
        await A.evaluate("setup1()");await A.wait_for_timeout(1500);code=await A.evaluate("SY.code")
        st=DB[code]['state'];print('created',code,'| type:',st['fam'].get('type'),'| people:',[(m['name'],bool(m.get('dob'))) for m in st['mem']])
        print('screen after create:',await h1(A))
        order=await A.evaluate("[...document.querySelectorAll('#app h2')].map(x=>x.textContent)");print('section order:',order)
        sh=await A.evaluate("(async()=>{let t;window.PlaynestApp={share:x=>t=x};await shareCode();return t})()");print('share message:\n'+sh)
        # quiz options
        sid=await A.evaluate("DB.sub.filter(s=>s.t==cur().t)[0].id");await A.evaluate(f"quiz('{sid}')");await A.evaluate("V.rules=0;render()");await A.wait_for_timeout(200)
        print('answer choices:',await A.evaluate("[...document.querySelectorAll('#app .opt')].map(x=>x.textContent)"))
        await A.screenshot(path='/home/claude/pn/tests/quiz.png')
        await A.evaluate("ans(1)");await A.wait_for_timeout(1200);print('stored answer:',await A.evaluate("DB.ans[DB.ans.length-1].o"),'->',await A.evaluate("ansTxt(DB.ans[DB.ans.length-1])"))
        # phone B: new person, opens link, taps name
        B,eb=await phone(url=URL+'?join='+code);await B.wait_for_timeout(800)
        print('B link screen:',await h1(B),'| name chips:',await B.evaluate("[...document.querySelectorAll('#app .chip')].map(x=>x.textContent)"))
        await B.screenshot(path='/home/claude/pn/tests/link.png')
        await B.evaluate("V.jn='Priya';render()");await B.fill('#jd','1995-03-03');await B.evaluate("joinGroup(V.jc,$('jn').value,$('jd').value)");await B.wait_for_timeout(1200)
        print('B after join:',await h1(B),'| toast:',await B.evaluate("$('toast').textContent"))
        await B.screenshot(path='/home/claude/pn/tests/joined.png')
        st=DB[code]['state'];print('people now:',[(m['name'],m.get('dob')) for m in st['mem']])
        # phone C: knows who they are -> one tap
        C,ec=await phone(me={'n':'Rahul','d':'1992-02-02'},url=URL+'?join='+code);await C.wait_for_timeout(1500)
        print('C one-tap ->',await h1(C),'| toast:',await C.evaluate("$('toast').textContent"),'| people joined:',len([m for m in DB[code]['state']['mem'] if m.get('dob')]))
        # C opens the link again
        await C.evaluate(f"openLink('{code}')");await C.wait_for_timeout(1200);print('C again ->',await h1(C))
        # completion counts only joined people; Rahul's group page
        await C.evaluate("go('home')");await C.wait_for_timeout(300);print('C sees order:',await C.evaluate("[...document.querySelectorAll('#app h2')].map(x=>x.textContent)"))
        # manage people (organizer)
        await A.evaluate("syncNow()");await A.wait_for_timeout(700);await A.evaluate("go('manage')");await A.wait_for_timeout(200)
        print('manage:',(await txt(A))[:260])
        # switch player list = joined only
        await A.evaluate("go('who')");print('who options:',await A.evaluate("[...document.querySelectorAll('#wn option')].map(x=>x.textContent)"))
        # bad code link
        D,ed=await phone(url=URL+'?join=ZZZZZZZZ');await D.wait_for_timeout(900);print('bad link:',(await txt(D))[:120])
        print('errors',ea,eb,ec,ed);await b.close()
asyncio.run(run())
