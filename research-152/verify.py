from pathlib import Path
s=Path('live.py').read_text().replace(' label.click()',""" label.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
 p.wait_for_timeout(300)
 label.evaluate('''el=>{window.__input152=[];for(const ev of ['pointerdown','click','keydown'])window.addEventListener(ev,e=>window.__input152.push([ev,e.isTrusted,el.contains(e.target)]),true)}''')
 label.click()
 trace=label.evaluate('el=>window.__input152')
""").replace(" result['scroll']"," result['trace']=label.evaluate('el=>window.__input152')\n result['scroll']")
sw=Path('live_swap.py').read_text().replace("s=Path('live.py').read_text()","").replace("Path('handoffLive'+","Path('verifiedLive'+")
exec(sw.replace('result=dict(app=name','result=dict(trace=label.evaluate("el=>window.__input152"),app=name'))


