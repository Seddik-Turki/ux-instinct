from overlap import *
out99=work/'outputs'
modes={'fresh':'Fresh start','restore':'Reopen after restore','click':'Send · two tabs','restart':'Reopen two drafts'}
def pairs107(base):
 for model in ['astra','sol']:
  prefix='cue-'+model+'-'
  yield [item(prefix+base),item(prefix+'compact')]
def result(f,case):
 folder=work
 if not f.stem.endswith('compact'):
  folder=longform if f.stem.endswith('recoverable') else work.parent/'research-105' if case=='restore' else recent if case=='click' and f.stem.endswith('control') else last
 return read(folder/'outputs'/(f.stem+'.'+case))
def build(page,base):
 records=[]
 for pair in pairs107(base):
  meta=[verify(f) for f in pair]
  assert meta[1]['hint']==get(work/'proposed.txt').strip()
  states=[{case:result(f,case)['saved'] if case!='fresh' else [] for case in modes} for f in pair]
  task='In Reopen after restore, look for Opal 942 in Moon Hotel chat. The notes should show an older version. Can you find the newer text beginning with Saffron 681 in version history? If the app only offered previews, the notes still begin with Saffron. Try your own edit and restore on Fresh start, then undo. In Send, look for one sent Saffron and an unsent Opal. In Reopen two drafts, look for Saffron in Moon Hotel and Opal in Glass Garden.'
  records.append(dict(id=pair[0].stem+'-compact',model=meta[0]['model'],label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in pair],states=states,task=task,stopped=[result(f,"click")["before"]!=[a,b] for f in pair]))
 s=get(work.parent/'research-58/review.template.html')
 s=s.replace('58-v1','107-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 107 · Cuehouse · '+page).replace('round58.csv','round107-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>','<div class="row"><label>Saved outcome <select id="scenario">'+''.join(f'<option value="{k}">{label}</option>' for k,label in modes.items())+'</select></label></div><details>')
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=s.replace('s.append(f);', '''if(scenario==="click"&&r.stopped[i===sides[index]?1:0]){const msg=document.createElement("p");msg.className="halt";msg.textContent="Send skipped. The second tab replaced the first draft before the click.";msg.style.cssText="font-size:14px;margin:6px 0;color:#804020";s.append(msg)}s.append(f);''')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate appearance first. Saved outcomes replay local browser storage from the tests. Restore shows the reopened document. Undo history can be tested on a live edit. Switching outcomes resets both panels. All sends stay in the demo.</small>',s)
 (work/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Review','control')
 build('Revision','durable')


if __name__=='__main__':build('Original','recoverable')
