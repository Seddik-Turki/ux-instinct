from pathlib import Path
def edit(file,pairs):
 p=Path(file);s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
edit('gallery_build.py',[
 ('def pair(f):',"""allm={'layout':allm.pop('layout'),'smoke':['start','typed','send','reload'],**allm}
sections.insert(1,('Editing and Send',['Open','Type in all fields','Try Send','Reload']))
def smokePath(f):
 if f.parent==out and f.stem.endswith('astra-nudge'):
  return root/('diagnostic' if f.stem.startswith('show1') else 'diagnostic2')/'original.json'
 return root/'smoke'/f.parent.parent.name/(f.stem+'.json')
def pair(f):"""),
 ("  if m!='layout':","""  if m=='smoke':
   path=smokePath(f);r=read(path)
   assert r['hash']==matches(f)['output']
  elif m!='layout' and base==root and n.endswith('astra-nudge'):
   reason='Startup error in editor' if n.startswith('show1') else 'Typing error left Send disabled'
   for k in seq:res[m+'.'+k]=(None,reason+' · Step unscored. See Editing and Send.')
   continue
  elif m!='layout':"""),
 ("    if m=='restart':","""    if m=='smoke':
     caption=f"Label {len(d['values'][0])} chars · Essay {len(d['values'][1])} chars · Draft {d['values'][2] or 'empty'} · Orbit 68 ×{d['copies']}"
    elif m=='restart':"""),
 ("base64.b64encode(x[0].read_bytes()).decode() for","base64.b64encode(x[0].read_bytes()).decode() if x[0] else '' for")])
edit('visual.js',[(" if(picture) img.src=", " img.hidden=!picture;\n if(picture) img.src=")])
for prefix in ['','rev_']:
 edit(prefix+'steps.py',[("=='layout.320'","=='smoke.reload'"),("     p.evaluate(\"document.getElementById", """     if not img:
      assert p.locator('#photo').is_hidden() and p.locator('#reading').inner_text()==reading
      continue
     p.evaluate("document.getElementById""")])
 edit(prefix+'live_tab.py',[("   locate(z,n,'send').click()", """   original=n.endswith('astra-nudge') and j==side
   button=locate(z,n,'send')
   disabled=button.is_disabled()
   if not disabled:button.click()"""),("   assert 'Gem 692!' in locate(z,n,'log').inner_text() and not val(locate(z,n,'chat')),(n,errors)\n   assert not errors,errors","""   sent='Gem 692!' in locate(z,n,'log').inner_text() and not val(locate(z,n,'chat'))
   if original:
    print('Original app',n,disabled,sent,[e[:90] for e in errors[:2]],flush=True)
    assert all(any(t in e for t in ['setSelectionRange','reading \'f\'','reading \'trim\'']) for e in errors),errors
   else:assert sent and not errors,(n,errors)""".replace("'reading 'f''","\"reading 'f'\"").replace("'reading 'trim''","\"reading 'trim'\"")),("results.append([i,label])","results.append([i,label,disabled,sent,errors])")])

