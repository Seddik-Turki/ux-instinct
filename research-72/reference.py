from pathlib import Path
import json,hashlib,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-63'))
from buildreview import render,get,read
f=root.parent/'research-71/outputs/page-astra-guided.html'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
a=get(f)
b=a.replace('  current=snapshot();\n  render();','  current=snapshot();\n  storeWork();\n  render();')
assert b.count('storeWork();')==2
b=b.replace("const say=message=>{el('status').textContent=message};","const say=message=>{el('status').textContent=trouble?'Draft not saved. Copy your work before leaving.':message};")
b=b.replace('\nrender();\n</script>', '\n'+get(root/'patch.js')+'\nrender();\n</script>')
assert 'function storeWork()' in b
for name,s in [('before',a),('after',b)]:
 p=root/(name+'.html')
 p.write_text(s,encoding='utf8')
 p.with_suffix('.json').write_text(json.dumps(dict(output=sha(p.read_bytes()))))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','72-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 72').replace('round58.csv','round72.csv')
s=s.replace('Skill on ','Patch on ').replace('trial,model,skill','trial,model,patch')
s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks. These are unedited model outputs.', 'One side is the original guided editor from Study 71. The other has a hand-written recovery fix. This comparison tests the behavior only.')
assert 'unedited model outputs' not in s
records=[dict(id='margin',label='Margin',model='Reference intervention',apps=[render(a),render(b)],task='Save a version first. Add a sentence and accept the proposal. Use Reopen above the editor. Check the sentence and review state, then try Undo. Open History and expand the saved version.')]
(root/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
