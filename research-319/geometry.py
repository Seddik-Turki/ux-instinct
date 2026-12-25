from workflow import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 f=out/'show2-sol-control.html'
 results=[]
 for width in [320,390,440,441,460]:
  with application(b,f,width) as (tab,errors):
   p=tab()
   p.wait_for_timeout(560)
   def widthOf():
    return p.evaluate("document.documentElement.scrollWidth")
   nodes=p.evaluate("""()=>[...document.querySelectorAll('body *')].filter(x=>x.getBoundingClientRect().right>innerWidth).map(x=>[x.tagName,x.className,x.getBoundingClientRect().right,getComputedStyle(x).position]).slice(0,8)""")
   r=dict(width=width,initial=widthOf(),nodes=nodes,errors=errors,source=matches(f)['output'])
   style=p.add_style_tag(content='.sr-only{left:0!important;top:0!important}')
   r['fixed']=widthOf()
   style.evaluate('e=>e.remove()')
   r['reverted']=widthOf()
   print(width,r['initial'],r['fixed'],r['reverted'],nodes[:2])
   results.append(r)
 b.close()
Path('geometry.json').write_text(json.dumps(results))
