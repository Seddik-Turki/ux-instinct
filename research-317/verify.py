from repair import *
base=lab.parent/'research-316'
exec(get(base/'note.py').replace("Path('verify.py')","(base/'verify.py')").replace("exec(s)",""))
s=s.replace('from compare import *','from repair import *').replace('316/Review','317/Review').replace('range(4)','range(1)')
s=s.replace("n=key+('-nudge' if j==side else '-control')","n='show2-sol-nudge'")
s=s.replace("native=read(lab/(n+'.note.json'))","native=read(lab/(('updated' if j==side else n)+'.'+str(width)+'.json'))")
s=s.replace('    assert not errors,errors',"""     p.click('[data-reopen='+label+']')
     p.wait_for_timeout(1340)
     act(a,n,'home')
     assert value(field(a,n,'note'))==native['fresh']
    assert not errors,errors""")
exec(s)
