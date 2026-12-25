from repair import *
s=get(base/'verify.py').replace('from compare import *','from repair import *').replace('319/Review','322/Review').replace('range(4)','range(1)')
s=s.replace("n=key+('-nudge' if j==side else '-control')","n=name")
s=s.replace("native=read(lab/(n+'.chat.json'))","native=read(lab/(('updated' if j==side else n)+'.'+str(width)+'.json'))")
s=s.replace('    assert not errors,errors',"""     p.click('[data-reopen='+label+']')
     p.wait_for_timeout(1340)
     act(a,n,'home')
     assert value(field(a,n,'chat'))==native['fresh']
    assert not errors,errors""")
exec(s)
