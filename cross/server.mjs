// Local test adapter for socketio/chat-example. One SQLite database per trial.
import {DatabaseSync} from 'node:sqlite';
import http from 'node:http';
import {Server} from './apps/messages/node_modules/socket.io/dist/index.js';
import {readFileSync} from 'node:fs';
const html=readFileSync('apps/messages/index.html');
const server=http.createServer((req,res)=>{
 res.setHeader('Content-Type','text/html; charset=utf-8');
 res.end(html);
});
const db=new DatabaseSync(':memory:');
db.exec('CREATE TABLE messages(id INTEGER PRIMARY KEY AUTOINCREMENT,client_offset TEXT UNIQUE,content TEXT,room TEXT)');
const io=new Server(server,{connectionStateRecovery:{}});
io.on('connection',socket=>{
 const room=new URL(socket.handshake.headers.referer||'http://localhost/').pathname;
 socket.join(room);
 socket.on('chat message',(msg,offset,cb)=>{
  try {
   const {lastInsertRowid}=db.prepare('INSERT INTO messages(content,client_offset,room) VALUES(?,?,?)').run(msg,offset,room);
   io.to(room).emit('chat message',msg,lastInsertRowid);
   if(typeof cb==='function')cb();
  }catch(e){if(e.message.includes('UNIQUE')&&typeof cb==='function')cb();else console.error(e.message)}
 });
 if(!socket.recovered)for(const row of db.prepare('SELECT * FROM messages WHERE room=? AND id>? ORDER BY id').all(room,socket.handshake.auth.serverOffset||0))socket.emit('chat message',row.content,row.id);
});
server.listen(0,'127.0.0.1',()=>console.log(server.address().port));
