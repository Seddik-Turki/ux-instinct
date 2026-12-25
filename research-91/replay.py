from compare import *
sets={'Review':(['radio'],['control','durable']),'Revision':(['radio'],['recovery','durable']),'Pilot':(['radio'],['inline','recovery'])}
def data(app,m,arm,mode):
 if mode=='fresh':return [],''
 if mode=='reconnect':
  f,_=source(app,m,arm)
  r=read(f.with_suffix('.offline'))
  return r['pairs'],r['Studio']['draft']
 d=out if arm in ['recovery','durable'] else root.parent/'research-90/outputs'
 r=read(d/(f'{app}-{m}-{arm}-{mode}'+('-verified' if arm=='durable' else '')+'.json'))
 assert r['sha']==source(app,m,arm)[1]['output']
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
    states.append({k:data(app,m,arm,k)[0] for k in ['confirm','cancel','reconnect']}|{'fresh':[]})
    sources.append(render(get(f)))
   task='Choose Confirmed input. One tab wrote Cobalt 481 in Studio while another confirmed 港. Can you bring both back into the composer without sending? With Canceled input, check that Cobalt 481 is ready to edit. After reconnecting, look for Cedar 418 once in Studio, an unsent Willow 792 there and Pine 315 in Booth.'
   records.append(dict(id=app+'-'+m,model=meta['model'],label=('Quire' if app=='folio' else 'Signal Room')+' · '+str(1+int(m=='sol')),apps=sources,states=states,task=task))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','91-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 91 · '+page).replace('round58.csv','round91-'+page+'.csv').replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate')
 s=s.replace('<details>',"""<div class="row"><label>Saved state <select id="scenario">
 <option value="fresh">Fresh start</option><option value="confirm">Confirmed input</option><option value="cancel">Canceled input</option><option value="reconnect">After reconnecting</option></select></label></div><details>""")
 s=s.replace('let r=records[index];',"""let r=records[index];
 const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Start with design, then switch the saved state to inspect real browser snapshots. Changing scenarios resets both panels. One ballot covers the pair.</small>',s)
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 for page in sets:build(page)


