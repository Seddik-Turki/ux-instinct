from cases2 import *
m=load(Path('candidate/route.py'))
for r in csv.DictReader(Path('../research-396/transfer.csv').open(encoding='utf8')):
 if ('signed angle' in m.guidance(r['context']+r['task'],True))!=(r['expected']=='True'):print('miss',r['task'])
