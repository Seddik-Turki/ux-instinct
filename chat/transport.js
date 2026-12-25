// Local sample data shared by both clients. No server connection.
const me={id:'me',username:'You',isOnline:true}
const users=['Blue','Amber','Indigo'].map(username=>({id:username.toLowerCase(),username,isOnline:true}))
const room=name=>({name,id:name.toLowerCase().replaceAll(' ','-'),type:'public',unreadCount:0})
const events=new Map()
const sample=['Is the new layout ready?', 'Yes, I shared the preview.', 'I’ll check the links.', 'The mobile version looks good.', 'One heading wraps on my phone.', 'I can shorten it.', 'Try the preview again.', 'That fits now.', 'Are the new icons in?', 'Yes, refreshed this morning.', 'I checked the last link.', 'Ready to ship!']
let seq=0
const id=()=>String(++seq)
function receive(channelId,content,i){
 events.get('message:sent')?.({channelId,id:id(),content,from:users[i%2].id})
}
window.deliverTo=channelId=>sample.forEach((text,i)=>receive(channelId,text,i))
export default {async self(){return {status:200,json:async()=>me}},async logOut(){}}
export const socket={
 on(event,fn){events.set(event,fn)},connect(){},disconnect(){},emit(){},
 async emitWithAck(event,p={}){
 const ok=data=>({status:'OK',data,hasMore:false})
 const matches=s=>s.toLowerCase().includes((p.q||'').toLowerCase())
 switch(event){
  case 'channel:list':return ok(['General','Design','Planning'].map(room))
  case 'user:get':return ok(users.find(u=>u.id===p.userId)||me)
  case 'message:list':return ok(p.after||p.channelId!=='general'?[]:['Morning! Launch day?','Let’s do a final review.'].map((content,i)=>({content,id:id(),from:users[i].id,channelId:p.channelId})))
  case 'message:send':setTimeout(()=>receive(p.channelId,'Thanks for the update!',0),750);return ok({id:id()})
  case 'channel:create':return ok(room(p.name))
  case 'channel:join':return ok(room('Studio'))
  case 'channel:search':return ok(matches('Studio')?[room('Studio')]:[])
  case 'user:search':return ok(users.filter(u=>matches(u.username)))
  case 'user:reach':return ok({id:'dm-'+p.userIds[0],type:'private',users:p.userIds,unreadCount:0})
  default:return ok({})
 }
 }
}
