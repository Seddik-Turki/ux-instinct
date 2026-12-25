from pathlib import Path
s=Path('../research-340/build.py').read_text()
patch=""" a='def _guidance(msg,inline=False,script=None):'
 assert s.count(a)==1
 s=s.replace(a,Path('rotation.py.txt').read_text(encoding='utf8')+a)
 a="  if scene and 'manipulation' in matched and matched & {'chat','outbox'}"
 assert s.count(a)==1
 s=s.replace(a,"""+repr("""  if scene and angular_edit(' '.join(msg.lower().split())):
   cue=angular_checks(matched,detail)
   if len(cue)<=LIMIT:return cue
""")+"""+a)
 data[k]=s.encode()
data['test_rotation.py']=Path('rotation.tests').read_bytes()
"""
s=s[:s.index(' a=')]+patch+s[s.index('for f in base'):]
Path('build.py').write_text(s.replace('340','342').replace('339','340').replace('336','339').replace('2.17.83','2.17.84').replace('2.17.82','2.17.83').replace('4debe97b2d69d0eb1e4f0f41d2653fc71a8f8144d6c31f06615a9a00369ac5c3','7a29417136df814efb90de663e94afd69563c1691eea9fc116b97ead1d2da435'))
