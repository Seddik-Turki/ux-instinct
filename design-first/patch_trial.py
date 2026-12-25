from staged import *
dest=P('patched')
dest.mkdir(exist_ok=True)
def trial(meta):
 key=meta.stem
 data=json.loads(meta.read_text(encoding='utf8'))
 model=data['model']
 task=data['task']
 src=(target/(key+'-before.html')).read_text(encoding='utf8').replace('Math.exp(-((x+.44)/.13)**2)','Math.exp(-1*((x+.44)/.13)**2)')
 (dest/(key+'-before.html')).write_text(src,encoding='utf8')
 ctx=route.deferred(task)
 args=ctx.split(' checks ')[-1].split(chr(96))[0].split()
 text=subprocess.check_output([sys.executable,'release/package/route.py','checks',*args],encoding='utf8').strip()
 assert text==route.select(task)[1]
 prompt='Return only a JSON array of exact text replacement pairs [[old,new],...] to apply sequentially to the supplied HTML file. Each old string must occur exactly once. Use short unique anchors. No tools or explanation.\nOriginal brief\n'+task+'\nExisting draft\n'+fence+'html\n'+src+'\n'+fence+'\nInteraction pass\n'+text
 answer=dest/(key+'.txt')
 if not answer.exists():
  with tempfile.TemporaryDirectory() as tmp:
   cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
   c=subprocess.run(cmd,cwd=tmp,input=prompt,encoding='utf8',capture_output=True,errors='replace',timeout=600)
   ev=[json.loads(l) for l in c.stdout.splitlines() if l.startswith('{')]
   answers=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
   answer.write_text(answers[-1],encoding='utf8')
 raw=answer.read_text(encoding='utf8')
 pairs=json.loads(raw[raw.index('['):raw.rindex(']')+1])
 for i,(old,new) in enumerate(pairs):
  if src.count(old)!=1:print(key,i,'mismatch',src.count(old),repr(old[:70]),flush=True);return
  src=src.replace(old,new,1)
 (dest/(key+'.html')).write_text(src,encoding='utf8')
 (dest/(key+'.json')).write_text(json.dumps(dict(model=model,task=task,context=ctx,checks=text),indent=2),encoding='utf8')
 print(key,len(pairs),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(trial,target.glob('*.json')))

