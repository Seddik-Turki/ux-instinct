from pathlib import Path
exec(Path('note.py').read_text().replace('exec(s)',''))
s=s.replace('range(4)','range(1)').replace('for j in [0,1]:','for j in [side]:')
s=s.replace("    act(a,n,'home')","""    a.evaluate('''()=>{window.tx=[];window.addEventListener('message',e=>{if(e.data?.fromField)tx.push([e.data.kind,e.data.value?.slice(0,11),document.activeElement.title]);else if(e.data?.type==='pair-delta')tx.push(['delta',document.activeElement.title])})}''')
    act(a,n,'home')""")
s=s.replace("     assert r[k]==","     print(k,a.evaluate('tx'),flush=True)\n     assert r[k]==")
exec(s)
