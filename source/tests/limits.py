import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':1300});await c.route('**/*supabase.co/**',handler)
        A=await c.new_page();e=[];A.on('pageerror',lambda x:e.append(str(x)));await A.goto(URL);await A.wait_for_timeout(600)
        codes=[]
        for gname,gt in [('Sharma Family','family'),('Design Team','office'),('School Buddies','friends'),('Class of 2015','college'),('Book Club','other')]:
            await A.evaluate("go('setup')");await A.evaluate(f"V.gt='{gt}';render()")
            await A.fill('#f',gname);await A.fill('#n','Harsh Sharma');await A.fill('#d','1990-01-01');await A.evaluate("setup1()");await A.wait_for_timeout(1300);codes.append(await A.evaluate("SY.code"))
        # add a 3rd/4th game to Food for the sub-category test
        await A.evaluate("""(()=>{const t=cur().t;['Street Food','Sweets','Cooking Disasters'].forEach(n=>{const sid=uid();DB.sub.push({id:sid,t:t,n:n});for(let i=0;i<3;i++)DB.qs.push({id:uid(),s:sid,q:n+' question '+i+'?',o:DEF,p:10})});save()})()""");await A.wait_for_timeout(800)
        await A.evaluate("ALLF.t=0;go('land')");await A.wait_for_timeout(1800)
        print('groups shown:',await A.evaluate("[...document.querySelectorAll('#app .sbb .btn.l b')].map(x=>x.textContent)"),'| more:',await A.evaluate("[...document.querySelectorAll('#app .sbb .back')].map(x=>x.textContent)"))
        await A.screenshot(path='/home/claude/pn/tests/land_groups.png',clip={'x':0,'y':0,'width':390,'height':900})
        await A.evaluate("V.gall=1;render()");await A.wait_for_timeout(200);print('after More:',await A.evaluate("[...document.querySelectorAll('#app .sbb .btn.l b')].map(x=>x.textContent)"))
        await A.evaluate("document.querySelector('#app details.sbd').open=true");await A.wait_for_timeout(100)
        print('lifetime groups shown:',await A.evaluate("[...document.querySelectorAll('#app details.sbd .sbt')].length"),'| button:',await A.evaluate("[...document.querySelectorAll('#app details.sbd .back')].map(x=>x.textContent)"))
        # open a group: categories rows + games
        await A.evaluate(f"pickFam('{codes[0]}')");await A.wait_for_timeout(900)
        vis=await A.evaluate("(()=>{const b=document.querySelector('#app .chips.fill');const v=[...b.children].filter(x=>x.style.display!='none');const tops=new Set(v.map(x=>x.offsetTop));return{visible:v.length,total:b.children.length,rows:tops.size,on_visible:v.some(x=>x.classList.contains('on'))}})()")
        print('categories:',vis,'| button:',await A.evaluate("document.querySelector('#app .rowmore').textContent"))
        print('games shown:',await A.evaluate("[...document.querySelectorAll('#app .opt')].map(x=>x.firstElementChild.firstChild.textContent)"),'| more games:',await A.evaluate("[...document.querySelectorAll('#app > .back')].map(x=>x.textContent).filter(t=>/game/.test(t))"))
        await A.wait_for_timeout(1200);await A.screenshot(path='/home/claude/pn/tests/home_limits.png')
        await A.evaluate("V.catx=1;V.subx=1;render()");await A.wait_for_timeout(200)
        vis=await A.evaluate("(()=>{const b=document.querySelector('#app .chips.fill');return [...b.children].filter(x=>x.style.display!='none').length})()")
        print('expanded: categories',vis,'| games',await A.evaluate("document.querySelectorAll('#app .opt').length"),'| buttons',await A.evaluate("[document.querySelector('#app .rowmore').textContent,...[...document.querySelectorAll('#app > .back')].map(x=>x.textContent).filter(t=>/game/.test(t))]"))
        # pick a category that was hidden: it must stay visible after collapsing
        hidden=await A.evaluate("(()=>{V.catx=0;render();const b=document.querySelector('#app .chips.fill');const h=[...b.children].find(x=>x.style.display=='none');return h?h.textContent:null})()")
        await A.evaluate("V.catx=1;render()");await A.evaluate(f"[...document.querySelectorAll('#app .chips.fill .chip')].find(x=>x.textContent=={json.dumps(hidden)}).click()");await A.evaluate("V.catx=0;render()");await A.wait_for_timeout(100)
        print('picked hidden category',hidden,'-> still visible when collapsed:',await A.evaluate("document.querySelector('#app .chips.fill .chip.on').style.display!='none'"),await A.evaluate("document.querySelector('#app .chips.fill .chip.on').textContent"))
        print('errors',e);await b.close()
asyncio.run(run())
