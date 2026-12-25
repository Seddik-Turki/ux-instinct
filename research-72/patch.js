const draftKey=key+'.working';
let trouble=false, resumeRange=null;
const originalSay=say;
function storeWork(){
  try{
    localStorage.setItem(draftKey,JSON.stringify({current:snapshot(),before:undoStack.slice(-1),after:redoStack.slice(-1)}));
    trouble=false;
  }catch{trouble=true;originalSay('Draft not saved. Copy your work before leaving.')}
}
function restoreWork(){
  try{
    const data=JSON.parse(localStorage.getItem(draftKey)||'null');
    if(!data)return;
    const valid=x=>x&&typeof x.text==='string'&&['pending','accepted','rejected'].includes(x.decision)&&Number.isInteger(x.start)&&Number.isInteger(x.end);
    if(!valid(data.current)||![data.before,data.after].every(x=>Array.isArray(x)&&x.length<=1&&x.every(valid)))throw Error();
    current=data.current;undoStack=data.before;redoStack=data.after;
    article.value=current.text;decision=current.decision;
    resumeRange=current;
  }catch{originalSay('The working draft could not be opened. Check saved versions.')}
}
article.addEventListener('pointerdown',()=>{resumeRange=null});
article.addEventListener('focus',()=>{
 if(resumeRange){
  article.setSelectionRange(resumeRange.start,resumeRange.end);
  resumeRange=null;
 }
});
restoreWork();
