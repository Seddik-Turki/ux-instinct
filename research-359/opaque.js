;(()=>{
 if(location.pathname!=='/359/Review'||typeof renderFrame!=='function')return;
 const original=renderFrame;
 const read='try{return f.frame.contentWindow.helioRead?.()||null}catch(e){return null}';
 const compatible='try{return f.frame.contentWindow.helioRead?.()||null}catch(e){return {value:f.text,seq:f.seq,composing:f.composing,focused:false}}';
 renderFrame=function(frame,src,pairs){
  // Use the last source-checked field event when the preview blocks direct reads.
  return original(frame,src.replace(read,compatible),pairs);
 };
 const info=document.querySelector('small');
 if(info)info.append(' This preview uses a chat compatibility fix for isolated frames. Scores use the original files.');
})();
