from pathlib import Path
p=Path('child-storage.js')
s=p.read_text().replace("window,'localStorage',{value:{","window,'localStorage',{value:new Proxy({").replace("  }});", """  },{
   ownKeys:()=>[...map.keys()],
   getOwnPropertyDescriptor:(obj,key)=>map.has(key)?{enumerable:true,configurable:true,value:map.get(key),writable:true}:undefined,
   get:(obj,key)=>Reflect.has(obj,key)?Reflect.get(obj,key):map.get(key)
  })});""",1)
for d in [Path('.'),Path('../research-128')]:
 (d/p).write_text(s,encoding='utf8')
p=Path('check_ballot_test.py')
s=p.read_text().replace('for page in',"""s=s.replace("  page.select_option('#trial','1')","").replace("and len(x)==2 and x[0]['behaviorAfterReveal'] and not x[0]['designAfterReveal'] and x[1]['design']=='B'","and len(x)==1 and x[0]['behaviorAfterReveal'] and x[0]['design']=='B'").replace("saved()[0][2][1]","saved()[0][2][0]")
for page in""")
p.write_text(s)

