"use strict";
const {projectURL,navigation,start,full,boards,blocks,tree} = JSON.parse(document.getElementById("payload").textContent);
const $=s=>document.querySelector(s), app=$("#app"), nav=$("#nav");
const e=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const byKey=k=>blocks.find(a=>a.key===k);
const pilot=Object.values(boards).filter(b=>b.edges.length);
const local=location.protocol==="file:";
const hosted=location.pathname.includes("/parts/") || location.pathname.includes("/functional_blocks/");
const here=location.pathname.includes("/parts/")?"../../":"../";
const boardURL=b=>full?"#"+b.id:(local?"#"+start:here+"parts/"+b.project+"/functional_blocks.html");
const link=a=>!local&&hosted&&a.part&&full?here+"parts/"+a.part+"/index.html#"+a.key:"#"+a.key;
const external=(href,text,cls="")=>`<a class="${cls}" target="_blank" rel="noopener" href="${e(href)}">${e(text)}</a>`;
const addresses=new Map(blocks.filter(a=>a.address).map(a=>[a.levels.join("_"),a]));
const github=path=>{
 const entry=addresses.get(path.join("_"));
 if(entry)return projectURL+"/tree/main/parts/"+entry.address;
 const stop=path.findIndex(v=>["sparkfun","adafruit","sparkfun_x","soldered_electronics","dangerousprototypes","electrolama","hanqaqa","jedp"].includes(v));
 return navigation+(stop<0?path:path.slice(0,stop)).join("/");
};
const color=a=>a.color;
const role=a=>`<strong class="role" style="--role:${color(a)}">${e(a.category)}</strong>`;
function identity(path){
 const entry=addresses.get(path.join("_"));
 if(entry)return identity(entry.family)+" / "+external(github(path),entry.address.split("/").pop());
 return '<span class="identity">'+path.map((name,k)=>external(github(path.slice(0,k+1)),name)).join('_<wbr>')+'</span>'
}
const bom=a=>projectURL+"/blob/main/parts/"+boards[a.board].project+"/oomp_normalized/presentation/bom.csv";
const partTarget=(a,i)=>i.github||bom(a);
const refLink=(a,i)=>external(partTarget(a,i),i.ref+(i.units?' '+i.units.join(''):''));
function component(a,i,detail=false){
 const id=i.oomp_id||i.candidate;
 return `<span class="component">${detail?refLink(a,i)+' · ':''}${external(partTarget(a,i),i.value||i.ref,'value')}${id?
  '<span class="partid">'+(i.candidate?'<strong>Candidate · </strong>':'')+external(i.url,id).replace(/>[^<]+<\/a>$/,text=>text.replaceAll('_','_<wbr>'))+'</span>':
  ' · '+external(bom(a),'No match · BOM','unmatched')}</span>`
}
function blockList(parts){
 return `<section class="register"><div class="line"><h2>OOMP block IDs</h2><small>Choose any level to see its variants on GitHub</small></div>${parts.map(a=>
  `<div class="entry" data-key="${a.key}" style="--c:${color(a)}"><b>${a.id}</b>${role(a)}${identity(a.levels)}<a class="cmp" href="${link(a)}">Compare ↗</a></div>`).join("")}</section>`
}
const mm=n=>String(+n.toFixed(2));
const opts=(list,cur)=>list.map(b=>'<option value="'+b.id+'" '+(b.id===cur?"selected":"")+'>'+e(b.title)+'</option>').join("");
const nameOf=b=>(b.owner.toLowerCase()==="sparkfun"?"SparkFun":"Adafruit");
const label=a=>a.items.map(i=>i.ref).join(" · ");
const notes=b=>'<div class="notes"><p><b>Circuit notes</b>'+e(b.note)+'</p><p><b>Check against hardware</b>'+e(b.check)+'</p></div>';
function diagram(b,parts){
 const n=parts.length===8?4:3, w=n===3?206:171,g=n===3?78:70,h=114,extra=parts.length===7?88:0;
 const rects=parts.map((a,i)=>({x:(w+g)*(i===6&&n===3?1:i%n),y:i===6&&n===3?0:extra+(i>=n?h+64:0),h:i===6&&n===3?50:h}));
 const nodes=parts.map((a,i)=>{
  const {x,y,h:height}=rects[i], tiny=height===50;
  const rs=label(a), short=rs.length>21?a.items.slice(0,4).map(t=>t.ref).join(" ")+" +"+(a.items.length-4):rs;
  const title=tiny?a.title:a.title;
  return `<a class="node" data-key="${a.key}" href="${github(a.levels)}" target="_blank" rel="noopener" aria-label="${e(a.id+' '+a.title+' — GitHub navigation')}" style="--c:${color(a)}" transform="translate(${x} ${y})">
   <title>${e(a.part)} · ${e(a.category)}</title>
   <rect class="main" width="${w}" height="${height}" rx="5"/><rect class="bar" fill="var(--c)" width="5" height="${height}" rx="2"/>
   ${tiny?"":`<text x="46" y="23" font-size="12" font-weight="650" fill="var(--c)">${e(a.category.toUpperCase())}</text>`}
   <text x="15" y="${tiny?31:23}" font-family="monospace" font-size="14" fill="var(--c)">${a.id}</text>
   <text x="${tiny?46:15}" y="${tiny?31:50}" font-size="${tiny?16:18}" font-weight="650" fill="#132e30">${e(title)}</text>
   <text x="${w-13}" y="${tiny?31:24}" text-anchor="end" font-size="18" fill="var(--c)">↗</text>
   ${tiny?"":`<text class="sub" x="15" y="73" font-size="13">${e(a.description)}</text><text x="15" y="98" font-size="12" font-family="monospace" fill="var(--c)">${e(short)}</text>`}
  </a>`}).join("");
 const wires=b.edges.map(wire=>{
  let [a,d]=wire.nodes.map(id=>rects[Number(id.slice(1))-1]);
  if(a.y>d.y)[a,d]=[d,a];
  let vertical=a.y!==d.y, x=a.x+(vertical?w/2:w), y=a.y+(vertical?a.h:a.h/2), x2=vertical?x:d.x,y2=vertical?d.y:y;
  return `<g class="wire" data-ends="${wire.nodes.join(' ')}" data-nets="${e(JSON.stringify(wire.nets))}"><title>${e(wire.nets.join(' · '))}</title><line x1="${x}" y1="${y}" x2="${x2}" y2="${y2}"/><path d="M${x} ${y}L${x2} ${y2}" stroke="transparent" stroke-width="15"/><text font-size="13" x="${(x+x2)/2+(vertical?7:0)}" y="${(y+y2)/2+(vertical?4:-8)}" text-anchor="${vertical?'start':'middle'}">${e(wire.label)}</text></g>`
 }).join("");
 return `<svg id="diagram" aria-label="Functional diagram" viewBox="-6 -6 ${(w+g)*n-g+12} ${extra+2*h+76}">${wires+nodes}</svg>`
}
function board(b,parts,view,interactive){
 const [W,H]=b.size,[x,y,w,h]=view;
 const bg='<polygon points="'+b.outline.map(p=>p.join(",")).join(" ")+'" fill="#10473f" stroke="#092f2a" stroke-width=".16"/>';
 const holes=b.holes.map(([u,v,d])=>`<circle cx="${u}" cy="${v}" r="${d/2}" fill="#f6f8f5" stroke="#91c1b3" stroke-width=".11"/>`).join("");
 const tracks=b.tracks.map(([net,u,v,t,z,width,back])=>width?
  `<path class="trace ${back?'back':''}" data-net="${e(net)}" stroke-width="${width*.82}" d="M${u} ${v}L${t} ${z}"/>`:
  `<circle class="via" data-net="${e(net)}" cx="${u}" cy="${v}" r="${t*.38}"/>`).join("");
 const contacts=b.pads.map(([ref,num,u,v,a,c,angle,r,drill,net])=>{
  const owner=parts.find(m=>m.items.some(i=>i.ref===ref&&i.pads.includes(num)));
  const item=owner?.items.find(i=>i.ref===ref);
  const caption=[ref+' · '+num,net,item?.value,item?.oomp_id||(item?.candidate?'Candidate · '+item.candidate:'')].filter(Boolean).join(' · ');
  const body=`<rect class="pad" style="--pad:${owner?color(owner):'#edcc88'}" data-ref="${e(ref)}" data-pin="${e(num)}" data-net="${e(net)}" transform="translate(${u} ${v}) rotate(${angle})" x="${-a/2}" y="${-c/2}" width="${a}" height="${c}" rx="${r}"><title>${e(caption)}</title></rect>`+(drill?`<circle class="drill" cx="${u}" cy="${v}" r="${drill/2}"/>`:"");
  return owner&&interactive?`<a tabindex="-1" class="padlink" data-ref="${e(ref)}" data-key="${owner.key}" href="${e(partTarget(owner,item))}" target="_blank" rel="noopener">${body}</a>`:body;
 }).join("");
 return `<svg class="pcb" aria-label="Front projection of ${e(b.title)}" viewBox="${[x,y,w,h].join(" ")}">${bg+tracks+contacts+holes}<g class="tags"></g></svg>`
}
function light(svg,items=[],nets=[],ref="",all=false){
 const connected=new Set(nets.filter(n=>!["","GND","SHLD"].includes(n)));
 svg.classList.toggle("activeBoard",!!(items.length||nets.length));
 svg.querySelectorAll("[data-net]").forEach(el=>{
  const {net,ref:r,pin}=el.dataset;
  const selected=r?items.some(i=>r===i.ref&&i.pads.includes(pin))||(!items.length&&connected.has(net)):connected.has(net);
  el.classList.toggle("lit",!!selected);el.classList.toggle("hot",!!(r&&r===ref&&selected))
 });
 const f=svg.viewBox.baseVal.width/34, pos=[];
 svg.querySelector(".tags").innerHTML=items.filter(i=>!ref||ref===i.ref).map(i=>{
  const [x,y]=i.pos;
  let dy=0;
  for(let k=0;k<9;k++){dy=k===0?0:(k%2===1?1:-1)*Math.ceil(k/2)*f*1.18;
   if(pos.every(([a,b])=>Math.abs(x-a)>2.7*f||Math.abs(y+dy-b)>f*1.12))break}
  pos.push([x,y+dy]);
  return `<text class="tag" font-size="${f}" x="${x}" y="${y+dy+f*.3}" text-anchor="middle">${e(i.ref)}</text>`
 }).join("")
}
function listen(el,on,off){
 el.addEventListener("pointerenter",on);
 el.addEventListener("pointerleave",off);
 el.addEventListener("focusin",on);
 el.addEventListener("focusout",off);
}
function overview(b){
 const parts=blocks.filter(a=>a.board===b.id), [w,h]=b.size;
 document.title=b.title+" · OOMP";
 nav.innerHTML='<a href="#browse/functional_block">Browse modules</a><label for="boards">Board</label><select id="boards">'+opts(pilot,b.id)+'</select>';
 $("#boards").onchange=ev=>location.hash=ev.target.value;
 app.innerHTML=`<div class="toolbar"><div><div class="eyebrow">${nameOf(b)} · ${b.id}</div><h1>${e(b.title)}</h1><p class="hint">Hover or focus a block to locate it on the PCB. Block names open GitHub. Use Compare for layouts.</p></div><small>${parts.length} blocks &nbsp; / &nbsp; ${w} × ${h} mm</small></div>
 <div class="split"><section><div class="line"><h2>Functional diagram</h2><small>Selected shared nets</small></div>
 <div class="hscroll"><div class="viz">${diagram(b,parts)}</div></div>
 <div class="foot" id="info" aria-live="polite"></div></section>
 <section><div class="line"><h2>PCB placement</h2><div class="legend"><span><i style="background:#b77624"></i>Block pads</span><span><i style="background:#178676"></i>Front</span><span><i style="background:#547bad"></i>Back</span></div></div>
 <div class="viz">${board(b,parts,[-1,-1,w+2,h+2],true)}</div>
 <div class="foot" id="placement"></div></section></div>${blockList(parts)}${notes(b)}`;
 function show(a,wire,ref){
  const nets=wire?JSON.parse(wire.dataset.nets):a?.nets||[];
  const ends=wire?wire.dataset.ends.split(" "):[];
  light($(".pcb"),a?.items,nets,ref);
  document.querySelectorAll(".entry").forEach(el=>el.classList.toggle("active",el.dataset.key===a?.key));
  document.querySelectorAll(".node").forEach(el=>el.classList.toggle("active",el.dataset.key===a?.key||ends.includes(byKey(el.dataset.key).id)));
  document.querySelectorAll(".wire").forEach(el=>el.classList.toggle("active",wire===el||el.dataset.ends.split(" ").includes(a?.id)));
  if(a){
   $("#info").innerHTML=`<b>${e(a.title)}</b> · ${e(a.description)} · <a href="${link(a)}">Compare ${peers(a).length+1} examples</a><div>${identity(a.levels)}</div>`;
   $("#placement").scrollTop=0;
   $("#placement").innerHTML=a.items.filter(i=>!ref||i.ref===ref).map(i=>component(a,i,true)).join("");
  }else if(wire){
   $("#info").innerHTML="<b>Shared signals</b> &nbsp;"+e(nets.join(" · "));
   $("#placement").textContent="Assigned tracks on the selected signals";
  }
 }
 $("#info").textContent="Lines connect shared nets. Ground and secondary branches are omitted.";
 $("#placement").textContent="Hover a pad for its component. Select it for the part record or source BOM.";
 document.querySelectorAll("[data-key]").forEach(el=>listen(el,()=>show(byKey(el.dataset.key),null,el.dataset.ref),()=>show()));
 document.querySelectorAll(".wire").forEach(el=>listen(el,()=>show(null,el),()=>show()));
}
function score(a,b){
 if(a.sig.circuit===b.sig.circuit)return 0;
 if(a.sig.resistor_symmetric===b.sig.resistor_symmetric)return 1;
 if(a.sig.topology===b.sig.topology)return 2;
 return a.path===b.path?3:4
}
function peers(a){
 return blocks.filter(b=>a.group===b.group&&a.board!==b.board).sort((x,y)=>Number(a.path!==x.path)-Number(a.path!==y.path)||score(a,x)-score(a,y))
}
function region(a,detail){
 const [w,h]=boards[a.board].size;
 if(!detail)return [w/2,h/2,w+1.6,h+1.6];
 const pads=boards[a.board].pads.filter(([r,n])=>a.items.some(i=>i.ref===r&&i.pads.includes(n)));
 const xs=pads.map(p=>p[2]),ys=pads.map(p=>p[3]);
 return [(Math.max(...xs)+Math.min(...xs))/2,(Math.max(...ys)+Math.min(...ys))/2,Math.max(...xs)-Math.min(...xs)+6,Math.max(...ys)-Math.min(...ys)+6]
}
function routes(a,b){
 const names=new Set(a.nets);
 const rows=Object.entries(b.routes).filter(([net,v])=>names.has(v.pcb));
 if(!rows.length)return "";
 return '<details class="routes"><summary>Routing · '+rows.length+' whole nets</summary>'+
 '<p>Segment sums across the full board, excluding zone fills and via barrels. Names follow the schematic.</p>'+
 '<table><thead><tr><th>Vias</th><th>Net</th><th>mm</th><th>Tracks</th></tr></thead><tbody>'+
 rows.map(([net,v])=>'<tr><td>'+v.vias+'</td><td>'+e(net)+(v.pcb!==net?' → '+e(v.pcb):'')+'</td><td>'+mm(v.length_mm)+'</td><td>'+v.segments+'</td></tr>').join('')+'</tbody></table></details>'
}
function pair(a,second,detail){
 const others=peers(a);
 const b=others.find(o=>o.key===second)||others[0];
 const parent=boards[a.board], selected=[a,b];
 document.title=a.title+" · Compare blocks · OOMP";
 const canReturn=full||!local;
 nav.innerHTML=canReturn?'<a href="'+boardURL(parent)+'">← '+e(parent.title)+'</a>':'<span class="muted">Offline comparison</span>';
 const relation=['Same numbered connections and role values','Same values with reversible resistor pins exchanged','Same local pin groups, different selections','Related implementations','Related functions'][score(a,b)];
 const matches=relation+' · '+(a.sig.placement===b.sig.placement?'Same relative pad geometry':'Different pad geometry');
 app.innerHTML=`<div class="toolbar"><div><div class="eyebrow">${e(a.group.replaceAll('_',' ').replaceAll('/',' / '))}</div><h1>${e(a.title)}</h1><p class="hint">Compare one example against ${e(parent.title)}. Hover a component to locate it in both views.</p></div><small>${others.length+1} examples</small></div>
 <div class="choices">${others.map(c=>`<a aria-current="${c===b}" href="#${a.key}/vs/${c.key}">${e(boards[c.board].title)}${c.part?'':' · excerpt'}</a>`).join("")}</div>
 <div class="line comparebar"><b>${matches}</b><div class="chips"><button id="whole" aria-pressed="${!detail}">Whole PCB</button><button id="detail" aria-pressed="${detail}">Block close-up</button></div></div>
 <div class="compare"></div>
 <div class="notes"><p><b>Reading the comparison</b>PCB views share one scale, as do the two schematic excerpts. Tracks include branches outside the highlighted block. Ground and shield traces stay muted. Select a schematic to enlarge it.</p><p><b>Review notes</b>${e(parent.check||"Check symbols and pin assignments against the source.")} ${e(boards[b.board].check||"The second view is a source excerpt only.")}</p></div>`;
 $("#detail").onclick=()=>pair(a,b.key,true);
 $("#whole").onclick=()=>pair(a,b.key,false);
 const regions=selected.map(t=>region(t,detail));
 const pcbWidth=Math.max(...regions.map(r=>Math.max(r[2],1.85*r[3])));
 const schWidth=Math.max(...selected.map(t=>Math.max(t.bounds[2]-t.bounds[0],1.85*(t.bounds[3]-t.bounds[1]))));
 selected.forEach((s,index)=>{
  const brd=boards[s.board], [cx,cy]=regions[index];
  const [l,t,r,bt]=s.bounds, dw=(r-l)/schWidth*100,dh=(bt-t)/schWidth*185;
  const article=document.createElement("article");article.className="example";
  const view=[cx-pcbWidth/2,cy-pcbWidth/3.7,pcbWidth,pcbWidth/1.85];
  const sub= s.children||[];
  article.innerHTML=`<div class="line"><h2>${s.part&&canReturn?'<a href="'+boardURL(brd)+'">'+e(brd.title)+'</a>':e(brd.title)}</h2>
    <small>${brd.id} · ${s.part?s.id:"excerpt"}</small></div>
    <p class="desc">${role(s)} ${e(s.title+" · "+s.description)}</p>
    <div class="blockpath">${s.part?'':'Reference only · '}${identity(s.levels)}</div>
    <div class="row title"><b>PCB placement</b><small>${brd.size.join(' × ')} mm</small></div>
    <div class="boardbox">${board(brd,[s],view,true)}</div>
    <div class="inspect">Hover a pad or component to see its part record.</div>\n    <div class="row title"><b>Schematic</b><small>Sheet 1 ↗</small></div>
    <button class="schem" aria-label="Enlarge ${e(brd.title)} schematic"><img alt="KiCad schematic excerpt" style="width:${dw}%;height:${dh}%;left:${50-dw/2}%;top:${50-dh/2}%" src="data:image/png;base64,${s.image}"></button>
    <div class="row title"><b>Components</b><small>${e(s.alias||'Reference only')}</small></div>
    <table><thead><tr><th>Ref</th><th>Value and OOMP ID</th><th>Face</th><th>Centre · mm</th></tr></thead><tbody>${s.items.map(i=>`<tr tabindex="0" data-ref="${e(i.ref)}"><td>${refLink(s,i)}</td><td>${component(s,i)}</td><td>${e(i.side)}</td><td>${i.pos.map(mm).join(", ")}</td></tr>`).join("")}</tbody></table>
    ${sub.length?'<div class="row title"><b>Inside this block</b></div><div class="chips">'+sub.map((n,k)=>'<button data-child="'+k+'">'+e(n.label)+'</button>').join('')+'</div><p class="hint childnote"></p>':''}
    ${routes(s,brd)}<details><summary>Pin assignments and reference</summary><p>${e(s.path)}</p>${s.items.map(i=>'<p>'+component(s,i,true)+' '+e(i.footprint)+(i.candidateNote?' · '+e(i.candidateNote):'')+' · '+e(i.pins.join(" · "))+'</p>').join("")}<p>${(s.part?identity(s.levels):external(bom(s),brd.project))}</p></details>`;
  $(".compare").appendChild(article);
  const svg=article.querySelector("svg"),schem=article.querySelector(".schem");
  function locate(refs){
   const items=refs?s.items.filter(i=>refs.includes(i.ref)):s.items;
   if(refs){
    const panel=article.querySelector(".inspect");
    panel.innerHTML=items.map(i=>component(s,i,true)).join("");
    panel.scrollTop=0;
   }
   light(svg,items,refs?items.flatMap(i=>i.nets):s.nets,refs?.length===1?refs[0]:"");
   article.querySelectorAll("tr[data-ref]").forEach(tr=>tr.classList.toggle('sel',!!refs?.includes(tr.dataset.ref)));
   schem.querySelectorAll(".marker").forEach(m=>m.remove());
   if(refs)for(const i of items)for(const [x,y] of i.schematic){
    const mark=document.createElement("i");mark.className="marker";
    mark.style.left=(50+(x-(l+r)/2)*100/schWidth)+"%";mark.style.top=(50+(y-(t+bt)/2)*185/schWidth)+"%";schem.appendChild(mark)
   }
  }
  locate();
  article.querySelectorAll("tr[data-ref],.padlink").forEach(el=>{
   if(!s.items.some(i=>i.ref===el.dataset.ref))return;
   listen(el,()=>locate([el.dataset.ref]),()=>locate());
   el.onclick=()=>locate([el.dataset.ref])
  });
  article.querySelectorAll("[data-child]").forEach(btn=>{
   const n=sub[+btn.dataset.child];
   function highlight(){locate(n.refs);article.querySelector(".childnote").textContent=n.note}
   listen(btn,highlight,()=>locate());btn.onclick=highlight;
  });
  if(sub.length)article.querySelector(".childnote").textContent=sub[0].note;
  schem.onclick=()=>{
    $("#zoom div").innerHTML='<strong>'+e(brd.title+' · '+s.title)+'</strong><img alt="Schematic detail" src="'+schem.querySelector("img").src+'">';
    $("#zoom").showModal()
  }
 })
}
function browse(id){
 const record=tree[id],ex=byKey(record.example);
 const items=Object.entries(tree).filter(([,n])=>n.parent===id);
 document.title=record.name+' · OOMP';
 nav.innerHTML='<a href="#'+ex.board+'">Board diagrams</a>';
 const trail=[];
 for(let n=id;n;n=tree[n].parent)trail.unshift(n);
 app.innerHTML='<div class="toolbar"><div><div class="eyebrow">OOMP · Module library</div><h1>'+e(record.name)+'</h1><p class="hint">Select an illustration to visit GitHub or choose Explore here to narrow the selection.</p></div><small>'+record.count+' boards</small></div><div class="choices">'+trail.map(n=>'<a href="#browse/'+n+'" aria-current="'+(n===id)+'">'+e(tree[n].name)+'</a>').join('')+'</div><div class="gallery"></div>';
 $(".choices").insertAdjacentHTML("beforebegin",identity(ex.levels.slice(0,trail.length)));
 for(const [pid,node] of items){
  const a=byKey(node.example),b=boards[a.board],w=b.size[0],h=b.size[1];
  const tile=document.createElement("a");
  tile.className="tile";
  const path=a.levels.slice(0,trail.length+1);
  tile.href=github(path);
  tile.target="_blank";
  tile.rel="noopener";
  tile.style.setProperty("--role",node.color);
  tile.innerHTML=role(node)+'<h2>'+e(node.name)+' ↗</h2><p>'+e(b.title+' · '+a.title)+'</p><div class="boardbox">'+board(b,[a],[-1,-1,w+2,h+2],false)+'</div><div class="line"><small>'+e(a.source)+'</small><small>'+node.count+(node.count===1?' board':' boards')+'</small></div>';
  const wrapper=document.createElement("div");
  wrapper.className="branch";
  wrapper.appendChild(tile);
  const design=node.kind==="design";
  wrapper.insertAdjacentHTML("beforeend",identity(path)+`<a class="more" href="${design?link(a):"#browse/"+pid}">${design?"Compare layouts":"Explore here"} →</a>`);
  const svg=tile.querySelector("svg");
  light(svg,a.items,a.nets);
  $(".gallery").appendChild(wrapper);
 }
}
function draw(){
 let [id,other]=(location.hash.slice(1)||start).split("/vs/");
 if(!full&&!byKey(id))id=start;
 const a=byKey(id);
 $("#brand").href=full?"#"+pilot[0].id:(local?"#"+start:here+"functional_blocks/index.html");
 if(full&&id.startsWith("browse/")&&Object.hasOwn(tree,id.slice(7)))browse(id.slice(7));
 else if(a)pair(a,other,false);else overview(pilot.find(b=>b.id===id)||pilot[0]);
 window.scrollTo(0,0)
}
$("#close").onclick=()=>$("#zoom").close();
window.addEventListener("hashchange",draw);draw();
