from pathlib import Path as P
s=P('shell.html').read_text(encoding='utf8')
s=s.replace('id=prompt style="max-width:560px"','id=prompt').replace('<button id=save>', '<button id=load>Import votes</button><input type=file id=csv hidden accept=".csv"><button id=save>')
s=s.replace('<article>', '<p role=status id=status></p><article>')
s=s.replace("const key=()=>", """$('load').onclick=()=>$('csv').click()
$('csv').onchange=async()=>{
 try{
  const file=$('csv').files[0];if(!file)return
  if(file.size>1500000)throw Error('File is too large.')
  const data=await file.text()
  let rows=[],row=[],word='',quote=false
  for(let i=0;i<data.length;i++){
   let c=data[i]
   if(c==='"'){
    if(quote&&data[i+1]==='"'){word+=c;i++}else quote=!quote
   }else if(!quote&&c===','){row.push(word);word=''}
   else if(!quote&&c==='\\n'){row.push(word.replace(/\\r$/,''));rows.push(row);word='';row=[]}
   else word+=c
  }
  if(quote)throw Error('Invalid CSV quoting.')
  if(row.length||word)rows.push([...row,word.replace(/\\r$/,'')])
  if(rows.shift().join(',')!=='app,model,run,A,B,vote,winner,comparison,note')throw Error('Use a vote export from this benchmark.')
  let count=0
  for(const [appName,model,rep,a,b,vote,,mode,note] of rows){
   const k=[mode,appName,model,rep].join('|'),pair=pairs[k]
   if(!pair||pair[0].id!==a||pair[1].id!==b||choice[k]!==undefined||notes[k])continue
   const i=['A','tie','B'].indexOf(vote)
   if(i!==-1)choice[k]=i
   if(note)notes[k]=note.slice(0,400)
   count++
  }
  $('status').textContent='Imported '+count+' matching rows. Existing votes and notes were kept.'
  $('reason').value=notes[key()]||'';update()
 }catch(e){$('status').textContent=e.message}
 $('csv').value=''
}
const key=()=>""")
P('shell.html').write_text(s,encoding='utf8')
s=P('smoke.py').read_text(encoding='utf-8-sig')
s=s.replace(" p.click('#next');", """ p.locator('#vote button').first.click()
 p.fill('#reason','')
 p.set_input_files('#csv',dl.value.path())
 p.wait_for_function("document.getElementById('status').textContent.includes('Imported 1')")
 assert p.locator('#reason').input_value()=='First, "Test"'
 p.click('#next');""")
P('smoke.py').write_text(s,encoding='utf8')

