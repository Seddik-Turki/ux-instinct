from new_tabs import *
def build(page,which):
 records=[]
 for app in (['folio','radio'] if which=='inline' else ['folio']):
  for m in ['astra','sol']:
   apps=[]
   states=[]
   for arm in [which if which=='control' else 'control' if which=='inline' else 'inline','inline' if which=='inline' else 'revised']:
    f,meta=source(app,m,arm)
    apps.append(render(get(f)))
    saves={'fresh':[]}
    for mode in ['serial','normal','freeze']+(['reverse'] if app=='folio' else []):
     r=read(out/f'{app}-{m}-{arm}-{mode}.json')
     assert r['sha']==meta['output'] and not r['errors']
     saves[mode]=r['saved']
    states.append(saves)
   task=('Salt Line should begin with Cobalt 481. Low Light should begin with Amber 269. Open both manuscripts and check the body. Try reversing which tab closed last.' if app=='folio' else 'Studio should contain the sent message Cobalt 481. Booth should contain Amber 269. Check both conversations.')
   task+=' Compare with the single-tab run. Changing the scenario resets both sides.'
   records.append(dict(id=app+'-'+m,model=meta['model'],label=('Quire' if app=='folio' else 'Signal Room')+' · '+str(1+int(m=='sol')),apps=apps,states=states,task=task))
 s=get(root.parent/'research-58/review.template.html')
 who='Original reminder' if which=='inline' else 'Revised reminder'
 s=s.replace('58-v1','89-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 89 · '+page).replace('round58.csv','round89-'+page+'.csv').replace('Skill on ',who+' on ').replace('trial,model,skill','trial,model,reminder')
 s=s.replace('<details>',"""<div class="row"><label>Saved state <select id="scenario">
 <option value="normal">Two tabs · second closed first</option><option value="reverse">Two tabs · first closed first</option><option value="freeze">Second tab suspended</option><option value="serial">One tab</option><option value="fresh">Fresh start</option></select></label></div><details>""")
 s=s.replace("let r=records[index];","""let r=records[index];const editor=r.id.startsWith('folio');
 $('scenario').options[1].disabled=!editor;
 if(!editor&&$('scenario').value==='reverse')$('scenario').value='normal';
 const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 note='Each side opens a saved snapshot from an offline browser test. One ballot per pair covers all scenarios. Changes made here are temporary. Vote before revealing the sides.'
 s=re.sub(r'<small>Both revisions.*?</small>','<small>'+note+'</small>',s)
 assert 'id="scenario"' in s
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Original','inline')
 build('Review','control')
 build('Revision','revised')

