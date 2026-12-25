from probe import *
def change(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def patch(m):
 src=files[m+'-revised']
 orig=matches(src)
 s=get(src)
 if m=='sol':
  s=change(s,'if(!pending){','if(!pending&&!composing){')
  s=change(s,'$("#send").disabled=!input.value.trim();','$("#send").disabled=composing||!input.value.trim();')
  s=change(s,'input.addEventListener("input",()=>{','''let composing=false, initial='';
input.addEventListener("compositionstart",()=>{
 initial=input.value;
 composing=true;
 $("#send").disabled=true;
});
input.addEventListener("compositionend",()=>{
 composing=false;
 if(input.value!==initial)saveEdit();else sync();
});
input.addEventListener("input",e=>{
 if(!composing&&!e.isComposing)saveEdit();
});
function saveEdit(){''')
  s=change(s,'!d.text.trim();\n});','!d.text.trim();\n}')
  s=change(s,'if(!d||!d.text.trim())return;', 'if(composing||!d||!d.text.trim())return;')
 else:
  s=change(s,"field.addEventListener('input', saveEdit);","""let initial='';
      field.addEventListener('input', e=>{ if(!composing&&!e.isComposing)saveEdit(); });""")
  s=change(s,"{ composing = true }","{ initial=field.value; composing = true }")
  s=change(s,"{ composing = false }","{ composing = false; if(field.value!==initial)saveEdit();else render() }")
 f=here/(m+'-fixed.html')
 f.write_bytes(s.encode())
 f.with_suffix('.json').write_text(json.dumps(dict(output=hashlib.sha256(f.read_bytes()).hexdigest(),source=orig['output'],manual=True,model=orig['model'],prompt=orig['prompt'])))
 return f
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for m in ('sol','astra'):
   f=patch(m)
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors,sha=matches(f)['output'])
    measure(tab,r)
    (here/(m+'-fixed.results')).write_text(json.dumps(r))
    print(m,r['visible'],r['stored'],r['final'],errors,flush=True)
    assert not errors and not r['visible'] and not r['stored'] and r['final'] and not r['leaked']
  browser.close()
