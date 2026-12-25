from probe import *
def result(key):
 return read(here/(key+('.results' if key.endswith('fixed') else '.json')))
for m in ['sol','astra']:files[m+'-fixed']=here/(m+'-fixed.html')
rows=[]
for name,file in files.items():
 r=result(name)
 assert matches(file)['output']==r['sha'] and not r['errors'] and r['stillComposing']
 rows.append(dict(build=name,**{k:r[k] for k in ['stored','visible','exposed','leaked','earlyEnd','final','clean','isolated','sha']}))
 print(name,[k for k in ['stored','exposed','leaked','earlyEnd'] if r[k]],r['final'])
with open('results.csv','w',newline='',encoding='utf-8-sig') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
for page,left,right in [('Review','control','revised'),('Revision','revised','fixed')]:
 records=[]
 for model in ['sol','astra']:
  keys=[model+'-'+a for a in [left,right]]
  records.append(dict(id='relay-'+model,model=matches(files[keys[0]])['model'],label='Relay · '+str(len(records)+1),apps=[render(get(files[k])) for k in keys],saved=[result(k)['pairs'] for k in keys],task='Open Props. Someone was entering 港 (harbor). During conversion, another tab tried Send if it had text. Check whether the unfinished みなと appears as a message. Is 港 still an unsent draft? Check Sound and return. Try sending the finished draft.'))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','78-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 78').replace('round58.csv','round78-'+page+'.csv')
 s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 if page=='Revision':
  s=s.replace('These are unedited model outputs.', '')
 s=re.sub(r'<small>Both revisions.*?</small>', '<small>Replays from two-tab tests. One side used a starter alone and the candidate also had the Relay guide and portable skill. These archived builds simulate sending locally. Restart restores the captured state.</small>',s)
 if page=='Revision':
  s=s.replace('One side used a starter alone and the candidate also had the Relay guide and portable skill.', 'Both have the same design. The candidate has a manual change to composition handling.')
 (here/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
