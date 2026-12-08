import asyncio,re
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context();await c.route('**/*supabase.co/**',lambda r:r.abort());pg=await c.new_page()
        await pg.goto('http://localhost:8790/');await pg.wait_for_timeout(2500)
        print('first visit, controlled:',await pg.evaluate("!!navigator.serviceWorker.controller"),'| marker:',await pg.evaluate("window.__mark||'old'"))
        # publish a "new version"
        s=open('/home/claude/swtest/index.html').read().replace('</body>','<script>window.__mark="NEW"</script></body>',1);open('/home/claude/swtest/index.html','w').write(s)
        t=open('/home/claude/swtest/sw.js').read().replace('playnest-v17','playnest-v18');open('/home/claude/swtest/sw.js','w').write(t)
        # user reopens the app (visibility change) -> update found -> auto reload
        await pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))");await pg.wait_for_timeout(3000)
        print('after reopening, marker:',await pg.evaluate("window.__mark||'old'"))
        await c.set_offline(True);await pg.reload();await pg.wait_for_timeout(1500);print('offline still opens:',await pg.evaluate("!!document.querySelector('#app .tile')"),await pg.evaluate("window.__mark||'old'"))
        await b.close()
asyncio.run(run())
