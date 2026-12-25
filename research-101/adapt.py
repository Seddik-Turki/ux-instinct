from pathlib import Path
for file in ['qa.py','review.py','ballot_test.py','pack.py']:
 s=Path('../research-100',file).read_text(encoding='utf8').replace('100','101').replace('bound','durable').replace('delta','bound')
 s=s.replace("'Two separate sends'}","'Two separate sends','restart':'Both rooms · fresh session','clear':'First draft cleared'}").replace('each message once.', 'each message once. In Both rooms, look for Saffron in Moon Hotel and Opal in Glass Garden. First draft cleared repeats that test after removing Saffron if both drafts were available.').replace("folder=prior/'outputs' if case in ['split','send'] and not f.stem.endswith('durable') else out99","""folder=work/'outputs'
 if case not in ('restart','clear') and not f.stem.endswith('durable'):
  folder=(prior if f.stem.endswith('control') and case in cases else recent)/'outputs'""")
 s=s.replace('     else:assert not t.msg',"""       if mode in ('restart','clear'):
        t.elem(frame,'glass').click()
        p.wait_for_timeout(330)
        assert snap(frame)==state['views'][1],(selected.stem,width,mode,snap(frame),state['views'][1])
     else:assert not t.msg""")
 s=s.replace("if name.endswith(('isolated','scoped'))","if not name.endswith(('control','bound','durable'))").replace("else prior)","else recent)").replace("for case in cases:\n  d=read((work if arm=='durable' else recent)/'outputs'/(name+'.'+case))","for case in cases+['restart','clear']:\n  d=result(f,case)").replace("==56","==72").replace("2.17.9","2.17.10").replace("'audit.json'","'restart.py'").replace("'audit.py'","'review.py','ballot_test.py','pack.py'")
 Path(file).write_text(s,encoding='utf8')
