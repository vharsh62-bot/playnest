import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(url=URL):
            c=await b.new_context(viewport={'width':390,'height':1100});await c.route('**/*supabase.co/**',handler)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto(url);await pg.wait_for_timeout(800);return pg,e
        T=lambda pg: pg.evaluate("$('toast').textContent")
        A,ea=await phone()
        # two groups by different people
        for g,n in [('Design Team','Harsh Sharma'),('Book Club','Anita Rao')]:
            await A.evaluate("go('setup')");await A.fill('#f',g);await A.fill('#n',n);await A.fill('#d','1990-01-01');await A.evaluate("setup1()");await A.wait_for_timeout(1400)
        codes=[x['c'] for x in DB['PNGRPDQQ']['state']['g']];print('directory:',[(x['n'],x['o']) for x in DB['PNGRPDQQ']['state']['g']])
        # login admin/admin
        await A.evaluate("go('alog')");await A.fill('#au','admin');await A.fill('#ap','admin');await A.evaluate("alogin()");await A.wait_for_timeout(300)
        print('admin login:',await A.evaluate("V.s"),await A.evaluate("ADM"))
        # Fun on Run games
        await A.evaluate("V.at='fun';render()");await A.wait_for_timeout(200)
        await A.fill('#gne','🏏');await A.fill('#gnn','Guess the Cricketer');await A.evaluate("addGC('fun')");await A.wait_for_timeout(900)
        await A.fill('#cq','Who scored 100 international centuries?');await A.fill('#ca','Sachin Tendulkar');await A.evaluate("addCu(true)");await A.wait_for_timeout(900)
        await A.evaluate("V.ge='song';render()");await A.fill('#gen','Song Guess');await A.evaluate("saveGC('fun','song')");await A.wait_for_timeout(900)
        await A.evaluate("delGC('fun','actor')");await A.wait_for_timeout(900)
        print('admin fun games:',await A.evaluate("GL('fun').map(x=>x[2]+' '+x[1])"))
        await A.screenshot(path='/home/claude/pn/tests/admfun.png',clip={'x':0,'y':0,'width':390,'height':760})
        # Party: add + delete custom
        await A.evaluate("V.at='party';render()");await A.fill('#gne','🎭');await A.fill('#gnn','Charades');await A.evaluate("addGC('party')");await A.wait_for_timeout(900)
        cid=await A.evaluate("GL('party').find(x=>x[1]=='Charades')[0]");await A.evaluate(f"delGC('party','{cid}')");await A.wait_for_timeout(900)
        print('party games:',await A.evaluate("GL('party').map(x=>x[1])"))
        cat=DB['PNCATQQQ']['state']['adm'];print('online catalog: gc',[x['n'] for x in cat.get('gc',[])],'gr',cat.get('gr'),'gx',cat.get('gx'))
        # another phone sees it
        B,eb=await phone();await B.evaluate("go('gsel',{k:'fun',pl:[]})");await B.evaluate("goOnline()");await B.wait_for_timeout(1000)
        print('B fun games:',await B.evaluate("[...document.querySelectorAll('#app .chips')][0]?[...document.querySelectorAll('#app .chips')[0].children].map(x=>x.textContent):[]"))
        gid=await B.evaluate("GL('fun').find(x=>x[1]=='Guess the Cricketer')[0]")
        await B.evaluate(f"V.gid='{gid}';V.ind='Bollywood';render()");await B.wait_for_timeout(100);await B.evaluate("startGame()");await B.wait_for_timeout(300)
        print('B plays custom game:',(await B.evaluate("$('app').textContent"))[:110])
        # restore actor
        await A.evaluate("V.at='fun';render()");await A.evaluate("undelGC('actor')");await A.wait_for_timeout(900);print('restored:',await A.evaluate("GL('fun').map(x=>x[1])"))
        # groups list + delete
        await A.evaluate("V.at='tt';V.dir=null;render()");await A.wait_for_timeout(900)
        print('admin groups:',await A.evaluate("[...document.querySelectorAll('#app .card .sbr b')].map(x=>x.textContent)"))
        await A.screenshot(path='/home/claude/pn/tests/admtt.png',clip={'x':0,'y':0,'width':390,'height':760})
        c0=codes[0];await A.evaluate(f"admDelGroup('{c0}')");await A.wait_for_timeout(1500)
        print('after delete: group online',DB[c0]['state'],'| directory',[x['n'] for x in DB['PNGRPDQQ']['state']['g']],'| list',await A.evaluate("[...document.querySelectorAll('#app .card .sbr b')].map(x=>x.textContent)"))
        print('errors',ea,eb);await b.close()
asyncio.run(run())
