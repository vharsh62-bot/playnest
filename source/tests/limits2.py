import asyncio,json,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
URL='file:///home/claude/pn/playnest.html'
ADD="""(()=>{const t=cur().t;['Street Food','Sweets','Cooking Disasters'].forEach(n=>{const sid=uid();DB.sub.push({id:sid,t:t,n:n});for(let i=0;i<3;i++)DB.qs.push({id:uid(),s:sid,q:n+' question '+i+'?',o:DEF,p:10})});save()})()"""
CAT="""(()=>{const b=document.querySelector('#app .chips.fill');const v=[...b.children].filter(x=>x.style.display!='none');return{visible:v.length,total:b.children.length,rows:new Set(v.map(x=>x.offsetTop)).size,selected_visible:v.some(x=>x.classList.contains('on')),button:document.querySelector('#app .rowmore').style.display=='none'?'(hidden)':document.querySelector('#app .rowmore').textContent}})()"""
GAMES="""({games:[...document.querySelectorAll('#app .opt')].map(x=>x.firstElementChild.firstChild.textContent),button:[...document.querySelectorAll('#app > .back')].map(x=>x.textContent).filter(t=>/More games|Fewer games/.test(t))})"""
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':340,'height':1400});await c.route('**/*supabase.co/**',handler)
        A=await c.new_page();e=[];A.on('pageerror',lambda x:e.append(str(x)));await A.goto(URL);await A.wait_for_timeout(600)
        await A.evaluate("go('setup')");await A.fill('#f','Sharma Family');await A.fill('#n','Harsh Sharma');await A.fill('#d','1990-01-01');await A.evaluate("setup1()");await A.wait_for_timeout(1300)
        await A.evaluate(ADD);await A.wait_for_timeout(800);await A.evaluate("go('home')");await A.wait_for_timeout(400)
        await A.evaluate("""(()=>{const c0=cur();['Weddings','Monsoon Memories','Board Games','Road Trips','Grandparents Tales','Festivals','Cricket Nights','Kitchen Chaos','Wedding Dances','Beach Holidays'].forEach(n=>{const tid=uid(),sid=uid();DB.top.push({id:tid,n:n,e:'⭐'});DB.sub.push({id:sid,t:tid,n:n+' fun'});DB.qs.push({id:uid(),s:sid,q:'Who '+n+'?',o:DEF,p:10});DB.chs.push({id:uid(),t:tid,n:'December: '+n,s:c0.s,e:c0.e})});save()})()""");await A.wait_for_timeout(800);await A.evaluate("go('home')");await A.wait_for_timeout(400)
        print('narrow phone, categories:',await A.evaluate(CAT))
        print('games:',await A.evaluate(GAMES))
        await A.wait_for_timeout(1000);await A.screenshot(path='/home/claude/pn/tests/home_limits.png',clip={'x':0,'y':0,'width':340,'height':900})
        await A.evaluate("V.catx=1;V.subx=1;render()");await A.wait_for_timeout(200)
        print('expanded categories:',await A.evaluate(CAT));print('expanded games:',await A.evaluate(GAMES))
        await A.evaluate("V.catx=0;V.subx=0;render()")
        hidden=await A.evaluate("(()=>{const h=[...document.querySelectorAll('#app .chips.fill .chip')].find(x=>x.style.display=='none');return h?h.textContent:null})()")
        await A.evaluate("V.catx=1;render()");await A.evaluate("t=>[...document.querySelectorAll('#app .chips.fill .chip')].find(x=>x.textContent==t).click()",hidden);await A.evaluate("V.catx=0;render()")
        print('picked hidden',repr(hidden),'-> after collapsing:',await A.evaluate(CAT),'| selected:',await A.evaluate("document.querySelector('#app .chips.fill .chip.on').textContent"))
        print('errors',e);await b.close()
asyncio.run(run())
