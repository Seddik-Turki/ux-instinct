import sys
from pathlib import Path
lab=Path.cwd()
base=lab.parent/'research-319'
sys.path.insert(0,str(base))
from workflow import *
name='show1-sol-nudge'
original=out/(name+'.html')
updated=lab/'updated.html'
if __name__=='__main__':
 source=matches(original)['output']
 raw=get(original)
 before='if (input.value !== record.text) input.value = record.text;'
 after="""if (input.value !== record.text) {
          if (chat) {
            const retired = input;
            const active = document.activeElement === retired;
            input = retired.cloneNode(false);
            input.defaultValue = '';
            input.value = record.text;
            bind(input);
            retired.replaceWith(input);
            if (active) input.focus({preventScroll:true});
          } else input.value = record.text;
        }"""
 assert raw.count(before)==1
 updated.write_text(raw.replace(before,after),encoding='utf8')
 updated.with_suffix('.json').write_text(json.dumps(dict(source=source,output=sha(updated.read_bytes()))))
 exec(get(base/'stale.py').split('from workflow import *')[1].split('with sync_playwright()')[0])
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [1280,390]:
   for f in [updated]:
    with application(b,f,w) as (tab,errors):
     r=dict(source=sha(f.read_bytes()),errors=errors,width=w)
     trial(tab,name,'chat',r)
     (lab/(f.stem+'.'+str(w)+'.json')).write_text(json.dumps(r))
     print(f.stem,w,r['redo'],r['fresh'],r['ok'],errors,flush=True)
  b.close()
