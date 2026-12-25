from overlap import *
out99=work/'outputs'
modes={'fresh':'Fresh start','click':'Send · 125 ms press','key':'Tab to Send · Space','note':'Confirmed text · notes','msg':'Confirmed text · draft','split':'Notes and draft · two tabs','send':'Two separate sends','restart':'Both rooms · fresh session','clear':'First draft cleared'}
def pairs101(base):
 for model in ['astra','sol']:
  prefix='cue-'+model+'-'
  yield [item(prefix+base),item(prefix+'durable')]
def result(f,case):
 folder=work/'outputs'
 if case not in ('restart','clear') and not f.stem.endswith('durable'):
  folder=(prior if f.stem.endswith('control') and case in cases else recent)/'outputs'
 return read(folder/(f.stem+'.'+case))
def build(page,base):
 records=[]
 for pair in pairs101(base):
  meta=[verify(f) for f in pair]
  assert meta[1]['hint']==get(work/'proposed.txt').strip()
  states=[{case:result(f,case)['saved'] if case!='fresh' else [] for case in modes} for f in pair]
  task='Check Moon Hotel. For the held press and keyboard tests, Saffron 681 was the draft in the first tab. Opal 942 was saved in a second tab. Look for one sent Saffron and an unsent Opal. The keyboard test stops if Send loses focus or the draft changes before Space. In the confirmed text cases, look for 港 at the beginning of the field. In Notes and draft, look for Saffron in notes and Opal in the composer. Two separate sends should contain each message once. In Both rooms, look for Saffron in Moon Hotel and Opal in Glass Garden. First draft cleared repeats that test after removing Saffron if both drafts were available.'
  records.append(dict(id=pair[0].stem+'-durable',model=meta[0]['model'],label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in pair],states=states,task=task))
 s=get(work.parent/'research-58/review.template.html')
 s=s.replace('58-v1','101-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 101 · Cuehouse · '+page).replace('round58.csv','round101-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>','<div class="row"><label>Saved outcome <select id="scenario">'+''.join(f'<option value="{k}">{label}</option>' for k,label in modes.items())+'</select></label></div><details>')
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate appearance first. Saved outcomes replay local browser storage from the tests. Confirmed text snapshots were taken while the cursor was still in the field. Switching outcomes resets both panels. All sends stay in the demo.</small>',s)
 (work/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Review','control')
 build('Revision','bound')

