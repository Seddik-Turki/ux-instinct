"""Independent browser tabs with intentionally delayed cross-tab event delivery."""
from parallel_edits import *
def run_case(tab):
 first=tab()
 # Delay storage notifications in the second tab. All storage reads still see current values.
 other=tab()
 other.add_init_script("""(()=>{
 const held=[];
 let hold=true;
 window.addEventListener('storage',e=>{if(hold){e.stopImmediatePropagation();held.push(e)}},true);
 window.resumeNotices=()=>{hold=false;for(let e of held)window.dispatchEvent(e);return held.length}
 })()""")
 other.reload()
 other.wait_for_timeout(350)
 edit(other).focus()
 write(first,edit(first),'Teal 631. ')
 first.wait_for_timeout(2000)
 r={'confirmed':'Teal 631' in value(edit(tab())),'seen':'Teal 631' in value(edit(other))}
 if not r['confirmed']:return r
 write(other,edit(other),' Lemon 945.',False)
 other.wait_for_timeout(1950)
 def status():
  fresh=value(edit(tab()))
  return dict(prefix='Teal 631' in fresh,suffix='Lemon 945' in fresh,first_local='Teal 631' in value(edit(first)),second_local='Lemon 945' in value(edit(other)),warn=bool(re.search(r'conflict|merge|another tab|elsewhere|newer|out of date|overwrit|changed externally',other.locator('body').inner_text(),re.I)))
 r['before']=status()
 r['events']=other.evaluate('window.resumeNotices()')
 other.wait_for_timeout(900)
 r['after']=status()
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('margin-*.html')):
   dest=here/(f.stem+'-delayed-events.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   with application(b,f,1280) as (tab,errors):
    try:r=run_case(tab)
    except Exception as e:r={'unclear':str(e)[:120]}
    r['errors']=errors
    print(f.stem,r,flush=True)
    dest.write_text(json.dumps(r,indent=2))
  b.close()
