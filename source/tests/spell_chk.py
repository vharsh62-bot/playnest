import asyncio,sys
sys.path.insert(0,'/home/claude/pn/tests')
from mock import DB,handler
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.route('**/*supabase.co/**',handler);await c.add_init_script("window.__rtSend=()=>{}")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)));await pg.goto('file:///home/claude/pn/playnest.html');await pg.wait_for_timeout(800)
        await pg.evaluate("go('dhome')");await pg.fill('#drn','Fun');await pg.fill('#dnm','Harsh');await pg.evaluate("dCreate()");await pg.wait_for_timeout(1800)
        print('spell check default:',await pg.evaluate("DG.st.sp"))
        r=await pg.evaluate("""(()=>{const S0=DG.st;S0.pl.x={n:'Priya',av:'🐼',s:0};S0.pl.y={n:'Rahul',av:'🦊',s:0};S0.phase='draw';S0.dr=DG.pid;S0.word='Gulab Jamun';S0.gs=[];
          dGuess('x','gulaab jamun');const a=S0.gs.includes('x');S0.sp=0;dGuess('y','gulaab jamun');const b=S0.gs.includes('y');dGuess('y','Gulab Jamun');return [a,b,S0.gs.includes('y')]})()""")
        print('"gulaab jamun" for Gulab Jamun -> spell check ON accepted:',r[0],'| OFF accepted:',r[1],'| OFF exact accepted:',r[2])
        await pg.evaluate("go('chome');V.cg='npat';render()");await pg.fill('#crn','Words');await pg.fill('#dnm','Harsh');await pg.evaluate("cCreate()");await pg.wait_for_timeout(1800)
        r=await pg.evaluate("""(()=>{const S0=CG.st;S0.pl.x={n:'Priya',s:0};S0.pl.y={n:'Rahul',s:0};S0.letter='D';S0.phase='play';S0.t0=Date.now();
          S0.subs={[CG.pid]:{a:['Dev','Delhi','Dog','Drum'],t:1000},x:{a:['Divya','Dehli','Duck','Doll'],t:2000},y:{a:['Deepak','Dubai','Deer','Desk'],t:3000}};npScore();const on=S0.res.x.pts[1];
          S0.sp=0;S0.phase='play';npScore();return [on,S0.res.x.pts[1]]})()""")
        print('NPAT "Dehli" vs "Delhi" place points -> spell check ON:',r[0],'(same answer) | OFF:',r[1],'(different)')
        await pg.screenshot(path='spell_np.png',full_page=True)
        print('errors',e);await b.close()
asyncio.run(run())
