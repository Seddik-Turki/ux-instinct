from pathlib import Path
prev=Path('../research-90')
s=(prev/'replay.py').read_text(encoding='utf8')
s="""from compare import *
sets={'Review':(['radio'],['control','recovery']),'Revision':(['radio'],['inline','recovery'])}
def data(app,m,arm,mode):
 if mode=='fresh':return [],''
 if mode=='reconnect':
  f,_=source(app,m,arm)
  r=read(f.with_suffix('.offline'))
  return r['pairs'],r['Studio']['draft']
 d=out if arm=='recovery' else root.parent/'research-90/outputs'
 r=read(d/f'{app}-{m}-{arm}-{mode}.json')
 return r['saved'],r['visible']
"""+s[s.index('def build'):]
s=s.replace("'restore'","'reconnect'").replace("90-'+page","91-'+page").replace('Round 90','Round 91').replace('round90-','round91-')
s=s[:s.index('   task=')]+"""   task='Choose Confirmed input. One tab wrote Cobalt 481 in Studio while another confirmed 港. Can you bring both back into the composer without sending? With Canceled input, check that Cobalt 481 is ready to edit. After reconnecting, look for Cedar 418 once in Studio, an unsent Willow 792 there and Pine 315 in Booth.'
"""+s[s.index('   records.append'):]
s=s[:s.index(' <option value=')]+""" <option value="fresh">Fresh start</option><option value="confirm">Confirmed input</option><option value="cancel">Canceled input</option><option value="reconnect">After reconnecting</option>"""+s[s.index('</select>'):]
s=s[:s.index("let r=records[index];$('scenario')")]+"""let r=records[index];
 """+s[s.index("const scenario=$"):]
s=s.replace('Browser snapshots from two tabs editing the same text.', 'Start with design, then switch the saved state to inspect real browser snapshots.')
Path('replay.py').write_text(s,encoding='utf8')
q=(prev/'qa.py').read_text().replace('90/','91/').replace('==3','==2')
q=q[:q.index('    for mode in')]+"""    for mode in ['fresh','confirm','cancel','reconnect']:
"""+q[q.index("     p.click('#both')"):]
Path('qa.py').write_text(q)

