from jobs import *
import base64
def add_states(row,n,side,file):
 for i in [0,1]:
  if n==515:
   p=here/'stage'/f'{file.stem}-680.json'
   pic=p.with_suffix(f'.{i}.jpg')
   name='Angle control '+str(i+1)+' · 680 × 360'
  else:
   p=here/'chat'/f'{n}-{file.stem}-resize.json'
   pic=p.with_suffix(f'.{i+1}.jpg')
   name=['Short draft · 390 × 430','Landscape draft · 680 × 360'][i]
  k='after.'+str(i)
  row['tests'][side][k]=name
  if not p.exists() or not pic.exists():continue
  x=read(p)
  assert x['source']==sha(file.read_bytes())
  expected=next((c.get('view') for c in x['controls'] if c['i']==i),None) if n==515 else x[str(i+1)]['image']
  data=pic.read_bytes()
  assert sha(data)==expected
  row['samples'][side][k]=base64.b64encode(data).decode()
def replay(s):
 old="$('compareSize').onclick=()=>{"
 assert s.count(old)==1
 return s.replace('>Opening views</button>','>After interaction</button>').replace(old,"""function interactionViews(on){
 const select=$('lookWidth');
 select.querySelectorAll('option[data-after]').forEach(el=>el.remove());
 if(!on)return;
 for(const key of ['after.0','after.1']){
  const label=records[index].tests[0][key];
  if(!label)continue;
  const opt=new Option(label,key);opt.dataset.after='1';
  select.querySelector('optgroup').appendChild(opt);
 }
 select.value=select.querySelector('[data-after]')?.value||'view.1';
}
$('compareSize').onclick=()=>{
 interactionViews(true);""").replace("document.body.classList.add('stills');","interactionViews(false);document.body.classList.add('stills');").replace('label="Opening views"','label="Recorded views"')
