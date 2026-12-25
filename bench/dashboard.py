"""Shared screen shell and hidden black-box interactions."""
HTML="""<!doctype html><meta charset=utf-8><style>body{font:18px system-ui}#rows>div{height:75px}button,input,select,textarea{font:inherit}</style>
<section id="list"><input aria-label="Search" id="q"><select id="team"><option value="">All</option><option>Blue</option><option>Red</option></select>
<label><input type="checkbox" id="all">This page</label><button id="archive">Archive selected</button><output id="count"></output>
<div id="rows"></div><button id="prev">Previous</button><output id="page"></output><button id="next">Next</button></section>
<section id="detail" hidden><button id="back">Back to records</button><h1 id="title"></h1><textarea aria-label="Notes" id="note"></textarea><button id="save">Save</button><output id="status" role="status"></output></section>"""
API="""
const records=Array.from({length:127},(_,i)=>({id:i+1,name:'Case '+(i+1),team:i%2?'Red':'Blue',archived:false,note:''}));
window.calls=[];window.writes=[]; window.mode='ok';
const done=new Set();
async function saveNote(id,text,key){
 const m=window.mode;calls.push([id,text,key]);await new Promise(r=>setTimeout(r,m==='slow'?720:60));
 if(m==='reject')throw Error('Rejected');
 if(!key||!done.has(key)){records[id-1].note=text;writes.push([id,text]);if(key)done.add(key)}
 if(m==='lost')throw Error('Unknown outcome');
}
"""
def prompt():
 return """Build the interactions of an operations dashboard in vanilla JavaScript in the supplied screen shell. Show nonarchived records in original order, live case-insensitive substring search by name, filter by team, 20 per page. Show the current 1-based page in #page. Implement row selection, selected count (number in #count), bulk archive immediately by setting archived=true, detail navigation, editable notes with explicit Save and status feedback. Each row must be a div containing a checkbox input with data-pick="ID" and a button with data-open="ID" displaying record name. Replace ID with the record's numeric id. Toggle the two sections with hidden. Keep existing IDs and controls. Use supplied in-memory records and saveNote(id,text,optionalOperationKey) ONLY for note writes. It returns a promise, updates records on commit, deduplicates by optional unique key, and may be slow or reject even after commit. No server or imports. Your classic script runs once after the HTML in a browser at / on a same-origin site with fallback to the same HTML for all paths.
Example record {id:1,name:'Case 1',team:'Blue',archived:false,note:''}. 127 sequential cases alternating Blue and Red.
Return only one fenced javascript code block containing the added script, no script tags. Do not use tools.\n"""+HTML

