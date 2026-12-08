import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
PAGES=[]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(url=URL,name=None,av='🐼'):
            c=await b.new_context(viewport={'width':390,'height':900});await c.route('**/*supabase.co/**',handler)
            async def send(src,m):
                for pg in PAGES:
                    if pg is not src['page']:
                        try: await pg.evaluate("m=>window.__rtRecv&&window.__rtRecv(m)",m)
                        except Exception: pass
            await c.expose_binding('__rtSend',send)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));PAGES.append(pg)
            await pg.goto(url);await pg.wait_for_timeout(900)
            if name:
                await pg.fill('#dnm',name);await pg.evaluate(f"V.dav='{av}';cJoin()");await pg.wait_for_timeout(700)
            return pg,e
        top=lambda pg: pg.evaluate("(document.getElementById('ch-top')||{}).textContent||''")
        # ---------- Raja Mantri Chor Sipahi ----------
        H,eh=await phone();await H.evaluate("go('chome');V.cg='rmcs';render()");await H.fill('#crn','Cousins Night');await H.fill('#dnm','Harsh');await H.evaluate("V.dav='👑';cCreate()");await H.wait_for_timeout(1500)
        code=await H.evaluate("CG.code");print('RMCS room',code,'| type online:',DB[code]['state']['room']['g'])
        P=[]
        for n in ['Priya','Rahul','Anita']:
            P.append((await phone(URL+'?chit='+code,n))[0])
        print('seats:',await H.evaluate("CG.st.seats.map(p=>CG.st.pl[p].n)"),'| top:',await top(H))
        X,ex=await phone(URL+'?chit='+code,'Extra Eve')
        print('5th person sees:',(await X.evaluate("$('app').textContent"))[:120])
        await H.screenshot(path='/home/claude/pn/tests/rm_lobby.png',full_page=True)
        pages={'Harsh':H,'Priya':P[0],'Rahul':P[1],'Anita':P[2]}
        await H.fill('#crr','2');await H.evaluate("rmDeal()");await H.wait_for_timeout(500)
        roles={}
        for n,pg in pages.items(): roles[n]=await pg.evaluate("CG.my")
        print('round 1 roles (each phone sees only its own):',roles,'| roles leaked to non-hosts:',[await pg.evaluate("!!(CG.st.roles)") for n,pg in pages.items() if n!='Harsh'])
        await P[0].evaluate("CG.dr[CG.st.rd]=1;render()");await P[0].wait_for_timeout(200);await P[0].screenshot(path='/home/claude/pn/tests/rm_chit.png')
        await H.wait_for_timeout(4500);print('guess phase top:',(await top(P[1])).replace('\n',' '))
        mantri=[n for n,r in roles.items() if r=='mantri'][0];chor=[n for n,r in roles.items() if r=='chor'][0]
        mp=pages[mantri];await mp.screenshot(path='/home/claude/pn/tests/rm_guess.png')
        cpid=await H.evaluate(f"CG.st.seats.find(p=>CG.st.pl[p].n=='{chor}')")
        await mp.evaluate(f"cDoGuess('{cpid}')");await H.wait_for_timeout(600)
        print('result:',(await top(P[2])),'| scores:',await H.evaluate("CG.st.seats.map(p=>CG.st.pl[p].n+':'+CG.st.pl[p].s)"))
        await H.evaluate("rmDeal()");await H.wait_for_timeout(4800)
        roles={n:await pg.evaluate("CG.my") for n,pg in pages.items()};mantri=[n for n,r in roles.items() if r=='mantri'][0];sip=[n for n,r in roles.items() if r=='sipahi'][0]
        spid=await H.evaluate(f"CG.st.seats.find(p=>CG.st.pl[p].n=='{sip}')");await pages[mantri].evaluate(f"cDoGuess('{spid}')");await H.wait_for_timeout(600)
        print('round 2 wrong guess:',await top(P[0]),'| final:',await H.evaluate("CG.st.seats.map(p=>CG.st.pl[p].n+':'+CG.st.pl[p].s)"),'| phase',await H.evaluate("CG.st.phase"))
        await P[1].screenshot(path='/home/claude/pn/tests/rm_over.png',full_page=True)
        # ---------- Name Place Animal Thing ----------
        for pg in list(PAGES): await pg.context.close()
        PAGES.clear()
        H2,e5=await phone();await H2.evaluate("go('chome');V.cg='npat';render()");await H2.fill('#crn','Word Race');await H2.fill('#dnm','Harsh');await H2.evaluate("V.dav='👑';cCreate()");await H2.wait_for_timeout(1500)
        c2=await H2.evaluate("CG.code")
        Q=[(await phone(URL+'?chit='+c2,n,'🦊'))[0] for n in ['Priya','Rahul','Anita','Vikram','Meera']]
        print('NPAT players:',len(await H2.evaluate("Object.keys(CG.st.pl)")))
        await Q[2].evaluate("cDoFlip()");await H2.wait_for_timeout(700)
        L=await H2.evaluate("CG.st.letter");print('letter flipped by',await H2.evaluate("CG.st.flipBy"),'->',L,'| everyone sees:',set([await q.evaluate("CG.st.letter") for q in Q]))
        await Q[0].screenshot(path='/home/claude/pn/tests/np_play.png',full_page=True)
        A={'Harsh':[L+'arun',L+'elhi',L+'og',L+'able'],'Priya':[L+'arun',L+'unjab',L+'eer',L+'ottle'],'Rahul':['xyz',L+'unjab','',L+'ottle'],'Anita':[L+'eena',L+'ondon',L+'ion',L+'amp']}
        allp={'Harsh':H2,'Priya':Q[0],'Rahul':Q[1],'Anita':Q[2]}
        for n,pg in allp.items():
            for i,w in enumerate(A[n]): await pg.fill(f'#np{i}',w)
            await pg.evaluate("cDoSub()");await pg.wait_for_timeout(250)
        print('status board:',(await Q[3].evaluate("document.getElementById('ch-st').textContent")).replace('✍️',' ✍️'))
        await Q[3].screenshot(path='/home/claude/pn/tests/np_status.png',full_page=True)
        # Vikram types but doesn't press submit -> auto-submit at 30s; Meera writes nothing
        await Q[3].fill('#np0',L+'ikram')
        await H2.evaluate("CG.st.t0-=29000;cBroadcast(0)");await H2.wait_for_timeout(200)
        await H2.wait_for_timeout(4500)
        print('NPAT phase:',await H2.evaluate("CG.st.phase"),'| subs:',await H2.evaluate("Object.keys(CG.st.subs).map(p=>CG.st.pl[p].n)"))
        print('round points:',await H2.evaluate("Object.entries(CG.st.res).map(([p,r])=>CG.st.pl[p].n+':'+r.pts.join('/')+'='+r.tot)"))
        await Q[0].wait_for_timeout(500);await Q[0].screenshot(path='/home/claude/pn/tests/np_res.png',full_page=True)
        await Q[4].evaluate("cDoFlip()");await H2.wait_for_timeout(600);print('next flip by',await H2.evaluate("CG.st.flipBy"),'letter',await H2.evaluate("CG.st.letter"),'(different:',await H2.evaluate("CG.st.letter")!=L,')')
        print('errors',eh,ex,e5);await b.close()
asyncio.run(run())
