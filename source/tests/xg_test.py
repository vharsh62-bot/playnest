# plays Sar Pe Naam, Dedh Shaana and Filmy Shaana, then opens every other game
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':780},has_touch=True); g=c.new_page()
    er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
    g.goto(Path(__file__).resolve().parents[2].joinpath('index.html').as_uri()); g.wait_for_timeout(700); n=0
    def shot():
        global n; n+=1
    g.evaluate("gTap('sar')"); g.wait_for_timeout(300); shot()
    g.click('text=Open Sar Pe Naam'); g.wait_for_timeout(300); shot()
    opts=lambda:g.eval_on_selector_all('#mult button','b=>b.map(x=>+x.textContent)')
    assert opts()==[3,6,9]; g.click('#more'); assert opts()==[4,8,12]; g.click('#less'); g.click('#mult2')
    g.click('#start'); assert 'of 6' in g.inner_text('#plate'); g.click('[data-d=film]'); g.click('#begin'); g.wait_for_timeout(3000)
    tilt=lambda b_,y:g.evaluate(f"dispatchEvent(new DeviceOrientationEvent('deviceorientation',{{beta:{b_},gamma:{y},alpha:0}}))")
    tilt(0,90); shot(); tilt(180,0); g.wait_for_timeout(700); tilt(180,0); g.wait_for_timeout(100); tilt(0,88); tilt(0,5); g.wait_for_timeout(700)
    g.click('#yes'); g.wait_for_timeout(700); print('awake',g.evaluate('awkNeed()'))
    print('tally',g.inner_text('#tally')); g.click('#pause'); g.click('#stop'); print(g.inner_text('#list').replace('\n',' | ')); g.click('#next')
    g.evaluate('render()'); print('kept', g.locator('#who').inner_text())
    g.click('#xgo .back'); g.wait_for_timeout(300); print('closed',g.evaluate("!document.getElementById('xgo')"))
    for k,nm in (('dedh','Dedh Shaana'),('filmy','Filmy Shaana')):
        g.evaluate(f"gTap('{k}')"); g.click(f'text=Open {nm}'); g.wait_for_timeout(300); shot()
        g.click('[data-a=start]'); g.click('[data-a=roll]'); g.click('[data-a=clue]'); g.click('[data-a=peek]'); shot(); g.click('[data-a=yes] >> nth=0')
        for i in range(200):
            if g.locator('text=Play again').count(): break
            if g.locator('[data-a=fy]').is_visible() if g.locator('[data-a=fy]').count() else False: g.click('[data-a=fy]')
            elif g.locator('[data-a=yes]').count(): g.locator('[data-a=yes]:enabled').first.click()
            else: g.click('[data-a=roll]')
        print(g.inner_text('#panel h2')); g.click('#xgo .back'); g.wait_for_timeout(200)
    g.evaluate("go('xg',{xk:'sar'})"); g.wait_for_timeout(200); print('resumed',g.locator('#who').is_visible(), g.inner_text('#p0'))
    g.evaluate("go('land')")
    for s in ["go('chr',{chmode:'act'})","go('gsel',{k:'fun',pl:[]})","go('gsel',{k:'party',pl:[]})","go('dhome')","go('chome')","openTT()","go('land')"]:
        g.evaluate(s); g.wait_for_timeout(150); print(s,len(g.inner_text('#app')))
    g.evaluate("go('xg',{xk:'dedh'})"); g.wait_for_timeout(200)
    assert g.evaluate("(function(){var b=document.querySelector('#app .back');if(b){b.click();return 1}return 0})()")==1; g.wait_for_timeout(100); assert g.evaluate("V.s=='land'&&!XG")  # Android Back
    print('w',g.evaluate('document.documentElement.scrollWidth'),'errors',er)
assert not er
