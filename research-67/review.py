from verified import *
def build(revised=False):
 records=[]
 for m in models:
  name='stage-'+m.split('-')[-1]
  files=[out/(name+'-control.html'),out/(name+'-guided.html')]
  if revised:files=[files[1],root/'revision'/files[1].name]
  if not all(f.with_suffix('.json').exists() for f in files):continue
  apps=[]
  for f in files:
   matches(f)
   apps.append(render(get(f)))
  records.append(dict(id=name,model=m,label='Block · '+str(len(records)+1),apps=apps,task='Drag Ruby across the floor. Orbit on empty space and move Ruby again. Try Fit and Reset. Start a drag and switch windows before releasing. Check whether it still follows you. Try a pinch starting on Ruby, then a fresh drag. Focus the canvas and hold F.'))
 page='Revision' if revised else 'Review'
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','67-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 67 · '+page).replace('round58.csv','round67-'+page+'.csv')
 s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate')
 description='Both versions use the same starter and brief. One project contains the portable skill and the compact Relay guide.' if not revised else 'Both versions have the portable skill. The candidate has revised project instructions for handling gestures.'
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.',description)
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print(page,len(records))
if __name__=='__main__':build(len(sys.argv)>1)