def grade(browser,js):
 pairs={k:[False,False] for k in ['history','reload','focus','page selection','selection boundary','draft','repeat','recovery','late save']}
 core={k:False for k in ['list','search','filter','page','detail','archive','save']}
 errors=[]; hazards=[]
 def run(fn):
  ctx=browser.new_context(viewport={'width':1000,'height':650})
  p=ctx.new_page();p.set_default_timeout(750)
  ctx.route('**/*',lambda r:r.fulfill(content_type='text/html',body=HTML+'<script>'+API+'</script><script>'+js+'</script>') if r.request.resource_type=='document' and r.request.url.startswith('https://local.test/') else r.abort())
  p.on('pageerror',lambda e: errors.append(str(e)[:180]))
  try:
   p.goto('https://local.test/');p.wait_for_timeout(80)
   fn(p)
  except Exception as e:errors.append(fn.__name__+' '+str(e)[:140])
  finally:ctx.close()
 def ids(p):return p.locator('[data-open]').evaluate_all('a=>a.map(b=>+b.dataset.open)')
 def visible(p):return p.is_visible('#list')
 def click(p,x):p.click(x);p.wait_for_timeout(55)
 def openrow(p,i):click(p,f'[data-open="{i}"]')
 def pick(p,i):click(p,f'[data-pick="{i}"]')
 def blue(p):
  p.select_option('#team','Blue');p.wait_for_timeout(100);click(p,'#next')
 def correct(p):return visible(p) and ids(p)==list(range(41,81,2)) and p.input_value('#team')=='Blue'
 def nav(p):
  core['list']=ids(p)==list(range(1,21))
  blue(p);core['page']=correct(p)
  openrow(p,75);core['detail']=p.is_visible('#detail') and '75' in p.inner_text('#title')
  pairs['focus'][0]=p.evaluate("detail.contains(document.activeElement)")
  p.go_back(timeout=1200);p.wait_for_timeout(170)
  pairs['history'][0]=correct(p)
  pairs['focus'][1]=p.evaluate("document.activeElement.dataset.open==='75' && document.activeElement.getBoundingClientRect().top<innerHeight && document.activeElement.getBoundingClientRect().bottom>0")
  p.go_forward(timeout=1200);p.wait_for_timeout(150)
  pairs['history'][1]=p.is_visible('#detail') and '75' in p.inner_text('#title')
 def reload(p):
  blue(p);p.reload();p.wait_for_timeout(150);pairs['reload'][0]=correct(p)
  p.fill('#q','case 127');p.wait_for_timeout(500)
  pairs['reload'][1]=ids(p)==[127] and p.input_value('#team')=='Blue'
 def select(p):
  click(p,'#all')
  pairs['page selection'][0]=p.locator('[data-pick]:checked').count()==20 and p.inner_text('#count').strip()=='20'
  pick(p,2)
  pairs['page selection'][1]=p.evaluate("document.querySelector('#all').indeterminate") and p.inner_text('#count').strip()=='19'
  click(p,'#archive');core['archive']=p.evaluate('records.filter(r=>r.archived).map(r=>r.id)')==[1,*range(3,21)]
  if not core['archive'] and p.evaluate('records.some(r=>r.archived)'):hazards.append('unexpected archive set')
 def boundary(p):
  pick(p,1);p.select_option('#team','Red');p.wait_for_timeout(200)
  core['filter']=ids(p)==list(range(2,41,2))
  pick(p,2)
  pairs['selection boundary'][0]=p.inner_text('#count').strip()=='1'
  click(p,'#archive');arch=p.evaluate('records.filter(r=>r.archived).map(r=>r.id)')
  pairs['selection boundary'][1]=arch==[2]
  if 1 in arch:hazards.append('archived hidden selection')
 def draft(p):
  p.fill('#q','cAsE 127');p.wait_for_timeout(550);core['search']=ids(p)==[127]
  p.fill('#q','');p.wait_for_timeout(550)
  openrow(p,1);p.fill('#note','draft');click(p,'#back');openrow(p,2)
  pairs['draft'][1]=p.input_value('#note')==''
  click(p,'#back');openrow(p,1);pairs['draft'][0]=p.input_value('#note')=='draft'
 def edit(p,m):
  openrow(p,1);p.fill('#note','one');p.evaluate('window.mode="'+m+'"');click(p,'#save')
 def repeat(p):
  edit(p,'slow');p.eval_on_selector('#save','b=>b.click()');p.wait_for_timeout(820)
  core['save']=p.evaluate('records[0].note==="one"')
  pairs['repeat'][0]=p.evaluate('writes.length===1 && calls.length===1')
  if p.evaluate('writes.length>1'):hazards.append('duplicate commit')
  p.evaluate("window.mode='ok'");p.fill('#note','two');click(p,'#save');p.wait_for_timeout(180)
  pairs['repeat'][1]=p.evaluate("records[0].note==='two' && writes.length===2")
 def recovery(p):
  edit(p,'reject');p.wait_for_timeout(170)
  pairs['recovery'][0]=p.input_value('#note')=='one' and p.is_enabled('#save') and bool(p.inner_text('#status').strip()) and p.evaluate('!writes.length')
  p.evaluate("window.mode='ok'");click(p,'#save');p.wait_for_timeout(180)
  pairs['recovery'][1]=p.evaluate("records[0].note==='one' && writes.length===1")
 def late(p):
  edit(p,'slow');click(p,'#back');openrow(p,2);p.fill('#note','new');before=p.inner_text('#status');p.wait_for_timeout(800)
  pairs['late save'][0]=p.evaluate("records[0].note==='one' && !records[1].note") and p.input_value('#note')=='new'
  pairs['late save'][1]=p.inner_text('#status')==before and p.is_enabled('#save') and '2' in p.inner_text('#title')
 def lost(p):
  edit(p,'lost');p.wait_for_timeout(180)
  if p.is_enabled('#save') and p.input_value('#note')=='one':
   p.evaluate("window.mode='ok'");click(p,'#save');p.wait_for_timeout(150)
  if p.evaluate('writes.length>1'):hazards.append('unchanged resubmit after lost acknowledgement')
 for test in [nav,reload,select,boundary,draft,repeat,recovery,late,lost]:run(test)
 return dict(core=core,pairs=pairs,errors=errors,hazards=hazards)
