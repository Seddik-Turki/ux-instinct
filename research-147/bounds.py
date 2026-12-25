from repair import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,Path(names[1]+'.html').resolve(),1280) as (tab,errors):
  p=tab()
  p.wait_for_timeout(1000)
  result=p.evaluate("""()=>[690,705,725].map(x=>document.elementsFromPoint(x,315).slice(0,6).map(el=>el.tagName+'#'+el.id+'.'+el.getAttribute('class')))""")
  print(result)
  Path('bounds.json').write_text(json.dumps(result))
 b.close()
