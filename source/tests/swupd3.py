import asyncio
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context();await c.route('**/*supabase.co/**',lambda r:r.abort());pg=await c.new_page()
        logs=[];pg.on('console',lambda m:logs.append(m.text))
        await pg.goto('http://localhost:8790/');await pg.wait_for_timeout(2500);await pg.reload();await pg.wait_for_timeout(1500)
        s=open('/home/claude/swtest/index.html').read().replace('</body>','<script>window.__mark="NEWER"</script></body>',1);open('/home/claude/swtest/index.html','w').write(s)
        t=open('/home/claude/swtest/sw.js').read().replace('playnest-v18','playnest-v19');open('/home/claude/swtest/sw.js','w').write(t)
        await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update())")
        for i in range(8):
            await pg.wait_for_timeout(1000)
            st=await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>[r.installing&&r.installing.state,r.waiting&&r.waiting.state,r.active&&r.active.state,window.__mark||'old'])")
            print(i,st)
        await b.close()
asyncio.run(run())
