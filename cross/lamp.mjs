import * as T from './apps/viewer/node_modules/three/build/three.module.js';
import {GLTFExporter} from './apps/viewer/node_modules/three/examples/jsm/exporters/GLTFExporter.js';
import fs from 'node:fs';
globalThis.FileReader=class {
 async readAsArrayBuffer(blob){this.result=await blob.arrayBuffer();this.onloadend()}
 async readAsDataURL(blob){this.result='data:application/octet-stream;base64,'+Buffer.from(await blob.arrayBuffer()).toString('base64');this.onloadend()}
}
const lamp=new T.Group();
const gold=0xe69e44, blue=0x144659,coal=0x192b30, ivory=0xffefcc;
function mesh(g,color,x,y,z,rot=0,parent=lamp){
 const m=new T.Mesh(g,new T.MeshStandardMaterial({color,metalness:color===gold?.52:.18,roughness:.38,side:T.DoubleSide}));
 m.position.set(x,y,z);m.rotation.z=rot;parent.add(m);return m
}
function cyl(r,h,color,y){mesh(new T.CylinderGeometry(r,r,h,80),color,0,y,0)}
cyl(.98,.09,coal,.045);cyl(1,.16,blue,.16);cyl(.98,.035,gold,.25);cyl(.21,.28,coal,.39);
function beam(a,b,r,c,z){let x=b[0]-a[0],y=b[1]-a[1];mesh(new T.CylinderGeometry(r,r,Math.hypot(x,y),24),c,a[0]+x/2,a[1]+y/2,z,-Math.atan2(x,y))}
const A=[0,.54],B=[-1.02,2.02],C=[.66,3.29];
for(const z of [-.12,.12]){beam(A,B,.065,blue,z);beam(B,C,.065,gold,z)}
for(const [x,y] of [A,B,C]){
 let joint=mesh(new T.CylinderGeometry(.15,.15,.4,48),coal,x,y,0);joint.rotation.x=Math.PI/2;
 for(let z of [-.216,.216]){let screw=mesh(new T.CylinderGeometry(.075,.075,.035,24),gold,x,y,z);screw.rotation.x=Math.PI/2}
}
const head=new T.Group();lamp.add(head);head.position.set(...C,0);head.rotation.z=.65;
mesh(new T.CylinderGeometry(.23,.25,.39,48),blue,0,-.26,0,0,head);
mesh(new T.CylinderGeometry(.26,.26,.08,48),gold,0,-.44,0,0,head);
mesh(new T.CylinderGeometry(.26,.85,.81,80,1,true),blue,0,-.875,0,0,head);
mesh(new T.CylinderGeometry(.24,.82,.78,80,1,true),ivory,0,-.88,0,0,head);
mesh(new T.TorusGeometry(.85,.026,12,80),gold,0,-1.28,0,0,head).rotation.x=Math.PI/2;
mesh(new T.SphereGeometry(.34,40,24),ivory,0,-1.01,0,0,head);
lamp.rotation.y=-.30;
const buf=await new GLTFExporter().parseAsync(lamp,{binary:true});
fs.writeFileSync('lamp.glb',Buffer.from(buf));
