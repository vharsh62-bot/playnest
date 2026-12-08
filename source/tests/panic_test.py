import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html';PAGES=[]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(url=URL,name=None):
            c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler)
            async def send(src,m):
                for pg in PAGES:
                    if pg is not src['page']:
                        try: await pg.evaluate("m=>window.__rtRecv&&window.__rtRecv(m)",m)
                        except Exception: pass
            await c.expose_binding('__rtSend',send)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));PAGES.append(pg);await pg.goto(url);await pg.wait_for_timeout(900)
            if name:await pg.fill('#dnm',name);await pg.evaluate("cJoin()");await pg.wait_for_timeout(700)
            return pg,e
        H,eh=await phone();await H.evaluate("go('chome');V.cg='npat';render()");await H.fill('#crn','Panic Room');await H.fill('#dnm','Harsh')
        await H.evaluate("npTog('Thing','create');npTog('Actor','create');npTog('Dish','create')");await H.fill('#npc','cricketer');await H.evaluate("npAdd('create')");await H.wait_for_timeout(300)
        await H.screenshot(path='pn_create.png',full_page=True)
        print('picked before creating:',await H.evaluate("V.npf"))
        await H.evaluate("npTog('Name','create');npTog('Place','create');npTog('Animal','create');npTog('Actor','create');npTog('Dish','create')");print('try removing all but one ->',await H.evaluate("V.npf"))
        await H.evaluate("npTog('Cricketer','create')");print('removing the last one blocked ->',await H.evaluate("V.npf"))
        await H.evaluate("V.npf=['Name','Place','Animal','Actor','Dish','Cricketer']");await H.evaluate("cCreate()");await H.wait_for_timeout(1800)
        code=await H.evaluate("CG.code");print('room categories:',await H.evaluate("CG.st.f"),'| saved:',DB[code]['state']['S'].get('f'))
        A,_=await phone(URL+'?chit='+code,'Priya');B,_=await phone(URL+'?chit='+code,'Rahul')
        print('guest sees categories:',await A.evaluate("npF(CG.st)"))
        await A.evaluate("cDoFlip()");await H.wait_for_timeout(600);L=await H.evaluate("CG.st.letter")
        print('letter',L,'| round time',await H.evaluate("npT(CG.st)/1000"),'s | boxes on guest phone:',await A.evaluate("document.querySelectorAll('[id^=np]').length"))
        await A.screenshot(path='pn_play.png',full_page=True)
        ans={H:[L+'arun',L+'elhi',L+'og',L+'harukh',L+'osa',L+'honi'],A:[L+'arun',L+'ubai',L+'eer','',L+'osaa',L+'ravid'],B:['x',L+'ubai','',L+'eepika','','']}
        for pg,a in ans.items():
            for i,w in enumerate(a):await pg.fill(f'#np{i}',w)
            await pg.evaluate("cDoSub()");await pg.wait_for_timeout(250)
        await H.wait_for_timeout(1500)
        print('scores:',await H.evaluate("Object.entries(CG.st.res).map(([p,r])=>CG.st.pl[p].n+':'+r.pts.join('/')+'='+r.tot)"))
        await A.wait_for_timeout(400);await A.screenshot(path='pn_res.png',full_page=True)
        await H.evaluate("npTog('Song','room')");await A.wait_for_timeout(500);print('host adds Song between rounds -> guest sees:',await A.evaluate("npF(CG.st)"))
        print('errors',eh);await b.close()
asyncio.run(run())
