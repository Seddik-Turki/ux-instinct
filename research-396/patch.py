from pathlib import Path
s=Path('../research-393/candidate/route.py').read_text(encoding='utf8')
a=s.index('def constrained_turn(')
b=s.index('def angular_edit(',a)
t=s[a:b]
t=t.replace('view(?:port)?','view(?:port|point|er)?').replace('not|never','forbid(?:den|s)?|prohibit(?:ed|s)?|prevent(?:ed|s)?|illustration|diagram|film|not|never')
t=t.replace(' chunks=re.split',r''' # A degree value in an adjacent sentence needs its own motion or limit.
 travel=r'\b(?:travel|range|limits?|stops?|spans?|opens?|shuts?|folds?|swings?|tilts?|turns?|rotates?|goes from|runs from|through)\b'
 chunks=re.split''')
t=t.replace('   if re.search(ignore,clause)',r'''   # A fold angle distinguishes a physical map from a map viewport.
   if 'fold angle' in clause:clause=re.sub(r'\bmap\b','sheet',clause)
   if re.search(ignore,clause)''')
t=t.replace('rotate|swing|lift','rotate|swings?|lift')
t=t.replace('if re.search(degrees,nearby) or re.search(pivot,nearby):return True', '''if re.search(pivot,nearby):return True
    if re.search(degrees,nearby) and (nearby==part or re.search(travel,nearby)):return True''')
s=s[:a]+t+s[b:]
s=s.replace("neither|cannot|never|forbid|prevent|do not allow","neither|cannot|never|forbid(?:den|s)?|prohibit(?:ed|s)?|illustration of|diagram of|prevent|do not allow")
Path('candidate/route.py').write_text(s,encoding='utf8')

