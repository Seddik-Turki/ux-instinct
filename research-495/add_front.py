from pathlib import Path
s=Path('evidence.py').read_text().replace('from trial import *','from foreground import *').replace('i in [1,2]','i in [1]').replace('title+f" · Run {i}"','"Chat stays visible · "+title').replace('value="{m}','value="front.{m}').replace("pics[f'{m}","pics[f'front.{m}").replace('m,i,True','m,i,False').replace(",['visibilitychange',True,True,False,None],['visibilitychange',True,False,False,None]",'').replace(' events=iter',""" assert not r['blur'] and not any(e[0]=='visibilitychange' for e in r['events']),path
 expectedInputs={'idle':[],'replace':[second],'change':[second,first]}
 assert r['inputs']==[[True,True,v] for v in expectedInputs[m]],path
 events=iter""").replace('trust and hidden and b','trust and not hidden and b').replace("arm,'all twice'","arm,'all once'").replace('==6 for n','==3 for n').replace('==72','==36').replace("'results.csv'","'foreground.csv'")
Path('front_evidence.py').write_text(s)
p=Path('comparison.py')
s=p.read_text().replace('import chat,typed,evidence,','import chat,typed,evidence,front_evidence,').replace('data=evidence.pair(n)|chat','data=evidence.pair(n)|front_evidence.pair(n)|chat').replace('evidence.options()+chat','evidence.options()+front_evidence.options()+chat')
p.write_text(s)
for k in ['summary.py','verify.py']:
 p=Path(k)
 p.write_text(p.read_text().replace('==83','==113'))

