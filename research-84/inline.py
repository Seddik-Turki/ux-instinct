"""Offline Signal Room experiment. Read a plain text brief on stdin and emit the short guidance only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'candidate'))
import route
def advice(brief):
 ids=route.select(brief)[0]
 if not ids:return ''
 stage=route.STAGE.split('Then, before finishing, load local interaction checks')[0]
 return (stage+'Then, before finishing, apply this when relevant. '+route.fallback(ids)
         +' Keep the focal point, hierarchy and usable alternatives intact.')
if __name__=='__main__':
 print(advice(sys.stdin.read()))
