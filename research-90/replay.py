from common import *
sets={'Review':(['folio'],['control','recovery']),'Revision':(['folio'],['revised','recovery']),'Messages':(['radio'],['control','inline'])}
def data(app,m,arm,mode):
 name=f'{app}-{m}-{arm}-'
 r=read(out/(name+('confirm' if mode=='restore' else mode)+'.json'))
 if mode=='restore':
  path=out/(name+'confirm.access')
  if path.exists():
   t=read(path)
   if 'saved' in t:return t['saved'],t['text']
 return r['saved'],r['visible']
def build(page):
 apps,arms=sets[page]
 records=[]
 for app in apps:
  for m in ['astra','sol']:
   states=[]
   sources=[]
   for arm in arms:
    f,meta=source(app,m,arm)
    states.append({k:data(app,m,arm,k)[0] for k in ['confirm','cancel','restore']}|{'fresh':[]})
    sources.append(render(get(f)))
   task='One tab wrote Cobalt 481. The other was composing みなと in the same '+('manuscript' if app=='folio' else 'room')+'. Confirming produced 港. Look for both confirmed edits after reopening. Cancel should leave Cobalt 481 intact.'
   if app=='folio':task+=' Check saved versions. Native confirmation dialogs are unavailable in replay. For Quire 2, choose After restore to see the actual result of restoring an alternate draft where possible. Quire 1 may show expandable versions.'
   records.append(dict(id=app+'-'+m,model=meta['model'],label=('Quire' if app=='folio' else 'Signal Room')+' · '+str(1+int(m=='sol')),apps=sources,states=states,task=task))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','90-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 90 · '+page).replace('round58.csv','round90-'+page+'.csv').replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate')
 s=s.replace('<details>',"""<div class="row"><label>Saved state <select id="scenario">
 <option value="confirm">Confirmed input</option><option value="cancel">Canceled input</option><option value="restore">After restore</option><option value="fresh">Fresh start</option></select></label></div><details>""")
 s=s.replace('let r=records[index];',"""let r=records[index];$('scenario').options[2].disabled=r.id!=='folio-sol';
 if(r.id!=='folio-sol'&&$('scenario').value==='restore')$('scenario').value='confirm';
 const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Browser snapshots from two tabs editing the same text. Changing scenarios resets both panels. One ballot covers the pair.</small>',s)
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 for page in sets:build(page)

