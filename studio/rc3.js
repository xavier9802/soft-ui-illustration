/* RC3: bounded document history, independent of illustration rendering. */
(()=>{
 const limit=50,budget=24*1024*1024;let past=[],future=[],restoring=false;
 const snap=()=>({data:JSON.stringify(d),selected});
 let last=snap();
 function refresh(){ $('undo').disabled=!past.length;$('redo').disabled=!future.length; }
 function trim(stack){let total=stack.reduce((n,x)=>n+x.data.length,0);while(stack.length>limit||(total>budget&&stack.length>1)){total-=stack.shift().data.length}}
 function record(){if(restoring||drag)return;const next=snap();if(next.data!==last.data){past.push(last);trim(past);future=[];last=next}else last.selected=next.selected;refresh()}
 const originalCanvas=canvas;canvas=function(){originalCanvas();record()};
 $('source').addEventListener('change',record);
 function restore(next){restoring=true;try{d=JSON.parse(next.data);selected=d.layers.some(l=>l.id===next.selected)?next.selected:null;last=next;fields()}finally{restoring=false;refresh()}}
 function undo(){record();if(!past.length)return;future.push(last);trim(future);restore(past.pop());msg('已撤销')}
 function redo(){record();if(!future.length)return;past.push(last);trim(past);restore(future.pop());msg('已重做')}
 $('undo').onclick=undo;$('redo').onclick=redo;
 window.addEventListener('keydown',e=>{if(!(e.ctrlKey||e.metaKey)||e.altKey||e.target.closest?.('input,textarea,select,[contenteditable]'))return;const key=e.key.toLowerCase();if(key==='z'||key==='y'){e.preventDefault();if(key==='y'||e.shiftKey)redo();else undo()}});
 window.addEventListener('pointercancel',()=>{if(drag){drag=null;fields();msg('已结束布局操作')}});
 refresh();
})();
