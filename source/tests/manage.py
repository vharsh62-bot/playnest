import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def phone(me=None,url=URL):
            c=await b.new_context(viewport={'width':390,'height':1000});await c.route('**/*supabase.co/**',handler)
            if me: await c.add_init_script(f"localStorage.setItem('pn_me',JSON.stringify({json.dumps(me)}))")
            pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto(url);await pg.wait_for_timeout(700);return pg,e
        h1=lambda pg: pg.evaluate("(document.querySelector('#app h1')||{}).textContent")
        T=lambda pg: pg.evaluate("$('toast').textContent")
        A,ea=await phone();await A.evaluate("go('setup')")
        await A.fill('#f','Design Team');await A.fill('#n','Harsh Sharma');await A.fill('#d','1990-01-01');await A.fill('#pn','Priya');await A.evaluate("addPP()")
        await A.evaluate("setup1()");await A.wait_for_timeout(1500);code=await A.evaluate("SY.code")
        B,eb=await phone(me={'n':'Priya','d':'1995-03-03'},url=URL+'?join='+code);await B.wait_for_timeout(1500)
        # landing gear
        await A.evaluate("ALLF.t=0;go('land')");await A.wait_for_timeout(1500)
        print('A gear on own group:',await A.evaluate("!!document.querySelector('#app [aria-label^=Manage]')"),'| B gear:',(await B.evaluate("ALLF.t=0;go('land')")) or await B.wait_for_timeout(1500) or await B.evaluate("!!document.querySelector('#app [aria-label^=Manage]')"))
        await A.evaluate(f"manageGrp('{code}')");await A.wait_for_timeout(600);print('gear ->',await h1(A),'|',await A.evaluate("[...document.querySelectorAll('#app .opt b')].map(x=>x.textContent)"))
        await A.wait_for_timeout(1000);await A.screenshot(path='/home/claude/pn/tests/gman.png')
        # people: add + rename unjoined; joined has no edit
        await A.evaluate("go('manage')");await A.fill('#mn','Rahul');await A.evaluate("addM()");await A.wait_for_timeout(300)
        rid=await A.evaluate("DB.mem.find(x=>x.name=='Rahul').id");await A.evaluate(f"V.pe='{rid}';render()");await A.fill('#pe','Rahul Kumar');await A.evaluate(f"savePe('{rid}')")
        print('people:',await A.evaluate("DB.mem.map(x=>x.name+(x.dob?' (joined)':''))"),'| edit buttons:',await A.evaluate("[...document.querySelectorAll('#app .card.row')].map(r=>r.querySelector('b').textContent+':'+(r.textContent.includes('✏️')?'edit':'-'))"))
        # questions
        await A.evaluate("go('qman')");await A.wait_for_timeout(200)
        qs=await A.evaluate("DB.qs.filter(q=>q.s==V.qs2).map(q=>q.id)");sid=await A.evaluate("V.qs2")
        await A.evaluate(f"V.qe='{qs[0]}';render()");await A.fill('#qe','Who is the office coffee champion?');await A.evaluate(f"saveQ('{qs[0]}')")
        await A.evaluate(f"cfm('dq{qs[1]}',()=>delQ('{qs[1]}'))");await A.evaluate(f"cfm('dq{qs[1]}',()=>delQ('{qs[1]}'))")
        await A.fill('#qn','Who replies to email at midnight?');await A.evaluate("addQ()")
        await A.wait_for_timeout(200);await A.screenshot(path='/home/claude/pn/tests/qman.png',full_page=True)
        await A.fill('#tn','Work Life');await A.fill('#te','💼');await A.fill('#tsn','Meeting Moments');await A.evaluate("addTop()");await A.fill('#qn','Who always says you are on mute?');await A.evaluate("addQ()")
        await A.evaluate("go('home')");await A.wait_for_timeout(300);await A.evaluate("ensureMore();ensureMonths();render()");await A.wait_for_timeout(1500)
        st=DB[code]['state'];sq=[q['q'] for q in st['qs'] if q['s']==sid]
        print('online questions in game:',sq)
        print('deleted stays deleted:',qs[1] not in [q['id'] for q in st['qs']],'| xq:',st['fam'].get('xq'))
        print('new category challenge:',[c['n'] for c in st['chs'] if 'Work Life' in c['n']][:1],'| has Work Life topic:',any(t['n']=='Work Life' for t in st['top']))
        await B.evaluate("go('home')");await B.evaluate("syncNow()");await B.wait_for_timeout(900)
        print('B sees edit:',await B.evaluate("DB.qs.some(q=>q.q=='Who is the office coffee champion?')"),'| B sees new name option:',await B.evaluate("DB.mem.map(x=>x.name)"))
        # delete group
        await A.evaluate("go('gdel')");await A.fill('#dn','wrong');await A.evaluate("delGroup()");await A.wait_for_timeout(300);print('wrong name:',await T(A))
        await A.fill('#dn','design team');await A.evaluate("delGroup()");await A.wait_for_timeout(1500)
        print('deleted ->',await A.evaluate("V.s"),'|',await T(A),'| online state:',DB[code]['state'])
        pk=await B.evaluate("PK('Priya','1995-03-03')");print('Priya group list online:',[f['n'] for f in DB.get(pk,{}).get('state',{}).get('fams',[])])
        await B.evaluate("syncNow()");await B.wait_for_timeout(900);await B.evaluate("go('home')");await B.wait_for_timeout(300);print('B after delete ->',await h1(B))
        C,ec=await phone(url=URL+'?join='+code);await C.wait_for_timeout(1200);print('old link ->',(await C.evaluate("$('app').textContent"))[:90])
        print('errors',ea,eb,ec);await b.close()
asyncio.run(run())
