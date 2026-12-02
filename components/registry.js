/* Shared deterministic renderer; no raw HTML from configuration. */
(function(root,factory){const v=factory();if(typeof module==='object'&&module.exports)module.exports=v;else root.SoftUI=v})(globalThis,function(){
const e=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));const a=v=>Array.isArray(v)?v:[];const n=(v,d=0,min=0,max=1200)=>Math.min(max,Math.max(min,Number.isFinite(+v)?+v:d));const state=v=>['success','warning','danger','neutral','muted','highlight','selected','emphasis'].includes(v)?v:'';const txt=v=>e(v).replace(/\n/g,'<br>');const image=v=>typeof v==='string'&&/^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(v)?v:'';
const I={file:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/>',image:'<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8" cy="8" r="2"/><path d="m3 17 6-5 4 4 3-3 5 5"/>',check:'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',upload:'<path d="M12 16V3m-5 5 5-5 5 5M4 16v5h16v-5"/>',scan:'<path d="M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5M4 12h16"/>',calendar:'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4m10-4v4M3 10h18"/>',cart:'<path d="M3 3h2l3 12h10l3-9H6"/><circle cx="9" cy="20" r="1"/><circle cx="18" cy="20" r="1"/>',alert:'<path d="m12 3 10 18H2zM12 9v5m0 3v1"/>'};const icon=(v)=>`<svg class="lineicon" viewBox="0 0 24 24" aria-hidden="true">${I[v]||I.file}</svg>`;
const R={};function add(type,group,label,defaults,draw){R[type]={type,group,label,defaults,draw}};const block=(cl,html)=>`<div class="block ${cl}" data-qa>${html}</div>`;const children=p=>a(p.children).map(renderBlock).join('');const surface=(p,ai=false)=>`<section class="surface ${p.faint?'frame-faint':''}" data-qa>${p.title?`<header class="header">${ai?'<span class="spark">✦</span>':''}${e(p.title)}</header>`:''}<div class="body" data-qa${p.contentWidth?` style="width:${n(p.contentWidth,300,100)}px"`:''}>${children(p)}</div></section>`;
const table=p=>block('table-wrap',`<table><colgroup>${a(p.columns).map((c)=>`<col style="width:${n(c.width,100/a(p.columns).length,2,100)}%">`).join('')}</colgroup><thead><tr>${a(p.columns).map(c=>`<th>${e(c.label)}</th>`).join('')}</tr></thead><tbody>${a(p.rows).map(row=>`<tr>${a(row).map((c,i)=>{const v=typeof c==='object'&&c!==null?c:{text:c};return `<td class="${v.state==='highlight'?'mark':state(v.state)}">${txt(v.text)}${v.detail?`<div class="detail">${e(v.detail)}</div>`:''}</td>`}).join('')}</tr>`).join('')}</tbody></table>`);
const metric=p=>`<div class="metric ${state(p.state)}" data-qa><div class="label">${e(p.label)}</div><div class="value">${e(p.value)} <span class="unit">${e(p.unit)}</span></div>${p.detail?`<div class="detail">${e(p.detail)}</div>`:''}</div>`;
const list=p=>a(p.items).map(v=>`<div class="listline ${v.selected?'selected':''}"><span>${e(v.label)}</span><span class="detail">${e(v.text)}</span></div>`).join('');const thumb=p=>`<div class="thumb" style="height:${n(p.height,140,70,450)}px">${image(p.image)?`<img alt="${e(p.text)}" src="${image(p.image)}">`:icon(p.icon||'image')+e(p.text||'图像占位')}</div>`;
add('card','容器','卡片',{title:'卡片',children:[{type:'text',props:{text:'内容'}}]},p=>surface(p));
add('ai-panel','容器','AI 面板',{title:'AI 面板',children:[{type:'skeleton',props:{count:3}}]},p=>surface(p,true));
add('text','基础','文本',{text:'文本内容'},p=>block('text',txt(p.text)));
add('heading','基础','区块标题',{text:'区块标题'},p=>block('heading',e(p.text)));
add('highlight','基础','高亮',{text:'重点内容'},p=>block('',`<span class="highlight">${txt(p.text)}</span>`));
add('tag','基础','标签',{text:'标签'},p=>block('',`<span class="tag">${e(p.text)}</span>`));
add('action','基础','操作按钮',{text:'操作'},p=>block('action',e(p.text)));
add('rule','基础','分割线',{},()=>'<div class="rule"></div>');
add('skeleton','基础','弱化信息',{count:3},p=>block('',Array.from({length:n(p.count,3,1,10)},(_,i)=>`<div class="skeleton" style="width:${95-i%3*12}%"></div>`).join('')));
add('icon','基础','图标文字',{icon:'file',text:'说明'},p=>block('inline-icon',icon(p.icon)+e(p.text)));
add('note','基础','说明文字',{text:'说明'},p=>block('note',txt(p.text)));
add('input','表单','输入框',{text:'请输入内容'},p=>block('input-field',e(p.text)));
add('field','表单','表单字段',{label:'字段',text:'内容'},p=>block('field',`<span class="label">${e(p.label)}</span><div><span class="${state(p.state)}">${txt(p.text)}</span></div>`));
add('form','表单','表单组',{fields:[{label:'字段',text:'内容'}]},p=>block('',a(p.fields).map(f=>R.field.draw(f)).join('')));
add('tabs','表单','页签',{items:['页签一','页签二'],active:0},p=>block('tabs',a(p.items).map((v,i)=>`<span class="${i===p.active?'active':''}">${e(v)}</span>`).join('')));
add('checkbox','表单','勾选项',{text:'选项',checked:true},p=>block('checkline',`<span class="checkmark">${p.checked?'✓':''}</span>${e(p.text)}`));
add('upload','识别','上传入口',{text:'上传附件'},p=>block('inline-icon',icon('upload')+e(p.text)));
add('thumbnail','识别','缩略图',{text:'图像占位',height:120},p=>block('',thumb(p)));
add('scan','识别','识别区域',{text:'识别区域',height:140},p=>block('scan',thumb(p)+icon('scan')+e(p.text)));
add('document','识别','文档卡片',{title:'文档',children:[{type:'skeleton',props:{count:4}}]},p=>surface(p));
add('image','识别','本地图片',{text:'本地素材',height:160},p=>block('image-frame',thumb(p)));
add('status','状态','审查状态',{text:'状态',state:'neutral'},p=>block('status '+state(p.state),`<span class="dot"></span><span>${txt(p.text)}</span>`));
add('warning','状态','提示信息',{title:'提示',text:'提示内容'},p=>block('warn',`<strong>${e(p.title)}</strong>${txt(p.text)}`));
add('item','状态','结果条目',{text:'条目',detail:'说明'},p=>block('item',`${txt(p.text)}${p.detail?`<div class="detail">${txt(p.detail)}</div>`:''}`));
add('badge-group','状态','标签组',{items:['状态一','状态二']},p=>block('badge-group',a(p.items).map(v=>`<span class="tag">${e(v)}</span>`).join('')));
add('table','数据','数据表格',{columns:[{label:'项目'},{label:'结果'}],rows:[['示例','—']]},table);
add('prescription-table','数据','处方表格',{columns:[{label:'药品名称'},{label:'用法'},{label:'剂量'}],rows:[]},table);
add('report-table','数据','报告表格',{columns:[{label:'检验项目'},{label:'结果'}],rows:[]},table);
add('inventory-table','数据','库存表格',{columns:[{label:'药品名称'},{label:'可用库存'},{label:'推荐采购量'}],rows:[]},table);
add('metric','数据','指标卡',{label:'指标',value:'—',unit:'',detail:''},metric);
add('metrics','数据','指标组',{items:[{label:'指标一',value:'—'},{label:'指标二',value:'—'}]},p=>block('metric-row',a(p.items).map(metric).join('')));
add('bar','数据','条形指标',{label:'指标',value:40,text:'40%'},p=>block('barrow',`<span>${e(p.label)}</span><div class="bartrack"><div class="barfill" style="width:${n(p.value,0,0,100)}%"></div></div>${e(p.text)}`));
add('progress','数据','进度条',{value:40,text:'进度'},p=>block('',`<div class="pair"><span>${e(p.text)}</span><span>${n(p.value,0,0,100)}%</span></div><div class="progress"><i style="width:${n(p.value,0,0,100)}%"></i></div>`));
add('amount','数据','金额合计',{label:'合计',text:'—'},p=>block('pair',`<span>${e(p.label)}</span><span class="amount">${e(p.text)}</span>`));
add('list','列表','列表',{items:[{label:'项目',text:'—'}]},p=>block('',list(p)));
add('timeline','列表','时间记录',{items:[{label:'记录',text:'—'}]},p=>block('timeline',list(p)));
add('calendar','日程','日历网格',{days:Array.from({length:28},(_,i)=>String(i+1)),selected:0},p=>block('calendar',a(p.days).map((v,i)=>`<span class="day ${i===p.selected?'selected':''}">${e(v)}</span>`).join('')));
add('bubble','对话','消息气泡',{text:'消息内容',right:false},p=>block('bubble '+(p.right?'right':''),txt(p.text)));
add('waveform','对话','录音波形',{},()=>block('wave',[14,24,12,30,18,10,22,30,16,24,12].map(v=>`<span style="height:${v}px"></span>`).join('')));
add('flow-arrow','构图','信息流箭头',{direction:'right'},p=>`<svg class="flow-svg" viewBox="0 0 280 100" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="g-${e(p._id||'a')}" x1="0" x2="1"><stop stop-color="#ffd78b" stop-opacity=".12"/><stop offset="1" stop-color="#ffb75c"/></linearGradient></defs><g ${p.direction==='left'?'transform="translate(280,0) scale(-1,1)"':''}><path d="M0 100C50 31 145 16 244 28L244 12L280 44L244 76L244 60C145 40 65 58 0 100Z" fill="url(#g-${e(p._id||'a')})"/></g></svg>`);
add('connector','构图','虚线连接器',{direction:'right'},p=>`<svg class="flow-svg" viewBox="0 0 240 100" preserveAspectRatio="none" aria-hidden="true"><g ${p.direction==='left'?'transform="translate(240,0) scale(-1,1)"':''}><path d="M5 85H115Q125 85 125 75V30Q125 20 135 20H220" fill="none" stroke="#a4b3c9" stroke-width="3" stroke-dasharray="6 6"/><path d="m220 10 16 10-16 10z" fill="#a4b3c9"/></g></svg>`);
add('stack','构图','内容组合',{children:[{type:'heading',props:{text:'组合标题'}},{type:'skeleton',props:{count:3}}]},p=>block('card-stack',children(p)));
add('grid','构图','双列组合',{children:[{type:'item',props:{text:'项目一'}},{type:'item',props:{text:'项目二'}}]},p=>block('mini-grid',children(p)));
add('caption','基础','图注',{text:'图注'},p=>block('caption',e(p.text)));
function renderBlock(b){if(!b||!R[b.type])throw Error('Unknown component '+b?.type);return R[b.type].draw(b.props||{})}
function art(d){return `<main class="art" id="art" aria-label="${e(d.title)}"><div class="scene ${['blue','lavender','neutral'].includes(d.theme)?d.theme:'blue'}">${a(d.layers).map(l=>`<div class="layer" data-id="${e(l.id)}" data-type="${e(l.type)}" style="left:${n(l.x)}px;top:${n(l.y)}px;width:${n(l.w,300,1)}px;height:${n(l.h,200,1)}px;z-index:${n(l.z,1,0,1000)}" data-qa>${renderBlock({...l,props:{...l.props,_id:l.id}})}</div>`).join('')}</div></main>`}
function documentHTML(d,css){return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${e(d.title)}</title><style>${css}\nhtml,body{margin:0;background:var(--outer)}#art{margin:auto}</style></head><body>${art(d)}</body></html>`}
return {registry:R,art,documentHTML,renderBlock,clone:v=>JSON.parse(JSON.stringify(v))};});
