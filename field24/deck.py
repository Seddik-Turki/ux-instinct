from trial import *
def safe(v):return json.dumps(v,ensure_ascii=False).replace('<',r'\u003c')
def pagecode(uid,offline=True):
 raw=P('runs',uid+'.html').read_bytes()
 assert digest(raw)==json.loads(read(P('runs',uid+'.json')))['sha']
 doc=raw.decode()
 shim=read('offline.js') if offline else """if(location.hash==='#reset'){localStorage.clear();sessionStorage.clear();history.replaceState(null,'','/')}"""
 head="""<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; media-src data: blob:; font-src data:; connect-src 'none'; form-action 'none'; base-uri 'none'"><script>"""+shim+'</script>'
 tag=re.search(r'<head(?:\s[^>]*)?>',doc,re.I)
 if tag:return doc[:tag.end()]+head+doc[tag.end():]
 return '<!doctype html>'+head+re.sub(r'<!doctype html>','',doc,flags=re.I)
def mapping():
 d={j['id']:j for j in jobs()}
 return {'base|'+k:[dict(id=uid,arm=d[uid]['arm']) for uid in v] for k,v in json.loads(read('pairs.json')).items()}
def render(ports=None):
 pairs=mapping()
 pages={} if ports else {j['id']:pagecode(j['id']) for j in jobs()}
 return read('shell.html').replace('PAIRS_HERE',safe(pairs)).replace('BRIEFS_HERE',safe({k:wrapper+v for k,v in cases.items()})).replace('PORTS_HERE',safe(ports)).replace('PAGES_HERE',safe(pages))
if __name__=='__main__':
 verify()
 P('Compare.html').write_text(render(),encoding='utf8')
