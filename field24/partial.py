from deck import *
def preview():
 pairs={k:v for k,v in mapping().items() if all(P('runs',j['id']+'.json').exists() for j in v)}
 pages={x['id']:pagecode(x['id']) for v in pairs.values() for x in v}
 s=read('shell.html').replace('PAIRS_HERE',safe(pairs)).replace('BRIEFS_HERE',safe({k:wrapper+v for k,v in cases.items()})).replace('PORTS_HERE','null').replace('PAGES_HERE',safe(pages))
 s=s.replace(' / 48 judged',' / '+str(len(pairs))+' judged').replace('Blind review</b>','Early review</b>')
 s=s.replace('read()\n</script>',"""const available=Object.keys(pairs)
function jump(k){let [,a,m,n]=k.split('|'); app=a;$('model').value=m;$('rep').value=n;read()}
$('tabs').innerHTML=''
$('model').style.display=$('rep').style.display='none'
for(let k of available){let b=document.createElement('button');b.textContent=k.split('|').slice(1).join(' · ');b.onclick=()=>jump(k);$('tabs').append(b)}
$('next').onclick=()=>{let i=available.indexOf(key());let a=available.slice(i+1).concat(available.slice(0,i+1));jump(a.find(k=>choice[k]===undefined)||a[0])}
jump(available[0])
</script>""")
 s=s.replace("b.value===app","b.textContent===key().split('|').slice(1).join(' · ')")
 assert 'jump(available[0])' in s
 P('interim.html').write_text(s,encoding='utf8')
 print(len(pairs))
if __name__=='__main__':preview()


