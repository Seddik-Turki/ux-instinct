from pathlib import Path
exec(Path('lettering.py').read_text().split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=390,height=860))
 results={}
 for offset in [0,90]:
  p.set_content(f'<style>span{{font:600 48px Arial;position:absolute;left:30px;top:30px}}span+span{{top:{30+offset}px}}</style><span>MMMM</span><span>WWWW</span>')
  results[offset]=pair(p,['MMMM','WWWW'])
 b.close()
 print(results)
 assert results[0]['intersection']>100 and results[90]['intersection']==0 and all(min(r['pixels'])>100 for r in results.values())
 Path('calibration.json').write_text(json.dumps(results))

