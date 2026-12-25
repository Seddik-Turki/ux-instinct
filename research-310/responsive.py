def responsive(s):
 opts=''.join(f'<option>{w} × {h}</option>' for w,h in [(568,320),(667,375),(720,360),(844,390),(915,412),(1024,480),(390,640)])
 s=s.replace('<button id="next">','<select id="size" aria-label="Live preview size"><option value="auto">Fit window</option>'+opts+'</select><button id="next">',1)
 s=s.replace('</style>',"""#panels .device{max-width:100%;margin:auto;border-radius:8px;background:white}
 #panels .scaled{position:relative;overflow:hidden}
 #panels .scaled iframe{position:absolute;inset:0;transform-origin:top left;min-height:0}
 @media(max-width:1160px){#panels:not(.single){display:block}section{margin-bottom:18px}}</style>""",1)
 s=s.replace('s.append(f);',"""const box=document.createElement('div');box.className='device';box.append(f);s.append(box);watchSize.observe(s);""")
 s=s.replace('function load(){',"""
function fitFrame(section){
 const f=section.querySelector('iframe'),box=f.parentElement;
 if($('size').value==='auto'){
  box.classList.remove('scaled');box.removeAttribute('style');f.removeAttribute('style');return
 }
 const [w,h]=$('size').value.split(' × ').map(Number);
 const scale=Math.min(1,section.clientWidth/w);
 box.classList.add('scaled');
 Object.assign(box.style,{width:w*scale+'px',height:h*scale+'px'});
 Object.assign(f.style,{width:w+'px',height:h+'px',transform:'scale('+scale+')'});
}
const watchSize=new ResizeObserver(es=>es.forEach(e=>{if(e.target.isConnected)fitFrame(e.target)}));
$('size').onchange=()=>[...$('panels').children].forEach(fitFrame);
function load(){watchSize.disconnect();""",1)
 return s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected')
