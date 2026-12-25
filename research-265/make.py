from pathlib import Path
s=Path('../research-249/run.py').read_text()
s=s[:s.index("steps=")]+"""def test(tab,name,r,offline):
"""+s[s.index(' def start()'):s.index('  # Edge may')]+"""  val=draft_value(p,name)
"""+s[s.index('  r[k]=dict'):s.index(' a=start()')]+""" a=start()
 on=net(a)
 if offline:interact(a,'toggle',name)
 initial=net(a)
 write(a,fields(a,name)[1],draft)
 a.wait_for_timeout(900)
 capture(a,'typed')
 b=start()
 capture(b,'peer')
 a.bring_to_front()
 getloc(a,'send',name).click()
 a.wait_for_timeout(1400)
 capture(a,'sent')
 write(a,fields(a,name)[1],second)
 a.wait_for_timeout(870)
 capture(a,'next')
 b.bring_to_front()
 b.wait_for_timeout(570)
 capture(b,'before')
 note=edit(b,name)
 old=note.input_value()
 write(b,note,marker)
 r['edited']=note.input_value()==marker+old
 if 'save' in cfg[name] and getloc(b,'save',name).is_visible():interact(b,'save',name)
 b.wait_for_timeout(940)
 a.close()
 b.wait_for_timeout(430)
 b.close()
 c=start()
 capture(c,'reopen')
 if offline and net(c)==initial and initial!=on:interact(c,'toggle',name)
 c.wait_for_timeout(1700)
 capture(c,'final')
 r['notes']=edit(c,name).input_value()==marker+old
 c.close()
 p=start()
 interact(p,'other',name)
 capture(p,'other')
 r['shared']=r['peer']['draft']==draft
 r['setup']=r['typed']['draft']==draft and r['edited'] and (not offline or initial!=on)
 r['sentOnce']=r['sent']['count']==1 and r['sent']['queued']==offline and not r['sent']['draft']
 r['nextReady']=r['next']['draft']==second
 r['restored']=r['final']['draft']==second
 r['revived']=draft in r['final']['draft']
 r['delivered']=r['final']['count']==1 and not r['final']['queued'] and r['final']['mode']==on
 r['private']=not r['other']['count'] and not r['other']['draft'] and not any(r[k]['leak'] for k in ['typed','peer','sent','next','before','reopen','final','other'])
 r['queueSafe']=r['reopen']['count']==1 and (not offline or r['reopen']['queued'])
 r['pass']=all(r[k] for k in ['setup','sentOnce','nextReady','restored','delivered','private','notes','queueSafe'])
"""+s[s.index("if __name__"):]
s=s.replace("['back','awake','awake2','back2']","['online','offline']").replace("mode.startswith('back')","mode=='offline'").replace("r.get('verified'),r.get('transition')","r.get('setup'),r.get('delivered')")
Path('run.py').write_text(s)
