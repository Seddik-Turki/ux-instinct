def responsive(s):
 s=s.replace('<button id="next">','<button type="button" id="phone" aria-pressed="false" title="Limit each live preview to 390 pixels">Phone width</button><button id="next">')
 s=s.replace('</style>','main.compact #panels>section{max-width:390px;width:100%;margin-inline:auto}main.compact #panels iframe{width:100%;height:860px;max-height:85vh}main.compact #panels:not(.single){max-width:798px;margin-inline:auto}</style>',1)
 s=s.replace('function layout(){',"""$('phone').onclick=()=>{
 const compact=document.querySelector('main').classList.toggle('compact');
 $('phone').setAttribute('aria-pressed',String(compact));
 $('phone').textContent=compact?'Restore width':'Phone width';
};
function layout(){""")
 return s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected')
