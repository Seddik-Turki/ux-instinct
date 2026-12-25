from gallery import *
old=root.parent/'actions'
apps=[]
for folder in [old,root]:
 f=folder/'pilot/museum-astra-skill.html'
 m=json.loads(f.with_suffix('.json').read_text())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==m['output']
 apps.append(wrap(f.read_text(encoding='utf8')))
assert (old/'pilot/museum-astra-draft.html').read_bytes()==(out/'museum-astra-draft.html').read_bytes()
records=[dict(id='cutaway-replay',label='Cutaway · replay',model=m['model'],task='Choose Folded peak in the tree. Can you tell which object it is without reading a label? Switch to the blue vessel by touch, rotate, hide the stand and try Fit All.',apps=apps)]
template=(old/'gallery.template.html').read_text(encoding='utf8').replace('First impressions','Viewer replay').replace('Generated trials','Version replay').replace('Skill on ','2.10.1 on ').replace('One gets general feedback and one also gets the skill’s checks.', 'Both use the skill. One uses 2.10 and the other uses 2.10.1.').replace('ux-instinct-28-votes','viewer-replay-votes').replace('trial,model,skill,design','trial,model,v2101,design')
(root/'Replay.html').write_text(template.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')

