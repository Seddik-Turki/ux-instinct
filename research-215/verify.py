from focus import *
views=[]
s=get(parent/'check_sequence.py')
s='checks=[]'+s.split('checks=[]')[1]
s=s.replace('213/','215/').replace('range(4):','range(1):').replace('from samples import samples','pass').replace('==2752','==48')
s=s[:s.index('    for mode in')]+"""    for mode in ['scopelist','scopecanvas','scopeclick']:
     p.select_option('#method',mode)
"""+s[s.index('     for t in range'):]
exec(s)
s=get(parent/'live.py').replace('213/','215/').replace('range(4):','range(1):')
sys.argv=['live.py','Review']
exec(s)
assert len(rows)==4 and all(t['match'] for t in rows)
