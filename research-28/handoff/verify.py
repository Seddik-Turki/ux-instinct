from museum import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for f in [out/'museum-astra-skill.html',out/'museum-astra-skill-retry.html']:
  if not f.exists():continue
  for w in [390,1280]:
   with load(b,f,w,touch=True) as (p,fr,errors):
    src=f.read_text(encoding='utf8')
    row=dict(attempt=f.stem,width=w,closing_script='</script>' in src.lower(),errors=errors)
    c=fr.locator('canvas').first
    names=fr.locator('.name')
    row['tree_buttons']=names.count()
    point=pixels(c) if c.count() else None
    row['visible_vessel']=bool(point)
    row['changed']=False
    if point and names.count()>=5:
     prior=c.evaluate('e=>e.toDataURL()')
     names.nth(3).click()
     p.wait_for_timeout(260)
     row['changed']=prior!=c.evaluate('e=>e.toDataURL()')
    row['rendered']=row['closing_script'] and bool(point) and row['tree_buttons']>=5 and not errors
    print(row,flush=True)
    rows.append(row)
 b.close()
 (root/'screen.json').write_text(json.dumps(rows,indent=2))

