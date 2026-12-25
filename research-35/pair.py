from gallery import wrap,root,out,json,hashlib
old=root.parent/'research-34'
def load(f):
 assert json.loads(f.with_suffix('.json').read_text())['output']==hashlib.sha256(f.read_bytes()).hexdigest()
 return wrap(f.read_text(encoding='utf8'))
a,b=[load(f) for f in [old/'pilot/escapement-sol-skill.html',out/'escapement-manual-mask.html']]
record=dict(label='Escapement',id='manual',model='Hand edit',apps=[a,b],task='Check the dial face before interacting. Explode the assembly and tap the red hammer, then the thin spring. Orbit and repeat. Compare the outline inside each selected part.')
t=(old/'review.template.html').read_text(encoding='utf8')
t=t.replace('Round 34','Diagnostic').replace('instinct-34','instinct-35').replace('round34','diagnostic35').replace('2.12 on ','Manual edit on ').replace('version212,','manual,')
i=t.index('Both revisions start')
j=t.index('Storage and exclusive',i)
t=t[:i]+'One view is the unedited 2.12 replay. The other has a hand-written part selection fix. This diagnostic is separate from model scores. '+t[j:]
(root/'Diagnostic.html').write_text(t.replace('__RECORDS__',json.dumps([record]).replace('<',r'\u003c')),encoding='utf8')
(root/'review.py').write_text('from gallery import *\n')
(root/'verify.py').write_text((old/'verify.py').read_text().replace("'2.12 on'","'Manual edit on'").replace("'Review.html'","'Diagnostic.html'"))
