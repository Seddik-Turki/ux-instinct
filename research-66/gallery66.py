from measure import *
def build(page):
 replay=page in ['Replay','Retry']
 retry=page=='Retry'
 compare=page=='Compare'
 records=[]
 for kind in (['duplicate'] if retry else ['queue','duplicate'] if replay else ['fresh']):
  for model in ['sol','astra']:
   alias='relay-'+model
   apps=[];states=[]
   for arm in ['guided' if retry else 'prior' if compare else 'control','guided']:
    f=(root/'revision' if retry and apps else out)/(alias+'-'+arm+'.html')
    if not f.with_suffix('.json').exists() or not f.is_file():break
    meta=matches(f)
    if replay:
     state=read(f.with_suffix('.interleave'))[kind] if kind=='duplicate' else read(f.with_suffix('.offline'))['1280']
     if 'pairs' not in state:break
     states.append(state['pairs'])
    else:states.append([])
    apps.append(render(get(f)))
   if len(apps)==2:
    label,task=dict(fresh=('Relay','Write in Props. Try Shift+Enter, then Enter. Go offline, send another message and start a draft in Sound. Reopen this version and check both channels. Try sending the same short phrase twice on purpose.'),queue=('On reconnect','Someone tried sending Cedar 418 in Props while disconnected. A new draft called Willow 792 was started in Sound. Find both. Reconnect if necessary and check for duplicates.'),duplicate=('Same draft','Two tabs opened the same unfinished message. One sent Cedar 418 in Props and Willow 792 in Sound. The older tab tried Send without any typing. Check for missing messages and duplicates in both channels.'))[kind]
    records.append(dict(id=alias+'-'+kind,model=meta['model'],label=label+' · '+str(len(records)+1),task=task,apps=apps,saved=states))
 if not records:return
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','66-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 66 · '+page).replace('round58.csv','round66-'+page+'.csv')
 s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 description='Both sides used the portable skill. One had a revised recovery paragraph.' if compare else 'Both sides used the same starter. One had the portable skill and candidate project guide.'
 if retry:description='Both sides had the portable skill and a project guide. The candidate changes how drafts and sends share an ID.'
 if replay:description+=' Start from stored states captured in separate browser tests.'
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.',description).replace('Switching trials or restarting clears both apps.', 'Restart returns both apps to their initial states.')
 (root/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print(page,len(records))
if __name__=='__main__':
 for page in sys.argv[1:] or ['Review','Compare','Replay']:build(page)
