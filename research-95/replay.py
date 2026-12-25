from common import *
def data(f,mode):
 if mode=='fresh':return []
 if mode in ('notes','chat','empty'):return read(out/(f.stem+'.'+mode))['saved']
 if mode=='transfer':return read(f.with_suffix('.transfer'))['stored']
 if mode=='reconnect':return read(f.with_suffix('.offline'))['saved']
 if mode=='offline':return read(f.with_suffix('.offline'))['before']
 return read(f.with_suffix('.compose'))[mode+'Saved']
def build(page,base):
 records=[]
 for m in models:
  name='cue-'+m.split('-')[-1]
  files=[root.parent/('research-92' if base=='control' else 'research-93')/'outputs'/(name+'-'+base+'.html'),out/(name+'-scoped.html')]
  for f in files:matches(f)
  states=[{mode:data(f,mode) for mode in ['fresh','transfer','notes','chat','empty','reconnect','offline','note','msg']} for f in files]
  task='In Moon Hotel, type a line at the top of the notes and a draft in chat. Click back in notes and undo. Did the chat draft disappear? Try the reverse order too. The snapshots show what persisted. Undo notes should keep Juniper 613 in chat and remove Velvet 714 from notes. Undo chat should keep Velvet 714 and clear Juniper 613. Empty notes history should leave Juniper 613 untouched. After switching, check Glass Garden for an unexpected Rose 235. Use Fresh start for live typing.'
  records.append(dict(id=name+'-'+base,model=m,label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in files],states=states,task=task))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','95-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 95 · Cuehouse · '+page+'').replace('round58.csv','round95-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>',"""<div class="row"><label>Saved state <select id="scenario">
 <option value="fresh">Fresh start</option><option value="notes">Undo notes</option><option value="chat">Undo chat</option><option value="empty">Empty notes history</option><option value="transfer">After switching</option><option value="offline">After offline attempt</option><option value="reconnect">After reconnect attempt</option><option value="note">Notes interrupted</option><option value="msg">Chat interrupted</option></select></label></div><details>""")
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Start with design, then switch the saved state to inspect browser snapshots. Changing scenarios resets both panels. One ballot covers each pair. All messages stay in this demo.</small>',s)
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Review','control')
 build('Revision','mixed')


