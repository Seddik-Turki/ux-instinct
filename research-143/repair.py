from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-139').resolve()))
from common import *
original=out/'show1-astra-nudge.html'
matches(original)
s=get(original)
a=s.index('$("draft").addEventListener("compositionstart"')
b=s.index('$("compose").addEventListener("submit"',a)
s=s[:a]+"""function connectDraft(){
"""+s[a:b]+"""}
connectDraft();
"""+s[b:]
old='    applyDraft(currentDraft(batchAtSend));'
assert s.count(old)==1
s=s.replace(old,"""    const fresh = field.cloneNode(false);
    fresh.value = "";
    field.replaceWith(fresh);
    connectDraft();
    applyDraft(currentDraft(batchAtSend));""")
old='  field.focus();'
a=s.index(old,s.index('function sendCurrent()'))
s=s[:a]+'  $("draft").focus();'+s[a+len(old):]
Path('Glasshouse-repair.html').write_text(s,encoding='utf8')

Path("Glasshouse-repair.json").write_text(json.dumps(dict(output=sha(Path("Glasshouse-repair.html").read_bytes()),source=sha(original.read_bytes()),diagnostic=True)))
