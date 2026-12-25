from common import *
failed={'show2-sol-nudge':'9fcb47210bac9534cd1398667a0877a05585b1a84435ad7a33cbf32dc8cd6f88'}
def unavailable(name):
 if name not in failed:return False
 f=out/(name+'.html')
 assert matches(f)['output']==failed[name]
 for width in [320,390,600,768,1280]:
  d=read(f.with_suffix('.'+str(width)))
  assert d['source']==failed[name] and d['errors']==['Missing } in template expression']
 return True
def still(f):
 assert unavailable(f.stem)
 raw=get(f)
 a=re.findall(r'<script[^>]*>.*?</script>',raw,re.S)
 assert len(a)==1 and 'longDayFormat.format(printDay(book)))}' in a[0]
 banner='<div id="startupFailure" role="status" style="position:fixed;z-index:2147483647;left:8px;right:8px;bottom:8px;padding:12px;background:#332718;color:white;border-radius:6px;font:15px/1.4 system-ui">This version could not start. A script error disabled the controls. Only the original layout is available.</div>'
 return render(raw.replace(a[0],banner))
