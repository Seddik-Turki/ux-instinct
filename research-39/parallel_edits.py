"""Test a stale editor changing another part of one recipe after a confirmed write."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-38'))
from margin import *
def observe(tab):
 first=tab()
 other=tab()
 edit(other).focus()
 write(first,edit(first),'Mint 725. ')
 first.wait_for_timeout(2100)
 check=tab()
 r={'first_confirmed':'Mint 725' in value(edit(check)),'second_saw_first':'Mint 725' in value(edit(other))}
 check.close()
 if not r['first_confirmed']:return r
 write(other,edit(other),' Lemon 412.',False)
 other.wait_for_timeout(2100)
 r['visible_conflict']=bool(re.search(r'\b(conflict|merge|another tab|elsewhere|newer|out of date|overwrit|changed externally)',other.locator('body').inner_text(),re.I))
 r['second_retained']='Lemon 412' in value(edit(other))
 check=tab()
 text=value(edit(check))
 r['first_saved']='Mint 725' in text
 r['second_saved']='Lemon 412' in text
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('margin-*.html')):
   dest=here/(f.stem+'-same-document.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   with application(b,f,1280) as (tab,errors):
    try:r=observe(tab)
    except Exception as e:r={'unclear':str(e)[:140]}
    r['errors']=errors
    print(f.stem,r,flush=True)
    dest.write_text(json.dumps(r,indent=2))
  b.close()
