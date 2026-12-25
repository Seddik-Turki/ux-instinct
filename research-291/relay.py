def adapt(raw):
 old='const call=(...args)=>parent.bridge(window,...args);'
 assert raw.count(old)==1
 raw=raw.replace(old,"""const call=(action,data)=>{
   parent.postMessage({labRequest:action,detail:action==='mount'?null:data},'*');
   return true;
  };
  addEventListener('message',e=>{
   if(e.source!==parent||!e.data)return;
   switch(e.data.labReply){
    case 'replace': replace(e.data.detail);break;
    case 'focus':focus();break;
    case 'flush':flush();break;
   }
  });""").replace('busy=true;', 'busy=true; call("busy",true);').replace('busy=false;\n      composingField=null;', 'busy=false; call("busy",false);\n      composingField=null;')
 start=raw.index('window.bridge=function(source,action,data){')
 end=raw.index('  switch(action){',start)
 return raw[:start]+"""addEventListener('message',e=>{
   if(!e.data?.labRequest||e.origin!=='null')return;
   const s=fields.find(f=>f.frame.contentWindow===e.source);
   if(!s)return;
   let data=e.data.detail;
   if(e.data.labRequest==='busy'){s.practiceBusy=!!data;return}
   if(e.data.labRequest==='mount'){
    const reply=(labReply,detail)=>e.source.postMessage({labReply,detail},'*');
    data={replace:v=>reply('replace',v),focus:()=>reply('focus'),flush:()=>reply('flush'),busy:()=>s.practiceBusy,read:()=>s.value};
   }
   practice(s,e.data.labRequest,data);
  });
  const practice=function(s,action,data){
"""+raw[end:]
