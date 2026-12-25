from common import *
def data(f,mode):
 if mode=='fresh':return []
 if mode in ('occupied','sent','reverse'):return read(out/(f.stem+'.'+mode))['saved']
 if mode=='transfer':return read(f.with_suffix('.transfer'))['stored']
 if mode=='reconnect':return read(f.with_suffix('.offline'))['saved']
 if mode=='offline':return read(f.with_suffix('.offline'))['before']
 return read(f.with_suffix('.compose'))[mode+'Saved']
def build(page,base):
 records=[]
 for m in models:
  name='cue-'+m.split('-')[-1]
  files=[root.parent/'research-92/outputs'/(name+'-'+base+'.html'),out/(name+'-mixed.html')]
  for f in files:matches(f)
  states=[{mode:data(f,mode) for mode in ['fresh','transfer','occupied','sent','reverse','reconnect','offline','note','msg']} for f in files]
  task='Choose After redo, then open Glass Garden. The Rose 235 draft was typed in Moon Hotel only. Is it now in the wrong chat? In Existing draft, Glass Garden should still say Local 633. In Reverse switch, Moon Hotel should be empty. In After send, Moon Hotel should contain one Fern 905 message with an empty composer. Compare After reconnect attempt. Moon Hotel should contain one Raven 842 message and an unsent Amber 245. Glass Garden should have an unsent Pine 826. In the interrupted typing scenarios check Moon Hotel for committed text only. The unconfirmed みなと should not appear.'
  records.append(dict(id=name+'-'+base,model=m,label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in files],states=states,task=task))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','93-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 93 · Cuehouse · '+page+'').replace('round58.csv','round93-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>',"""<div class="row"><label>Saved state <select id="scenario">
 <option value="fresh">Fresh start</option><option value="transfer">After redo</option><option value="occupied">Existing draft</option><option value="reverse">Reverse switch</option><option value="sent">After send</option><option value="offline">After offline attempt</option><option value="reconnect">After reconnect attempt</option><option value="note">Notes interrupted</option><option value="msg">Chat interrupted</option></select></label></div><details>""")
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Start with design, then switch the saved state to inspect browser snapshots. Changing scenarios resets both panels. One ballot covers each pair. All messages stay in this demo.</small>',s)
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Review','control')
 build('Revision','candidate')


