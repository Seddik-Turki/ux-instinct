from pathlib import Path
s=Path('alpha.py').read_text()
s=s.replace("Path.cwd()/'alpha'","Path.cwd()/'clip'")
a=s.index('   let clipped=false;')
b=s.index('  if(block>=1)',a)
s=s[:a]+"""   total++;
   for(let a=e;a&&a!==document.body;a=a.parentElement){
    const c=getComputedStyle(a),b=a.getBoundingClientRect();
    if((/^(hidden|clip)$/.test(c.overflowX)&&(r.left<b.left-1||r.right>b.right+1))||
       (/^(hidden|clip)$/.test(c.overflowY)&&(r.top<b.top-1||r.bottom>b.bottom+1))){
     block++;culprits.add(a.tagName+'.'+a.className);break;
    }
   }
  }
"""+s[b:]
s=s.replace('[(568,320),(667,375),(720,360),(390,640),(1280,860)]','[(568,320),(667,375),(720,360)]')
exec(s)
