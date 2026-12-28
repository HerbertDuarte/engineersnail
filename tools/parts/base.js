const $=i=>document.getElementById(i);
const node=([x,y,w,t,s,c=''])=>{const h=s?52:40;return `<g class="n ${c}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5"/><text class="t" x="${x+w/2}" y="${y+(s?22:25)}" text-anchor="middle">${t}</text>${s?`<text class="s" x="${x+w/2}" y="${y+41}" text-anchor="middle">${s}</text>`:''}</g>`};
const mark=(k,id)=>id?`<circle class="${k}" r="11"/><text class="k" y="4.5" text-anchor="middle">${id}</text>`:k==='r'?'<circle class="r" r="5"/>':'<rect class="w" x="-5" y="-5" width="10" height="10"/>';
const flow=([d,k,n,dur,ids])=>Array.from({length:n},(_,i)=>`<g>${mark(k,ids&&ids[i])}<animateMotion path="${d}" dur="${dur}s" begin="-${(dur*(i+.4)/n).toFixed(2)}s" repeatCount="indefinite"/></g>`).join('');
const edge=([d,k,n,dur,ids,cls=''])=>`<path class="e ${cls}" d="${d}"/>`;
const label=([x,y,t,a='start'])=>`<text class="s" x="${x}" y="${y}" text-anchor="${a}">${t}</text>`;
const queue=(y,p)=>p.map((row,j)=>[...row].map((k,i)=>`<g transform="translate(${130+i*20} ${y+j*17})">${mark(k)}</g>`).join('')).join('');
const draw=(id,o)=>{$(id).innerHTML=(o.noEdge?'':o.flows.map(edge).join(''))+o.flows.map(flow).join('')+(o.queue||'')+o.nodes.map(node).join('')+(o.labels||[]).map(label).join('')};

const still=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
let paused=false,pausedAll=false,RUN=0;
const press=(q,f)=>{const bs=[...document.querySelectorAll(q)];bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));f(b)})};
const travel=(layer,d,ms,done=()=>{},k='w',id)=>{const run=RUN,ns='http://www.w3.org/2000/svg',p=document.createElementNS(ns,'path'),g=document.createElementNS(ns,'g');p.setAttribute('d',d);g.innerHTML=mark(k,id);$(layer).append(g);const L=p.getTotalLength(),t0=performance.now();
const step=()=>{if(run!==RUN)return g.remove();const f=Math.min(1,(performance.now()-t0)/ms),q=p.getPointAtLength((still()?.5:f)*L);g.setAttribute('transform',`translate(${q.x} ${q.y})`);if(f<1)requestAnimationFrame(step);else{g.remove();done()}};step()};
