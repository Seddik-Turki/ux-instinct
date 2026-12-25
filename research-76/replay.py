from probe import *
records=[]
rows=[]
for name,file in files.items():
 r=read(here/(name+'.json'))
 assert matches(file)['output']==r['sha'] and not r['errors']
 rows.append(dict(build=name,**{k:r[k] for k in ['shared','submitted','pre','connected','kept','position','once','exact','private','isolated','sha']}))
for model in ['sol','astra']:
 keys=[model+'-'+a for a in ['control','revised']]
 apps=[render(get(files[k])) for k in keys]
 states=[read(here/(k+'.json')) for k in keys]
 records.append(dict(id='relay-'+model,model=states[0]['model'],label='Relay · '+str(len(records)+1),apps=apps,saved=[r['pairs'] for r in states],task='In Props, someone tried to send Cedar 418 offline. In another tab they typed Willow 792, placed the caret after Willow and typed a period after reconnecting. Check for one Cedar message and an unsent Willow. 792 in Props. Check Sound for any spillover.'))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','76-replay-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 76').replace('round58.csv','round76.csv')
s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
s=re.sub(r'<small>Both revisions.*?</small>', '<small>Replays from two-tab tests. One side used a starter alone and the candidate also had the Relay guide and portable skill. These archived builds simulate sending locally. Restart restores the captured state.</small>',s)
(here/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
with open('results.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
q=get(root/'qa.py').replace('from measure import *','from probe import *').replace('(root/page)','(here/page)')
q=q[:q.index('   arm=')]+"""   key=model+('-revised' if k.endswith('guided') else '-control')
   expected=read(here/(key+'.json'))
   for channel in ['Sound','Props']:
    act(f,channel).click()
    p.wait_for_timeout(340)
    actual=snap(f)
    assert all(actual[x]==expected[channel][x] for x in ['one','draft','two']),(key,actual)
"""+q[q.index("  p.click('#behavior"):]
q=q[:q.index('  for page,n in')]+"""  for w in (390,1280):check(b,w,'Review.html',2)
  b.close()
"""
(here/'qa.py').write_text(q,encoding='utf8')
