from report import *
from deck import safe
labels={
'Mooring':('Checkbox or selection control detected','First-page eligible checkbox pattern and page switch'),
'Lantern':('Room-specific text draft restored','Quote jump loaded neighboring message IDs'),
'Relief':('F entered browser fullscreen after viewer click','Title accepted Reef without fullscreen'),
'Foundry':('Unknown model message after valid query','Three expected part lengths found across pages'),
'Courier':('Collection payment and price visible','Reached collection review with final action'),
'Tide':('Yesterday values after rapid range changes','Text near South indicates threshold exception'),
'Signal':('Missing time warning after spring gap attempt','Birthday input stable on zone change'),
'Ledger':('Arabic switched computed reading direction','RTL table header aligned with first row'),
'Audition':('Full code paste reached registration','Replacement paste reached registration'),
'Cutroom':('Reverse control detected after proposal','Reversal restored first cue and kept Fir'),
'Archive':('Processing then retry and ready text','Published text after retry'),
'Atelier':('Ash selection displayed 160','Ash and 160 visible after cart action')}
def build_metrics():
 data=[]
 for j in jobs():
  uid=j['id']
  paths=[P(d,uid+'.json') for d in ['reviews','observed','detail_observed']]
  if not all(f.exists() for f in paths):
   if '--partial' in sys.argv:continue
   raise ValueError(uid)
  r,o,d=[json.loads(read(f)) for f in paths]
  probes=[]
  for i,item in enumerate([o,d]):
   assert item['app']==j['app']
   ex=item.get('exercise',{})
   probes.append(dict(label=labels[j['app']][i],signal=ex.get('signal'),excerpt=ex.get('proof',item.get('incomplete',''))))
  data.append(dict(id=uid,app=j['app'],model=j['model'],rep=j['rep'],arm=j['arm'],items=r['results'],probes=probes,errors=o['errors']+d['errors'],wide=o['desktop']['overflow'],phone=o['phone']['overflow']))
 print(len(data),'builds')
 diag=[]
 for k in cases:
  for i in [0,1]:
   row={'scenario':k,'diagnostic':labels[k][i]}
   for arm in ['alone','skill']:
    c=Counter(x['probes'][i]['signal'] for x in data if x['arm']==arm and x['app']==k)
    row.update({arm+'_detected':c[True],arm+'_absent':c[False],arm+'_unresolved':c[None]})
   diag.append(row)
 print('Unresolved',[(x['id'],x['app'],i) for x in data for i,y in enumerate(x['probes']) if y['signal']==None])
 print('Errors',[(x['id'],x['app'],x['errors'][:1]) for x in data if x['errors']])
 suffix='-partial' if '--partial' in sys.argv else ''
 save('diagnostics'+suffix+'.csv',diag)
 P('Review'+suffix+'.html').write_text(read('metrics.html').replace('__DATA__',safe(data)).replace('__QUESTIONS__',safe(checks)),encoding='utf8')
if __name__=='__main__':build_metrics()
