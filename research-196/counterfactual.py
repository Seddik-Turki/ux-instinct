from pathlib import Path
import sys
sys.path.append(str(Path('../research-195').resolve()))
from transfer import *
name='show1-sol-nudge'
orig=out/(name+'.html')
meta=matches(orig)
s=get(orig)
i=s.index('      views.set(project, field);')
j=s.index('    project = nextProject;',i)
s=s[:i]+"""      const nextField = field.cloneNode(false);
      nextField.value = nextInitial;
      field.replaceWith(nextField);
      field = nextField;
      bind(field);
    }
"""+s[j:]
p=Path('replacement.html')
p.write_bytes(s.encode())
p.with_suffix('.json').write_text(json.dumps(dict(output=sha(p.read_bytes()),derivedFrom=meta['output'],purpose='Diagnostic only. Not a model generation.')))
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
exec(get(root/'departure.py').split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in [*modes,'handoff','departure']:
  for rep in range(2):
   dst=Path('diagnostic-'+mode+str(rep)+'.json')
   if dst.exists():continue
   with application(b,p,1280) as (tab,errors):
    r=dict(errors=errors,source=sha(p.read_bytes()))
    try:
     if mode=='handoff':run_trial(tab,name,r)
     elif mode=='departure':departure(tab,name,r)
     else:run(tab,name,r,mode)
    except Exception as e:r['issue']=repr(e)[:160]
    dst.write_text(json.dumps(r))
    print(mode,rep,r.get('pass'),r.get('issue'),flush=True)
 b.close()
