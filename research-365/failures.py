from pathlib import Path
import ast
def edit(name,pairs):
 f=Path(name+'.py')
 s=f.read_text(encoding='utf8')
 for a,b in pairs:
  assert s.count(a)==1,(name,a)
  s=s.replace(a,b)
 ast.parse(s)
 f.write_text(s,encoding='utf8')
s=Path('compare.py').read_text(encoding='utf8')
steps=s.split('for step in ')[1].split(':')[0]
assert len(ast.literal_eval(steps))==27
edit('check',[(" d=readv(f,'test')",f""" if cfg[f.stem].get('fatal'):
  v=read(f.with_suffix('.startup'))
  assert v['source']==matches(f)['output'] and v['blocked'] and v['errors']==[cfg[f.stem]['fatal']]
  return dict.fromkeys({steps},'The app stopped during startup. This is the original screen. This step could not run.')
 d=readv(f,'test')""")])
edit('compare',[("if cfg[f.stem].get('broken') and '.' in step:","if cfg[f.stem].get('fatal') or cfg[f.stem].get('broken') and '.' in step:")])
edit('audit',[(" for w in [320,390,600,768,1280]:", """ r['started']=not cfg[f.stem].get('fatal')
 if not r['started']:
  assert len(describe(f))==27
  for w in [320,390,600,768,1280]:
   v=read(f.with_suffix('.'+str(w)))
   assert v['source']==meta['output'] and v['errors']==[cfg[f.stem]['fatal']]
   r['fit'+str(w)]=not(v['layout']['hits'] or v['layout']['overflow'])
  return r
 for w in [320,390,600,768,1280]:""")])
edit('steps_test',[("if cfg[key].get('broken') and '.' in w:","if cfg[key].get('fatal') or cfg[key].get('broken') and '.' in w:"),("assert not errors,errors","assert all(x in [v.get('fatal') for v in cfg.values()] for x in errors),errors")])
edit('live_tab',[("   for k in ['note','chat']:", """   if cfg[n].get('fatal'):
    z.locator('#chat-tab').click()
    assert not z.locator('#message').is_visible()
    assert all(v==cfg[n]['fatal'] for v in errors)
    errors.clear()
    q.close()
    results.append([i,label,'startup failure reproduced'])
    continue
   for k in ['note','chat']:""")])

