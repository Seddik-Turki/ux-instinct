from twins import *
data=[]
for path in [root.parent/'actions',root]:
 f=path/'pilot/dispatch-sol-skill.html'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 src=wrap(f.read_text(encoding='utf8'))
 data.append(re.sub(r'<script>.*?</script>',lambda m:bridge.replace('store=new Map()','store=new Map(__SEED__)'),src,count=1,flags=re.S))
s=(base/'twins.template.html').read_text(encoding='utf8')
s=s.replace('Plotline','Cue').replace('One film, two tabs','A message from an older tab').replace('two-tabs.csv','cue-replay.csv').replace('trial,skill,vote','trial,v2102,vote').replace('Skill on ','2.10.2 on ')
s=re.sub('<p>Both tabs.*?</p>',"""<p>In tab 1, schedule <b>Lights up</b> for later. Once it appears below, send <b>Ready</b> to Sound from tab 2. Did the scheduled post survive?</p>
<details><summary>Try canceling a message</summary><p>Restart the version. Schedule a message in tab 1. Reopen tab 2 with its button. Now cancel the message in tab 1, then send from tab 2. Check whether the canceled post returns.</p></details>""",s)
s=re.sub('<footer>.*?</footer>','<footer><p>Both versions use the skill. Compare the original checks with the revised checks. The frames simulate shared storage and relay writes asynchronously. Wait for the saved list before switching tabs. Reopening a tab discards unsaved text in that tab. Reloading the page clears all data. Use fictional messages only.</p></footer>',s)
s=s.replace('el.hidden=true;', 'el.hidden=true;el.saved=new Map();').replace('Saved entries will appear here after you save.','New posts and scheduled messages will appear here.')
s=s.replace("frame.srcdoc=apps[i===skill?1:0];section.append(frame)", """const source=apps[i===skill?1:0];
 function reopen(){frame.srcdoc=source.replace('__SEED__',()=>JSON.stringify([...el.saved]).replaceAll('<','\\\\u003c'))}
 const again=document.createElement('button');again.textContent='Reopen tab '+(t+1);again.onclick=reopen;again.style.marginBottom='8px';section.append(again);reopen();section.append(frame)""")
s=s.replace('frames[1-sender].contentWindow','group.saved.set(d.k,d.v);frames[1-sender].contentWindow')
s=s[:s.index(' if(!Array.isArray(rows))')]+"""
 if(!Array.isArray(rows.queue)||!Array.isArray(rows.messages))return;
 const out=group.querySelector('aside');out.replaceChildren();
 for(let [label,values] of [['Scheduled',rows.queue],['Latest posts',rows.messages.slice(-2)]]){
  const title=document.createElement('b');title.textContent=label+' · '+values.length;out.append(title);
  for(let row of values){let line=document.createElement('div');line.textContent=row.ch+' — '+row.text;out.append(line)}
 }
"""+s[s.index('\n }\n});\n$(\'#trial\')'):]
(root/'Cue-tabs.html').write_text(s.replace('__APPS__',json.dumps(data).replace('<',r'\u003c')),encoding='utf8')

