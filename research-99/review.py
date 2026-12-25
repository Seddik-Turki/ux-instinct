from overlap import *
def pairs99(base):
 for model in ['astra','sol']:
  prefix='cue-'+model+'-'
  yield [item(prefix+base),item(prefix+'delta')]
def build(page,base):
 records=[]
 for pair in pairs99(base):
  meta=[verify(f) for f in pair]
  assert meta[1]['hint']==get(work/'proposed.txt').strip()
  states=[{'fresh':[],**{case:read(work/'outputs'/(f.stem+'.'+case))['saved'] for case in cases+["replace"]}} for f in pair]
  task='Two tabs opened before typing. Check each saved outcome for the missing text. In Notes + chat, Moon Hotel should start with Saffron 681 in notes and have Opal 942 in the composer. In Two notebooks or Two drafts, look for Saffron in Moon Hotel and Opal in Glass Garden. In Two sends both should appear in Moon Hotel chat once. In Send with a newer draft in another tab, Saffron should appear once in chat and Opal should remain unsent. Fresh start lets you try the app yourself.'
  records.append(dict(id=pair[0].stem+'-delta',model=meta[0]['model'],label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in pair],states=states,task=task))
 s=get(work.parent/'research-58/review.template.html')
 s=s.replace('58-v1','99-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 99 · Cuehouse · '+page).replace('round58.csv','round99-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>',"""<div class="row"><label>Saved outcome <select id="scenario">
 <option value="fresh">Fresh start</option><option value="one">One tab · notes + chat</option><option value="split">Notes + chat · notes tab closed first</option><option value="reverse">Notes + chat · chat tab closed first</option><option value="rooms">Two notebooks</option><option value="drafts">Two drafts</option><option value="send">Two sends</option><option value="replace">Send with a newer draft in another tab</option></select></label></div><details>""")
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Vote on design first. Saved outcomes replay browser storage after closing the tabs. Each panel is independent. Changing the outcome resets both sides. One ballot covers all outcomes in this pair.</small>',s)
 (work/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Review','control')
 build('Revision','isolated')


