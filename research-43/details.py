"""Secondary observations, with field-level context. None change the primary tasks."""
from pathlib import Path
import json,csv
root=Path(__file__).resolve().parent
read=lambda f:json.loads(f.read_text(encoding='utf8'))
def collect():
 observations=[]
 for row in read(root/'audit.json'):
  if not row['verified']:continue
  stem=Path(row['file']).stem
  if not (root/(stem+'-actions.json')).exists():continue
  layout=read(root/(stem+'-layout.json'))
  for w,d in read(root/(stem+'-actions.json')).items():
   def add(k,v):
    observations.append([stem,w,k,'?' if v is None else json.dumps(v,ensure_ascii=False)])
   page=layout[stem+w]
   add('Initial browser errors',page.get('errors'))
   add('Initial horizontal overflow',page.get('overflow'))
   if stem.startswith('wing-'):
    add('Composition sends',d['keys'].get('composition',{}).get('copies'))
    add('Shift+Enter adds newline',d['keys'].get('Shift+Enter',{}).get('break'))
    add('Draft in a fresh tab',d['delivery'].get('fresh'))
   if stem.startswith('liner-') and w=='1280':
    for order in ('forward','reverse'):
     alt=d['competing'].get(order,{})
     for key in ['overlap','timing','after_close','in_local_storage','reachable','warning','action']:
      if key=='action' and key not in alt:continue
      add(order+' '+key,alt.get(key))
   if stem.startswith('kinetic-'):
    for name in ('snare','tom'):
     part=d['picking'].get(name,{})
     add(name+' interior pixels',part.get('inner'))
     add(name+' eligible taps',len(part['selected']) if 'selected' in part else None)
     add(name+' correct taps',part.get('correct'))
    add('Drag moved',d['cancel'].get('drag'))
    add('Cancel event observed',d['cancel'].get('cancel_seen'))
    add('Angle reset on cancellation',d['cancel'].get('rolled_back'))
 with (root/'supplemental.csv').open('w',encoding='utf8',newline='') as f:
  writer=csv.writer(f)
  writer.writerow(['output','width','observation','value'])
  writer.writerows(observations)
if __name__=='__main__':collect()
