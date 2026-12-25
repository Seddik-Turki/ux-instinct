from pathlib import Path
prev=Path('../research-92')
s=(prev/'replay.py').read_text(encoding='utf8')
s=s.replace('def build():',"""def build(page,base):""").replace("files=[out/(name+'-'+a+'.html') for a in ('control','candidate')]","files=[root.parent/'research-92/outputs'/(name+'-'+base+'.html'),out/(name+'-mixed.html')]")
s=s.replace("if mode=='fresh':return []","if mode=='fresh':return []\n if mode in ('occupied','sent','reverse'):return read(out/(f.stem+'.'+mode))['saved']")
s=s.replace("'transfer','reconnect'","'transfer','occupied','sent','reverse','reconnect'").replace("id=name,","id=name+'-'+base,").replace("'92-v1'","'93-'+page+'-v1'").replace('Round 92 · Cuehouse',"Round 93 · Cuehouse · '+page+'").replace("'round92.csv'","'round93-'+page+'.csv'").replace("root/'Review.html'","root/(page+'.html')").replace(":build()",":\n build('Review','control')\n build('Revision','candidate')")
s=s.replace('Candidate on ','Revised on ').replace('trial,model,candidate','trial,model,revised')
s=s.replace('Compare After reconnect attempt.',"In Existing draft, Glass Garden should still say Local 633. In Reverse switch, Moon Hotel should be empty. In After send, Moon Hotel should contain one Fern 905 message with an empty composer. Compare After reconnect attempt.")
s=s.replace('<option value="offline">','<option value="occupied">Existing draft</option><option value="reverse">Reverse switch</option><option value="sent">After send</option><option value="offline">')
Path('replay.py').write_text(s,encoding='utf8')
s=(prev/'qa.py').read_text()
s=s.replace(" for w in [1280,390]:"," page=sys.argv[1]\n for w in [1280,390]:").replace("'/92/Review'","'/93/'+page").replace("['control','candidate']","['candidate' if page=='Revision' else 'control','mixed']").replace("f=out/(stem+'.html')","base=root if arm=='mixed' else root.parent/'research-92'\n     f=base/'outputs'/(stem+'.html')").replace("cfg=read(root/","cfg=read(base/").replace("'transfer','offline'","'transfer','sent','occupied','reverse','offline'")
s=s.replace("     if mode=='transfer':","""     if mode in ('sent','occupied','reverse'):
      frame.locator(cfg['glass' if mode=='occupied' else 'moon']).click()
      p.wait_for_timeout(300)
      expected=read(out/(stem+'.'+mode))['reopen']
      assert composer.input_value()==expected['chat'],(stem,w,mode,composer.input_value(),expected)
     if mode=='transfer':""")
Path('qa.py').write_text(s)

