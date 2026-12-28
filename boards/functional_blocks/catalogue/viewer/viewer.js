(() => {
'use strict';
const $=q=>document.querySelector(q), esc=v=>String(v??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const data=pages[board], id=b=>b.path.join('_');
const style=document.createElement('style');
style.textContent=`
*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#1a3035;font:15px/1.45 system-ui,sans-serif}
main{max-width:1550px;margin:auto;padding:3vw}h1{font-size:clamp(24px,3.6vw,52px);line-height:1.1;margin:.35em 0}
h2,h3,p{margin:.45em 0}h2{font-size:20px}a{color:#155f77;text-underline-offset:3px}small,.path{font:13px/1.5 ui-monospace,monospace;overflow-wrap:anywhere}
.grid,.pair{display:grid;grid-template-columns:minmax(270px,1fr) minmax(0,1.65fr);gap:20px;margin-top:22px}
.pair{grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))}
article,.panel{background:white;border:1px solid #dedfd9;padding:16px;min-width:0;overflow-wrap:anywhere}
article{border-left:6px solid var(--c);margin-bottom:6px;cursor:pointer}
article.active,article:focus-visible{background:color-mix(in srgb,var(--c) 8%,white);outline:2px solid var(--c);outline-offset:-2px}
article strong{color:var(--c)}.list{max-height:81vh;overflow:auto;padding:2px}.panel{align-self:start}
svg{display:block;width:100%;height:clamp(165px,27vh,340px);background:#f7f9f7;margin:.6em 0}
svg g{opacity:.22;cursor:pointer}svg g.on{opacity:1}svg g.on rect{stroke:#162d34;stroke-width:.06}
details{margin:.55em 0}summary{cursor:pointer}table{border-collapse:collapse;width:100%;font-size:14px}
td,th{border-bottom:1px solid #dedfd9;text-align:left;padding:5px 3px}select,button{max-width:100%;font:inherit;padding:6px}
.warn{color:#8d451e}.muted{color:#4f6668}.path a{color:inherit}#compare{scroll-margin-top:10px}
@media(max-width:780px){.grid{grid-template-columns:1fr}.list{max-height:37vh}article{padding:9px}}
`;
document.head.append(style);
const trail=path=>{
 if(path[0]==='board_pattern' && ['adafruit','sparkfun','sparkfun_x','soldered_electronics','electrolama','jedp','dangerousprototypes','hanqaqa'].includes(path.at(-1)))path=path.slice(0,-1);
 const b=path[0]==='functional_block' && Object.values(pages).flatMap(d=>d.blocks).find(b=>b.path===path);
 const stop=b ? b.role.split('/').length+1 : path.length;
 const family=path.slice(0,stop);
 const dest=b && b.address ? data.repo+b.address : data.nav+family.join('/');
 return path.map((s,i)=>`<a href="${esc(i>=stop?dest:data.nav+path.slice(0,i+1).join('/'))}">${esc(s)}</a>`).join('_');
};
function bounds(pts,margin){
 if(!pts.length)return [0,0,1,1];
 const l=pts.reduce(([x,y,X,Y],[a,b])=>[Math.min(a,x),Math.min(b,y),Math.max(a,X),Math.max(b,Y)],[Infinity,Infinity,-Infinity,-Infinity]);
 return [l[0]-margin,l[1]-margin,l[2]-l[0]+2*margin,l[3]-l[1]+2*margin];
}
const pads=b=>b.items.flatMap(x=>x.pads);
function pcb(d,b,zoom){
 const pts=zoom?pads(b):d.outline.flat().concat(d.blocks.flatMap(pads));
 if(!pts.length)return '<p>No mapped copper pads.</p>';
 const box=bounds(pts,2);
 return `<svg class="pcb" aria-label="PCB pad locations" viewBox="${box.join(' ')}">${d.outline.map(a=>`<polyline fill="none" stroke="#819693" stroke-width=".16" points="${a.map(x=>x.join(',')).join(' ')}"/>`).join('')}${d.blocks.map(k=>`<g fill="${esc(k.color)}" data-block="${k.id}" class="${k.id===b.id?'on':''}">${k.items.map(i=>i.pads.map(([x,y,w,h,angle])=>`<rect transform="rotate(${angle} ${x} ${y})" x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}"><title>${esc(i.ref)}</title></rect>`).join('')).join('')}</g>`).join('')}</svg>`;
}
function sheet(d,b){
 const positions=b.items.flatMap(i=>i.sheet.map(x=>[...x,i.ref]));
 // Legacy sheets begin
 if(!positions.length && d.legacy){
  return Object.entries(pictures[d.short]||{}).map(([n,pic])=>
    '<small>Legacy sheet '+esc(n)+' · full drawing, placement unknown</small><svg viewBox="0 0 '+pic[0]+' '+pic[1]+'"><image href="data:image/webp;base64,'+pic[2]+'" width="'+pic[0]+'" height="'+pic[1]+'"/></svg>').join('');
 }
 // Legacy sheets end
 return [...new Set(positions.map(x=>x[0]))].map(n=>{
  const pts=positions.filter(p=>p[0]===n).map(p=>p.slice(1));
  const pic=pictures[d.short]?.[n];
  if(!pic)return `<small>Sheet ${n} · ${esc(pts.map(x=>x[2]).join(', '))}</small>`;
  const box=bounds(pts,b.items.some(i=>i.pins.length>20)?38:18);
  return `<small>Sheet ${n} · schematic placement</small><svg viewBox="${box.join(' ')}"><image href="data:image/webp;base64,${pic[2]}" width="${pic[0]}" height="${pic[1]}"/>${pts.map(([x,y])=>`<circle cx="${x}" cy="${y}" r="5" fill="none" stroke="${b.color}" stroke-width=".45"/>`).join('')}</svg>`;
 }).join('');
}
const component=i=>{
 const pid=i.match||i.candidate;
 return `<details><summary>${esc(i.ref)} · ${esc(i.value)} · ${i.pins.length} pins</summary>${i.warning?`<p class="warn">${esc(i.warning)}</p>`:''}${pid?`${i.candidate?'Candidate only · ':''}<a href="https://oom.lt/${esc(pid)}">${esc(pid)}</a> · <a href="${esc(data.components+pid)}">Part</a>`:'No confirmed match'}<table><tr><th>Pin</th><th>Signal</th><th>Net</th><th>Leaf</th></tr>${i.pins.map(p=>'<tr>'+p.map(v=>`<td>${esc(v)||'—'}</td>`).join('')+'</tr>').join('')}</table></details>`;
};
function describe(d,b,zoom=false){
 return `<h2>${esc(d.title)} · ${b.id}</h2><div class="path">${trail(b.path)}</div><small>${esc(b.layout)} · ${esc(b.signature)}</small>${pcb(d,b,zoom)}<p class="muted">Pad centres and approximate sizes · front view</p>${zoom?sheet(d,b):''}${b.nested.map(x=>`<p><b>${esc(x.label)}</b> · ${esc(x.note)}</p>`).join('')}${b.items.map(component).join('')}<details><summary>${b.nets.length} nets · whole-net segments</summary><table><tr><th>Net</th><th>Shared with</th><th>mm</th><th>Vias</th></tr>${b.nets.map(([n,p,l,v])=>`<tr><td>${esc(n)}</td><td>${esc(p.join(', '))}</td><td>${l??'—'}</td><td>${v??'—'}</td></tr>`).join('')}</table>Excludes zones and via barrels. Connectivity has not been physically tested.</details>`;
}
$('main').innerHTML=`<a href="https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=${esc(board)}">Board square</a> · <small>OOMP / ${esc(board)} · ${data.blocks.length} functional blocks</small><h1>${esc(data.title)}</h1><div class="path">${trail(data.pattern)}</div><p>${esc(data.note)}</p><p class="warn">${esc(data.question)} ${esc(data.issues.slice(0,3).join(' · '))}</p>
<div class="grid"><div class="list">${data.blocks.map(b=>`<article tabindex="0" id="${b.id}" style="--c:${esc(b.color)}"><strong>${b.id} · ${esc(b.title)}</strong> · ${esc(b.description)}<div class="path">${trail(b.path)}</div><small>${esc(b.items.map(i=>i.ref).join(' · '))}</small><div>${esc(b.nets.filter(n=>n[1].length).map(n=>n[0]).slice(0,6).join(' · '))}</div></article>`).join('')}</div><section class="panel" id="detail"></section></div><section id="compare"></section>`;
let selected,token=0;
const scripts={};
function include(file){
 if(!scripts[file])scripts[file]=new Promise((resolve,reject)=>{
  const s=document.createElement('script');s.src=root+file+'.js';s.onload=resolve;s.onerror=reject;document.body.appendChild(s);
 });
 return scripts[file];
}
if(data.sheetIndex){
 const dock=document.createElement('details');
 dock.id='sheets';
 dock.innerHTML='<summary>Full schematic · '+data.sheetIndex.length+' sheets</summary><div class="panel"><div role="group" aria-label="Schematic pages">'+data.sheetIndex.map(([n])=>'<button type="button" data-page="'+n+'" aria-pressed="false">Sheet '+n+'</button>').join(' ')+'</div><p aria-live="polite"></p><img style="display:block;max-width:100%;margin:auto" alt=""></div>';
 $('.grid').before(dock);
 const caption=dock.querySelector('p'),picture=dock.querySelector('img');
 const buttons=dock.querySelectorAll('button');
 let chosen;
 async function openSheet(n){
  chosen=n;
  buttons.forEach(b=>{
   const pressed=Number(b.dataset.page)===n;
   b.setAttribute('aria-pressed',String(pressed));
   b.style.backgroundColor=pressed?'#174b50':'white';
   b.style.color=pressed?'white':'#174b50';
  });
  caption.textContent='Loading sheet '+n;
  try{
   if(!pictures[board])await include(board+'.sheet');
   if(chosen!==n)return;
   const [,source,wires]=data.sheetIndex.find(a=>Number(a[0])===n);
   const blocks=data.blocks.filter(b=>b.items.some(i=>i.sheet.some(p=>Number(p[0])===n)));
   caption.textContent=source+' · '+wires+' wires · '+(blocks.length?blocks.length+' blocks with placements':'No block placements on this sheet');
   picture.alt='Sheet '+n+' of '+data.title;
   picture.src='data:image/webp;base64,'+pictures[board][n][2];
  }catch{picture.removeAttribute('src');caption.textContent='Could not load sheet '+n+'. Open the local board file.';}
 }
 buttons.forEach(b=>b.onclick=()=>openSheet(Number(b.dataset.page)));
 dock.ontoggle=()=>{if(dock.open&&!chosen)buttons[0].click();};
}
function show(b){
 if(selected===b)return;
 selected=b;token++;
 document.querySelectorAll('article').forEach(a=>a.classList.toggle('active',a.id===b.id));
 $('#detail').innerHTML=`<a href="https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=${esc(board)}&amp;block=${esc(b.id)}">Inside this block</a> · <button id="compareButton">Compare examples and schematics</button> ${describe(data,b)}`;
 $('#compare').innerHTML='';
 $('#compareButton').onclick=()=>compare(b);
 $('#detail').querySelectorAll('g').forEach(g=>g.onclick=()=>show(data.blocks.find(x=>x.id===g.dataset.block)));
}
async function compare(b){
 const own=++token,section=$('#compare');
 section.innerHTML=`<h2>${esc(b.title)} · example comparison</h2><div id="choices"></div><div class="pair"><section class="panel" id="left"></section><section id="right"></section></div>`;
 section.scrollIntoView();
 try{
  if(!pictures[board])await include(board+'.sheet');
  if(own!==token)return;
  $('#left').innerHTML=describe(data,b,true);
  const key=b.role.replaceAll('/','_');
  if(!peers[key])await include('roles/'+key);
  if(own!==token)return;
  const list=peers[key].filter(([s,k])=>s!==board||k!==b.id);
  if(!list.length){$('#choices').textContent='Single example in this role.';return;}
  $('#choices').innerHTML=`<select aria-label="Comparison board">${list.map(([s,k,t],i)=>`<option value="${i}">${esc(t)} · ${s} / ${k}</option>`).join('')}</select>`;
  const choose=async()=>{
   const index=$('select').value,[s,k]=list[index];
   try{
    if(!pages[s])await include(s);
    if(!pictures[s])await include(s+'.sheet');
    if(own!==token||$('select').value!==index)return;
    const other=pages[s],peer=other.blocks.find(x=>x.id===k);
    $('#right').className='panel';
    $('#right').innerHTML=`<strong>${id(b)===id(peer)?'Same design':b.signature===peer.signature?'Matching circuit signature · review bindings':'Different circuit signature'}</strong>${describe(other,peer,true)}`;
   }catch{if(own===token)$('#right').textContent='Peer unavailable. Open the complete local catalogue.';}
  };
  $('select').onchange=choose;await choose();
 }catch{if(own===token)$('#choices').textContent='Open the full catalogue for other boards.';}
}
document.querySelectorAll('article').forEach((a,i)=>{
 ['mouseenter','focus','click'].forEach(name=>a.addEventListener(name,()=>show(data.blocks[i])));
 a.onkeydown=e=>{if(e.key==='Enter')show(data.blocks[i]);};
});
if(data.blocks.length)show(data.blocks.find(b=>b.id===location.hash.slice(1))||data.blocks[0]);
else $('#detail').textContent='No supported electrical partition. See evidence and review notes.';
})();
