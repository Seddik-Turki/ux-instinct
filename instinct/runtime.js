(()=>{
const key="__demoDB", saved=JSON.parse(localStorage.getItem(key)||"null");
const pick=(a,i)=>a[i%a.length], make=(n,f)=>Array.from({length:n},(_,i)=>f(i)), id=(p,i)=>p+(1041+i), date=i=>new Date(Date.UTC(2026,11,17-i)).toISOString().slice(0,10);
const names="Mira Chen|Noah Reed|Tess Park|Elena Ives|Sami Ali|Olivia Ross|Theo Blake|Priya Shah|Leon Ng|Sara Mills|Miles Taylor|Alex Diaz".split('|'), mail=n=>n.toLowerCase().replace(' ','.')+'@example.org';
const titles=["The night ferry to Palermo","Kyoto before breakfast","A field guide to the Azores","Twelve stops along the Danube","Porto by tram","Bakeries of Oaxaca","Seoul after the last train","Slow roads through the Atlas","The quiet side of Lisbon","A week on the islands","Finding shade in Singapore","Tallinn in the blue hour","The bookshops of Buenos Aires","On foot through old Lyon","Summer kitchens in Tbilisi"];
const leads=["At six we left the station with a paper map, two ripe peaches and no intention of getting there quickly.","The first cafe to open was still setting out its chairs. From the window we watched the market take shape.","By midday the road had narrowed to a path between low stone walls. The last bus was already on its way home.","I recognized the sound before I could see the river. A small boat was taking the last of the morning deliveries across."];
const topics=['Change delivery address','Two charges this month','Skip next shipment','Decaf roast swap','Missing delivery','Grind size for espresso','Gift renewal','Damaged bag','Cancel subscription','Invoice request','Switch to monthly','Roast notes'];
const asks=['I have moved. Is there still time to change the address for Friday?','I see two payments on the same day. Can you check the second one?','We will be away next month. Can we skip one box?','Could my next box be entirely decaf?','Tracking says delivered but there is no parcel here.','The last grind was too coarse for my machine. What do you recommend?','Can I extend the gift for another three months?','One bag arrived open. Can you replace it?','I need to cancel before the next renewal.','Can I get a receipt for our office?','Every two weeks is too often for me. Can I switch?','Which beans were in the tasting box last month?'];
const goods=['Oak bench','Stone cup','Linen throw','Desk lamp','Rattan tray','Walnut shelf','Cedar stool','Wool rug','Cotton sheet','Glass carafe','Floor lamp','Tea towel'];
const catalog=['Summit 32L|145|🎒|Ripstop pack with rain cover','Ridge 18L|79|🎒|Lightweight daypack','Traverse 55L|219|🎒|Adjustable harness and two side pockets','River sling|45|👜|Quick access shoulder bag','Glacier 40L|175|🎒|Reinforced base and tool loops','Rolltop 24L|98|🎒|Waterproof seams and roll closure','Mesa tent|279|⛺|Two-person shelter for three seasons','Pine hammock|64|🌲|Includes straps and mesh bag','Rain tarp|49|⛺|Taped seams and six tie points','Alpine quilt|159|🛏️|Packs down for backpacking','Foam mat|33|🏕️|Closed cell roll mat','Folding chair|69|🪑|Aluminum frame and canvas seat','Camp kettle|36|🫖|One litre with folding handle','Titanium mug|22|☕|Double wall insulation','Trail skillet|48|🍳|Removable handle for packing','Bento set|24|🍱|Leak resistant steel box','Thermal flask|35|🍶|Keeps drinks warm for twelve hours','Enamel bowl|14|🥣|Chip resistant rim','Headlamp|49|🔦|Rechargeable with red night mode','Base lantern|58|🏮|Warm dimmable tent light','Compass|25|🧭|Luminescent dial','Dry sack|19|🛍️|Five litre seam sealed pouch','Trail watch|129|⌚|Altimeter and weather alerts','Pocket solar|85|☀️|Foldable USB panel'];
const store=saved||{
threads:make(12,i=>({id:id('T',i),name:names[i],email:mail(names[i]),plan:pick(['House blend','Single origin','Explorer'],i),subject:topics[i],status:pick(['Open','Open','Pending','Closed'],i),orders:make(3,j=>({ref:id('B',40-i*3-j),total:24+i*2,date:date(j*28+i)})),messages:[{kind:'customer',text:'Hi, I have a question about my coffee box.',time:date(i)+'T09:05:00Z'},{kind:'reply',text:'Of course. I have your subscription open. What can I help with?',time:date(i)+'T09:07:00Z'},{kind:'customer',text:asks[i],time:date(i)+'T09:11:00Z'}]})),
articles:make(15,i=>({id:id('A',i),title:titles[i],author:pick(names,i),section:pick(['Journeys','Food','Field notes','Culture'],i),body:pick(leads,i)+'\n\n'+pick(leads,i+1)+'\n\nLocal notes\n'+pick(leads,i+2),state:pick(['Draft','Draft','Review','Published'],i),updated:date(i)})),
orders:make(84,i=>{let customer=i===0?'Juniper Lane':pick(names,i).split(' ')[0]+' '+pick(['Bell','Ortiz','Singh','Costa','Hsu','Green','Perry'],i),items=make(1+i%3,j=>({name:pick(goods,i+j),qty:1+(i+j)%4,price:12+((i*17+13*j)%110)}));return {id:id('OR-',i),customer,email:mail(customer),city:pick(['Austin','Denver','Portland','Chicago','Boston'],i),date:date(Math.floor(i/3)),status:pick(['New','Packed','Shipped'],i),carrier:pick(['UPS','USPS','FedEx'],i),tracking:'TRK'+(880123+i),items,total:items.reduce((s,x)=>s+x.price*x.qty,0)}}),
products:catalog.map((x,i)=>{const [name,price,icon,description]=x.split('|');return {id:id('P',i),name,price:+price,icon,description,stock:5+i%12,category:['Packs','Camping','Kitchen','Gear'][Math.floor(i/6)]}})};
let latency=320,fail=false;
const copy=x=>JSON.parse(JSON.stringify(x)), log=[];
function write(op,args,fn){
 const entry={op,args:copy(args),state:'pending'};log.push(entry);
 const reject=fail;fail=false;
 return new Promise((resolve,deny)=>setTimeout(()=>{try{
 if(reject)throw Error('Connection interrupted. Please try again.');
 const value=fn();localStorage.setItem(key,JSON.stringify(store));entry.state='ok';resolve(copy(value))
 }catch(e){entry.state='failed';deny(e)}},latency))
}
const find=(list,id)=>store[list].find(x=>x.id===id);
window.db={...store,
 post:(id,kind,text)=>write('post',[id,kind,text],()=>{const t=find('threads',id);if(!text.trim())throw Error('Message empty');t.messages.push({kind,text,time:new Date().toISOString()});return t}),
 status:(id,status)=>write('status',[id,status],()=>Object.assign(find('threads',id),{status})),
 save:(id,p)=>{const patch=copy(p);return write('save',[id,patch],()=>Object.assign(find('articles',id),patch,{updated:new Date().toISOString()}))},
 update:(ids,status)=>write('update',[ids,status],()=>ids.map(x=>Object.assign(find('orders',x),{status}))),
 buy:(lines,code)=>write('buy',[lines,code],()=>{let total=0;for(const {id,qty} of lines){const x=find('products',id);if(!Number.isInteger(qty)||qty<1||qty>x.stock)throw Error('Check quantities');total+=x.price*qty}for(const l of lines)find('products',l.id).stock-=l.qty;return {ref:id('SALE-',log.length),total:+(total*(code==='TRAIL10'?.9:1)).toFixed(2)}})};
window.__bench={log,slow:ms=>latency=ms,fail:()=>fail=true};
addEventListener('message',e=>{if(e.source!==parent)return;if(e.data==='fail')fail=true;if(e.data==='slow')latency=2200;if(e.data==='normal')latency=320})
})();
