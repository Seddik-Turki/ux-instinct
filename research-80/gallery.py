from fix import *
files['manual']=f
def res(k,mode='commit'):
 r=read(here/(k+'-'+mode+'.json'))
 assert r['sha']==sha(files[k]) and not r['errors']
 return r
with open('results.csv','w',newline='') as fp:
 w=csv.writer(fp)
 fields='baselineUndo storedPreview staleHistory correct atomic redoCorrect safeRecovery sha'.split()
 w.writerow(['build','scenario',*fields])
 for key in files:
  for mode in ['commit','cancel']:
   r=res(key,mode)
   w.writerow([key,mode,*[r.get(k) for k in fields]])
   print(key,mode,[(k,r[k]['text'][:14]) for k in ('undo','recovery','redo') if k in r])
for page,keys in [('Review',['plain','guided']),('Revision',['guided','manual'])]:
 records=[]
 for name,label,task in [
 ('during','Interrupted conversion','A writer added “Note: ” and started entering 港. The editor closed before confirmation. Look at the opening line. Did the earlier typing survive? Did the provisional spelling みなと become permanent?'),
 ('pairs','After confirmation','The writer confirmed 港. Focus the article and press Ctrl+Z once. Does it remove only 港 and keep “Note: ”? Try Ctrl+Shift+Z. Then try accepting and undoing a proposal.')]:
  records.append(dict(id=name,model='gpt-6.2-astra',label=label,task=task,apps=[render(get(files[k])) for k in keys],saved=[res(k)[name] for k in keys]))
 s=get(here.parent/'research-58/review.template.html')
 s=s.replace('58-v1','80-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 80 · '+page).replace('round58.csv','round80-'+page+'.csv')
 s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 note='Compare the plain and guided editor from study 73. Candidate identifies guided.' if page=='Review' else 'Same guided editor on both sides. Candidate identifies a manual change to composition handling.'
 s=re.sub(r'<small>Both revisions.*?</small>','<small>'+note+' Each trial restores browser data captured in Edge. Reopening can reset native browser Undo. Use Restart to restore both snapshots.</small>',s)
 (here/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
q=get(base/'qa.py').replace('from verify import *','from probe import *').replace('(root/page)','(here/page)')
q=q[:q.index('   x=text(f)')]+"""   keys=('plain','guided') if page=='Review.html' else ('guided','manual')
   key=keys[int(k.endswith('-guided'))]
   r=read(here/(key+'-commit.json'))
   assert state(f)==r['recovery' if not i else 'after'],(key,i,state(f))
   if i and key!='plain':
    field(f).focus()
    p.keyboard.press('Control+z')
    p.wait_for_timeout(300)
    assert state(f)==r['undo'],(key,state(f))
    p.keyboard.press('Control+Shift+z')
    p.wait_for_timeout(300)
    assert state(f)==r['after']
   accept(f).click()
   p.wait_for_timeout(240)
   assert not state(f)['pending']
"""+q[q.index("  p.click('#behavior"):]
q=q[:q.index('  for w in (390,1280)')]+"""  for page in ['Review.html','Revision.html']:
   for w in (390,1280):check(b,w,page,2)
  b.close()
"""
(here/'qa.py').write_text(q,encoding='utf8')
