from pathlib import Path
p=Path('../research-359')
for name in ['compare.py','audit.py','ballot_test.py','live_tab.py','steps_test.py','visual.html','visual.js','measure.py']:
 s=(p/name).read_text(encoding='utf8').replace('359','365')
 if name=='audit.py':
  s=s[:s.index(" if meta['arm']=='control':")]+s[s.index(' r=dict(build='):]
  s=s.replace("r['tiny']=round(delta(ang(z,'turn')[0],ang(z,'tiny')[0]),2)","r['resizeJump']=round(delta(ang(z,'turn')[0],ang(z,'resize')[0]),2)\n   r['tiny']=round(delta(ang(z,'resize')[0],ang(z,'tiny')[0]),2)")
  s=s.replace("and r['tiny']<=3","and r['resizeJump']<=1 and r['tiny']<=3")
 if name=='measure.py':
  s=s.replace('len(seen)<4','len(seen)<8').replace("not n.endswith('nudge') or ","")
 s=s.replace('Helio','Foldline').replace('In end view, turn the cobalt slat.', 'In plan view, swing the cobalt door.').replace('End view','Plan view').replace('label="Tilt"','label="Door swing"')
 Path(name).write_text(s,encoding='utf8')
s=Path('check.py').read_text(encoding='utf8')
s=s[:s.index(" if f.stem=='show2-astra-nudge':")]+""" if c.get('read')=='labels':
  a=[re.search(label+r'\\s*([+\\-\\u2212]?\\d+)\\s*\\u00b0',v['text'],re.I).group(1) for label in ['Cobalt','Oak','Moss']]
 elif c.get('read')=='panel':a=v['panel']
"""+s[s.index(" elif c.get('read')=='degrees'"):]
Path('check.py').write_text(s.replace('terracotta, sage','oak, moss').replace('Specification edit','Fitting note edit'),encoding='utf8')
s=Path('rotate.py').read_text(encoding='utf8').replace('(end|axial|side|along|section|profile)','(plan|top|above|overhead)').replace('return dict(bounds=bounds','''panel=[]
 if c.get('panel'):
  panel=p.locator(c['panel']).evaluate_all("es=>es.map(e=>e.getAttribute('aria-valuenow')||e.value||e.textContent.trim())")
 return dict(panel=panel,bounds=bounds''')
Path('rotate.py').write_text(s,encoding='utf8')
