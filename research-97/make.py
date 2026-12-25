from pathlib import Path
src=Path('../research-96')
s=(src/'gallery96.py').read_text(encoding='utf8')
s=s.replace('def create():','def create(page,arm):').replace('files.items():','pairs(arm):').replace("k.replace('scoped','history')","k").replace("'96-v1'","'97-'+page+'-v1'").replace("Round 96","Round 97 · '+page+'").replace('round96.csv',"round97-'+page+'.csv").replace("Path('Review.html')","Path(page+'.html')").replace("One generated app and a hand-edited version share the same design.","Two unedited generations from the same brief. Rate appearance first.").replace("'__main__':create()","'__main__':create('Review','control');create('Revision','scoped')").replace('Isolated fields on','New guidance on')
Path('gallery97.py').write_text(s,encoding='utf8')
s=(src/'qa.py').read_text(encoding='utf8').replace('from commands import issue',"""from commands import issue
page=sys.argv[1]
arm='control' if page=='Review' else 'scoped'""").replace("48731/96/Review'","48731/97/'+page").replace('for i,name in enumerate(cfg):','for i,(name,pair) in enumerate(pairs(arm)):')
s=s[:s.index('    def field')]+"""    t.cfg=cfg[pair[int(iso)].stem]
    n,m=elem(frame,'note'),elem(frame,'msg')
"""+s[s.index('    n.wait_for()'):]
s=s.replace('    if iso:assert local and restored','    if iso:assert local==read(out/(pair[1].stem+".native"))["step0"]').replace("Path('qa.json')","Path('qa'+page+'.json')")
Path('qa.py').write_text(s,encoding='utf8')
Path('ballot_test.py').write_text(Path('../research-95/ballot_test.py').read_text().replace("95/","97/"))

