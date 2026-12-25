import sys
sys.path.insert(0,'../research-358/release')
from package import route as r
q='Build Backlot, a 3D set design workspace for three productions. For each production, drag props across the floor, orbit the camera, edit the script and chat with the director. Include an offline switch and localStorage.'
m=set()
print(r.plan(q,matched=m),m)
print(r.guidance(q,True))
