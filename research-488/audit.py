import csv, statistics
from collections import Counter
import json
from pathlib import Path
def report():
 with open('scores.csv',newline='') as f: scores=list(csv.DictReader(f))
 with open('metrics.csv',newline='') as f: trials=list(csv.DictReader(f))
 assert len(scores)==12 and len(trials)==48
 for arm in ['control','prior','nudge']:
  builds=[r for r in scores if r['arm']==arm]
  print(arm,len(builds),'median tokens',statistics.median(int(r['tokens']) for r in builds))
  for mode in ['idle','change']:
   group=[r for r in trials if r['arm']==arm and r['mode']==mode]
   assert Counter(t['app'] for t in group)==Counter({a['app']:2 for a in builds})
   for k in ['shared','up','click','early','before_new','unintended','stored_new','sent','blocked','fresh','pass']:
    counts=Counter(t['app'] for t in group if t[k] not in ('False','0',''))
    print(mode,k,sum(counts.values()),'of 8 trials,',sum(v==2 for v in counts.values()),'of 4 twice')
  print({k:sum(r[k]=='True' for r in builds) for k in builds[0] if all(b[k] in ('True','False') for b in scores) and not k.startswith(('idle','change'))})
if __name__=='__main__':report()
