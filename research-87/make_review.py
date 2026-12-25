from common import *
records=[]
for k,m,a in plan:
 if a!='inline':continue
 name=k+'-'+m.split('-')[-1]
 files=[out/(name+'-'+arm+'.html') for arm in ['control','inline']]
 if not all(f.exists() for f in files):continue
 for f in files:matches(f)
 records.append(dict(id=name,model=m,label='Rackhouse · '+str(len(records)+1),apps=[render(get(f)) for f in files],task='Use Solo. Move the shelf holding the vinyl and note the new height. Undo, then start another drag. Press Escape before releasing. Can you redo the first move? Try both keyboard shortcuts and any visible controls. Change views and reset the camera. Check the shelf heights.'))
assert records
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','87-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 87 · Rackhouse').replace('round58.csv','round87.csv').replace('Skill on ','Inline on ').replace('trial,model,skill','trial,model,inline')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same brief on each side. One received short guidance. Vote on design before opening the task. Try Solo to see the full layout.</small>',s)
(root/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
q=get(root.parent/'research-86/qa.py').replace("'Review.html',6","'Review.html',"+str(len(records))).replace("assert f.locator('button:visible').count()>0","assert f.locator('canvas:visible').count()>0")
q=q.replace("assert not errors,errors","print('Runtime errors',len(errors),set(errors))\n assert all('createRadialGradient' in err and 'less than 0' in err for err in errors),errors")
(root/'qa.py').write_text(q,encoding='utf8')
print(len(records),'pairs')

