s=open('playnest.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
rep('<div class=mu>${E(s.name)} · Round ${s.i+1} of ${s.q.length}</div>','<div class=qhd><span class=qgn>${E(s.name)}</span><span class=qnum>Round ${s.i+1} of ${s.q.length}</span></div>')
rep('<div class=mu>${E(sub.n)} · Question ${V.i+1} of ${V.qs.length}</div>','<div class=qhd><span class=qgn>${E(sub.n)}</span><span class=qnum>Question ${V.i+1} of ${V.qs.length}</span></div>')
rep('<div class=mu>Round ${Math.min(s.i+1,s.q.length)} of ${s.q.length}</div>','<div class=qhd><span class=qnum>Round ${Math.min(s.i+1,s.q.length)} of ${s.q.length}</span></div>')
rep('#app>.btn:nth-of-type(5n+4){background:#f97316}','#app>.btn:nth-of-type(5n+4){background:#c2410c}')
rep('st=all?`<b style="color:#16a34a">✅ Completed</b>`:played?`<b style="color:#f97316">🟠 Ongoing</b>`','st=all?`<b style="color:#15803d">✅ Completed</b>`:played?`<b style="color:#c2410c">🟠 Ongoing</b>`')
rep('--tc:#FF8A00;--tg:linear-gradient(135deg,#FFD23F,#FF8A00)','--tc:#ea580c;--tg:linear-gradient(135deg,#ea580c,#9a3412)')
rep('.sglab{','''#app{position:relative;z-index:21}
.qhd{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:8px 0}.qgn{padding:6px 12px;border-radius:99px;background:var(--card);color:var(--tx);font-weight:900;font-size:14.5px;border:1.5px solid var(--bd);box-shadow:0 2px 6px rgba(0,0,0,.08)}.qnum{padding:6px 12px;border-radius:99px;background:#7c3aed;color:#fff;font-weight:900;font-size:14.5px;box-shadow:0 2px 0 rgba(0,0,0,.18)}
.opt.on .mu{color:#e0f2fe!important}.cuen{background:#b45309!important}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .btn.l:not(.gpk),:root:not([data-theme="light"]) #app>.btn.l:not(.gpk){color:#ddd6fe!important}:root:not([data-theme="light"]) .back:not(.hb),:root:not([data-theme="light"]) #app a{color:#c4b5fd!important}:root:not([data-theme="light"]) .sglab{color:#d8b4fe}}
:root[data-theme="dark"] .btn.l:not(.gpk),:root[data-theme="dark"] #app>.btn.l:not(.gpk){color:#ddd6fe!important}:root[data-theme="dark"] .back:not(.hb),:root[data-theme="dark"] #app a{color:#c4b5fd!important}
.sglab{''')
open('playnest.html','w').write(s);print('ok')
