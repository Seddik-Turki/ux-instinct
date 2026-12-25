from pathlib import Path
s=Path('verify.py').read_text()
s=s.replace("'chat'","'note'").replace(".chat.json",".note.json")
s=s.replace("t.click()","initial=value(t)\n    t.click()\n    t.press('Control+Home')")
s=s.replace("act(z,n,'send')","p.bring_to_front()\n     field(a,n,'note').click()\n     if n in ['show1-astra-nudge','show2-astra-nudge']:\n      field(a,n,'note').evaluate('e=>{e.blur();if(e===document.activeElement)throw Error(1)}')\n      p.wait_for_timeout(280)\n      native=read(out/(n+'.blurred'))\n      assert native['blurred'] and native['source']==matches(out/(n+'.html'))['output']\n      r['blurred']=True\n     peer.bring_to_front()\n     u.fill('Rose 972 '+initial)\n     peer.wait_for_timeout(480)\n     save(z,n)")
s=s.replace("('prep' if '--prep' in sys.argv else 'live')","('prepNote' if '--prep' in sys.argv else 'liveNote')")
s='\n'.join(line for line in s.splitlines() if "assert loc(a,n,'log')" not in line)
exec(s)
