import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
PAGES=[]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(url=URL,name='?'):
            c=await b.new_context(viewport={'width':390,'height':900});await c.route('**/*supabase.co/**',handler)
            async def send(src,m):
                for pg in PAGES:
                    if pg is not src['page']:
                        try: await pg.evaluate("m=>window.__rtRecv&&window.__rtRecv(m)",m)
                        except Exception as ex: pass
            await c.expose_binding('__rtSend',send)
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));PAGES.append(pg)
            await pg.goto(url);await pg.wait_for_timeout(700)
            await pg.evaluate("DT.pick=2500;DT.draw=9000;DT.hint=2000;DT.reveal=1500")
            return pg,e
        T=lambda pg: pg.evaluate("(document.getElementById('dg-top')||{}).textContent||''")
        st=lambda pg: pg.evaluate("DG&&{ph:DG.st.phase,dr:DG.st.dr&&DG.st.pl[DG.st.dr]&&DG.st.pl[DG.st.dr].n,word:DG.st.word,sc:Object.values(DG.st.pl).map(x=>x.n+':'+x.s).join(' '),strokes:DG.strokes.length}")
        H,eh=await phone()
        await H.evaluate("go('dhome')");await H.fill('#drn','Friday Fun');await H.fill('#dnm','Harsh');await H.evaluate("V.dav='👑';dCreate()");await H.wait_for_timeout(1500)
        code=await H.evaluate("DG&&DG.code");print('room',code,'| online doc:',list(DB[code]['state'].keys()),'| host:',await H.evaluate("DG.host"),'| words db saved:',len(DB.get('PNDRAWWQ',{}).get('state',{}).get('cats',[])))
        P2,e2=await phone(URL+'?draw='+code);await P2.wait_for_timeout(1000)
        print('P2 sees join form:',await P2.evaluate("!!$('dnm')"),'| host controls on P2:',await P2.evaluate("$('app').textContent.includes('Start game')"))
        await P2.fill('#dnm','Priya');await P2.evaluate("V.dav='🐼';dJoin()");await P2.wait_for_timeout(800)
        P3,e3=await phone(URL+'?draw='+code);await P3.wait_for_timeout(1000);await P3.fill('#dnm','Rahul');await P3.evaluate("V.dav='🦊';dJoin()");await P3.wait_for_timeout(1200)
        print('host players:',await H.evaluate("Object.values(DG.st.pl).map(x=>x.av+x.n)"))
        await H.screenshot(path='/home/claude/pn/tests/d_lobby.png',full_page=True)
        await H.fill('#dmx','30');await H.evaluate("dStart()");await H.wait_for_timeout(600)
        print('after start host:',await st(H),'| P2 top:',(await T(P2))[:60])
        # whoever draws picks
        pages={'Harsh':H,'Priya':P2,'Rahul':P3}
        for turn in range(3):
            s=await st(H);dr=pages[s['dr']];print(f'turn {turn+1}: drawer',s['dr'],'| choices on drawer:',await dr.evaluate("DG.st.ch"))
            await dr.evaluate("dDoPick(0)");await dr.wait_for_timeout(500)
            w=await H.evaluate("DG.st.word");print('   word',w,'| guesser view:',(await T(pages[[n for n in pages if n!=s['dr']][0]]))[:90].replace('\n',' '))
            # draw a line on the drawer's canvas
            box=await dr.evaluate("(()=>{const r=$('dgc').getBoundingClientRect();return[r.left,r.top,r.width,r.height]})()")
            await dr.mouse.move(box[0]+40,box[1]+40);await dr.mouse.down();
            for k in range(10): await dr.mouse.move(box[0]+40+k*20,box[1]+40+k*12)
            await dr.mouse.up();await dr.wait_for_timeout(500)
            others=[n for n in pages if n!=s['dr']]
            print('   strokes seen by others:',[await pages[n].evaluate("DG.strokes.length") for n in others])
            if turn==0:
                await dr.wait_for_timeout(2100);await dr.evaluate("dDoHint()");await dr.wait_for_timeout(400);print('   hint ->',(await T(pages[others[0]])).replace('\n',' ')[:90])
            g0=pages[others[0]];await g0.fill('#dgi','wronganswer');await g0.evaluate("dDoGuess()");await g0.wait_for_timeout(300)
            await g0.fill('#dgi',w);await g0.evaluate("dDoGuess()");await g0.wait_for_timeout(300)
            if turn==1:
                P4,e4=await phone(URL+'?draw='+code);await P4.wait_for_timeout(900);await P4.fill('#dnm','Late Leo');await P4.evaluate("V.dav='🐸';dJoin()");await P4.wait_for_timeout(900)
                print('   late joiner sees strokes:',await P4.evaluate("DG.strokes.length"),'| score list on host:',(await st(H))['sc'])
            g1=pages[others[1]];
            if await g1.evaluate("!!$('dgi')"):
                await g1.fill('#dgi',w.lower());await g1.evaluate("dDoGuess()")
            await H.wait_for_timeout(900)
            print('   chat on host:',await H.evaluate("DG.chat.slice(-4).map(m=>(m.n?m.n+': ':'')+m.t)"))
            print('   scores:',(await st(H))['sc'],'| phase',(await st(H))['ph'])
            if turn==0: await g0.screenshot(path='/home/claude/pn/tests/d_guess.png');await dr.screenshot(path='/home/claude/pn/tests/d_draw.png')
            for _ in range(20):
                if (await st(H))['ph']=='pick' or (await st(H))['ph']=='over': break
                await H.wait_for_timeout(500)
        print('state:',await st(H))
        # stop & clear
        await H.evaluate("dStopClear()");await H.wait_for_timeout(600)
        print('after stop: host',(await st(H)),'| P2 toast:',await P2.evaluate("$('toast').textContent"),'| P2 phase',await P2.evaluate("DG.st.phase"))
        print('errors',eh,e2,e3);await b.close()
asyncio.run(run())
