from pathlib import Path
base=Path('../research-101')
s=(base/'review.py').read_text(encoding='utf8').replace('101','104')
s="""from pathlib import Path
import os,sys
here104=Path.cwd()
os.chdir('../research-101')
sys.path.insert(0,str(Path.cwd()))
"""+s
s=s[:s.index('modes=')]+"""modes={'fresh':'Fresh start','stale':'One draft · two tabs','repeat':'Two intentional sends'}
"""+s[s.index('def pairs'):]
s=s[:s.index(' folder=')]+""" return read(here104/'outputs'/(f.stem+'.'+case))
def label(f,case):
 if case=='fresh':return ''
 d=result(f,case)
 if 'issue' in d:
  assert f.stem=='cue-sol-control' and 'AssertionError' in d['issue']
  return 'No replay. The Offline switch reset. Try the live demo below.'
 if not d['eligible']:return 'The second tab opened without the draft. Only the first send ran.'
 if case=='stale':return 'The second tab still offered Send. The test retried it.' if d['retry'] else 'The second tab no longer offered the same send.'
 return 'The same text was typed again after reopening.'
"""+s[s.index('def build'):]
s=s.replace("result(f,case)['saved']","result(f,case).get('saved',[])")
s=s[:s.index("  task=")]+"""  task='Check Moon Hotel. One draft should leave one copy of Saffron 681 after reconnecting. Two intentional sends should leave two. The composer should be empty and nothing should appear in Glass Garden. Check the status above each demo before judging.'
"""+s[s.index('  records.append'):]
s=s.replace('states=states,task=task','states=states,task=task,info=[{case:label(f,case) for case in modes} for f in pair]').replace("(work/(page", "(here104/(page")
s=s.replace(" s=re.sub",''' s=s.replace('s.append(f);',"""const status=document.createElement('p');status.textContent=r.info[i===sides[index]?1:0][scenario];status.style.cssText='font-size:14px;margin:6px 0';s.append(status,f);""")
 s=re.sub''').replace('Confirmed text snapshots were taken while the cursor was still in the field.','When offline mode failed the fresh demo appears with an explanation.')
Path('review104.py').write_text(s,encoding='utf8')
q=(base/'qa.py').read_text(encoding='utf8').replace('101','104').replace('from review import','from review104 import').replace('(work/','(here104/')
q=q[:q.index("      if mode in ('note'")]+"""      assert p.locator('#panels > section').nth(j).locator('p').last.inner_text()==label(selected,mode)
      if 'issue' in state:assert snap(frame)[1:]==['',0,0]
      else:
       assert snap(frame)==state['moon'],(selected.stem,snap(frame),state['moon'])
       t.elem(frame,'glass').click()
       p.wait_for_timeout(320)
       assert snap(frame)==state['glass']
"""+q[q.index('     else:assert not t.msg'):]
Path('qa.py').write_text(q,encoding='utf8')
Path('ballot_test.py').write_text((base/'ballot_test.py').read_text().replace('101','104'))
