const $=s=>document.querySelector(s),pair=$('#pair'),widthEl=$('#width'),scene=$('#scene'),dlg=$('dialog');
const sets=[['original-large','final-large'],['original','final'],...['frontend','vercel','frontend+vercel'].map(h=>[h+'-alone',h+'-typed'])];
const large={selected:'Select a ticket',back:'Use browser Back',race:'Reselect during an update',filtered:'Filter the last page',empty:'Search with no matches',queue:'Open the queue'};
const normal={selected:'Select a task',returned:'Clear a filter',race:'Change selection mid-update',dialog:'Cancel and reopen deletion',empty:'Search with no matches',start:'Open the queue'};
const notes={selected:'Check whether actions cover rows or paging. On narrow screens, compare how much of the title and priority you can read. Stacking details shows fewer records at once.',back:'The operator searched for invoice, narrowed the query to TASK-12345 and pressed Back. Both URLs returned to invoice. Only the reviewed screen restored the matching input and rows.',race:'A two-second simulated update finished after the operator made a new selection. Look for the surviving check mark and action bar.',filtered:'The operator was on page 1,000 before searching for invoice. The first matching records should be reachable immediately.',empty:'The keyboard test checks Escape and retained focus when a search has no matches.',queue:'The same generated records appear on both sides. Compare the information available before scrolling.',returned:'The operator selected the first task, filtered it out, then cleared search. Check whether a hidden selection came back.',dialog:'The operator typed DELETE, cancelled and reopened the dialog. The confirmation should start empty with Delete disabled.',start:'Both versions use the original dashboard and the same 100 seeded records.'};
function options(el,entries){let old=el.value;el.replaceChildren(...entries.map(([v,t])=>new Option(t,v)));if([...el.options].some(o=>o.value===old))el.value=old}
function change(){
 let big=pair.selectedIndex===0;
 options(widthEl,(big?[390,1360,320,768]:[390,1360]).map(w=>[w,w+' px'+([320,768].includes(w)?' · dark':'')]));
 options(scene,Object.entries(big?large:normal));draw()
}
function draw(){
 let w=widthEl.value,idx=pair.selectedIndex,step=scene.value;
 $('section').style.maxWidth=w<=390?'820px':'100%';
 $('#note').textContent=notes[step]+(idx>=2?' These images compare the design reference alone with the guided version after type repairs.':'');
 document.querySelectorAll('figure').forEach((f,i)=>{
 let tag=sets[idx][i],label=idx>=2?['Design alone','Design + UX Instinct'][i]:['Original','Reviewed'][i];
 f.querySelector('b').textContent=label;f.querySelector('strong').textContent=scores[tag][w];
 let im=f.querySelector('img');im.alt=label+' — '+scene.selectedOptions[0].text;im.src=shots[tag+'/'+w+'-'+step];
 f.querySelector('button').onclick=()=>{dlg.querySelector('img').src=im.src;dlg.showModal()}
 })
}
pair.onchange=change;widthEl.onchange=scene.onchange=draw;dlg.querySelector('button').onclick=()=>dlg.close();change();
