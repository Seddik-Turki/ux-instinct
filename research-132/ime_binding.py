from pathlib import Path
s=Path('ime_trace.py').read_text(encoding='utf8').replace("if not name.endswith('nudge'):continue","if name!='show1-astra-nudge':continue")
s=s.replace('    t.click()',"""    info=t.evaluate('''t=>{
     const native='oncompositionend' in document.createElement('textarea')
     let calls={property:0,listener:0}
     for(let k of ['compositionstart','compositionend']){
      const fn=t['on'+k]
      if(typeof fn!=='function')throw Error('No property handler')
      t['on'+k]=e=>{calls.property++;fn.call(t,e)}
      t.addEventListener(k,e=>{calls.listener++;fn.call(t,e)})
     }
     window.calls=calls
     return native
    }''')
    t.click()""")
s=s.replace('    p.reload()',"""    r['binding']=dict(native=info,calls=t.evaluate('t=>window.calls'))
    p.reload()""").replace("'.trace'","'.binding'")
exec(s)
