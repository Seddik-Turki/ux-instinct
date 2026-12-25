from repair import *
from responsive import responsive
a,b=get(original),get(fixed)
d=read(lab/'fixed.json')
assert d['source']==matches(original)['output'] and d['output']==sha(fixed.read_bytes())
rows=[dict(id='queue329',label='Offprint · Offline chat',model='GPT-6.2 Sol · manual repair',apps=[render(a),render(b)],task='Open Drift. Switch to offline. Type Signal 419 in the illustrator chat and queue it. Type Pine 826 without sending it. Switch to Quartz and back, then reconnect. Did Signal arrive once and did only Pine remain in the composer?')]
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','329-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 329 · Offline chat').replace('round58.csv','round329.csv').replace('Skill on ','Manual change on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>One change to offline queue behavior. The artwork and layout are identical. Use Full screen to keep typing in the same app.</small>',s)
s=responsive(s).replace('function load(){',get(root/'toolbar.js')+chr(10)+'function load(){',1)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
