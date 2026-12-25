from probe import *
from statistics import mean
with open('usage.csv','w',newline='') as h:
 w=csv.writer(h);w.writerow(['app','input','output','hint','tool_calls'])
 for arm in ['control','nudge']:
  usage=[]
  for f in sorted(out.glob('*-'+arm+'.html')):
   m=matches(f)
   assert m['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
   v=m['usage'][0];usage.append([v['input_tokens'],v['output_tokens']])
   w.writerow([f.stem,*usage[-1],len(m['hint']),len(m['traces'])])
   r=read(dest/(f.stem+'.cross.json'))
   print(f.stem,[i for i in range(3) if r['all']['values'][i]!=r['undo']['values'][i]])
  print(arm,len(usage),list(map(mean,zip(*usage))))

