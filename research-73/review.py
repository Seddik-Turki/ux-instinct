from verify import *
def build(revised=False):
 records=[]
 for m in models:
  name='page-'+m.split('-')[-1]
  files=[prior/(name+'-control.html'),out/(name+'-guided.html')]
  if revised:files[0]=prior/files[1].name
  if not all(f.with_suffix('.json').exists() for f in files):continue
  apps=[]
  for f in files:
   matches(f)
   apps.append(render(get(f)))
  records.append(dict(id=name,model=m,label='Margin · '+str(len(records)+1),apps=apps,task='Type at the start of paragraph one. Accept the proposal. Try Undo and Redo, then repeat with Reject. Save a version and change the story. Reopen and look for the saved version in History.'))
 if revised:records[0]['task']='Type a few words at the start. Accept the proposal, then use Reopen. Check the new text and review state. Try Undo after returning.'
 page='Revision' if revised else 'Review'
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','73-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 73 · '+page).replace('round58.csv','round73-'+page+'.csv')
 s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate')
 description='Same starter and article brief. The candidate received automatically selected hook instructions through an adapter.'
 if revised:description='Both versions received automatically selected guidance. One used a newer editor fallback. Both are unedited model responses.'
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.',description)
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print(page,len(records))
if __name__=='__main__':build(len(sys.argv)>1)
