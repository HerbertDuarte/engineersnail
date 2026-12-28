const px=`................o...o.
................o...o.
....oooooooo....o...o.
..oohhhhhhhhoo..o...o.
.ohhhhhhhhhhhho.obbbbbo
.ocoohhhhhhoocoobwbbwbo
.oclcoooooocccoobobbobo
.oclccccccccccoobbbbbbo
.ooclccccccccoobpbbbbpo
.ocoooooooooocoobbbbbo.
.oclcccccccccco.obbbo..
.ooclccccccccooobbbbo..
.ocooooooooooocobbbbo..
.oclccccccccccobbbbbo..
.ooclcccccccoobbbbbo...
obboooooooooobbbbbbo...
obbbbbbbbbbbbbbbbbo....
.ooooooooooooooooo.....`.split('\n');
const col={o:'var(--snail,#191917)',h:'#8fc4e0',c:'#245f7c',l:'#4f93b5',b:'#f4dc9b',w:'#fffefa',p:'#e98f8f'};
document.querySelectorAll('.snail').forEach(e=>{e.setAttribute('viewBox','0 0 23 18');e.setAttribute('shape-rendering','crispEdges');e.innerHTML=px.map((r,y)=>[...r].map((c,x)=>col[c]?`<rect x="${x}" y="${y}" width="1.02" height="1.02" fill="${col[c]}"/>`:'').join('')).join('')});
document.querySelectorAll('.stack td').forEach(c=>c.dataset.l=c.closest('table').rows[0].cells[c.cellIndex].textContent);

// "Pausar" (#pause) afeta só o bloco em que está; "Pausar todas" (#pauseAll) afeta a página.
const svgs=[...document.querySelectorAll('svg')],one=$('pause'),all=$('pauseAll'),block=one&&one.closest('.hero');
const freeze=(l,p)=>l.forEach(s=>p?s.pauseAnimations():s.unpauseAnimations());
const setOne=p=>{paused=p;freeze(svgs.filter(s=>block.contains(s)),p);one.setAttribute('aria-pressed',p);one.textContent=p?'⟦Animar‖Play⟧':'⟦Pausar‖Pause⟧'};
const setAll=p=>{if(one)setOne(p);paused=pausedAll=p;freeze(svgs,p);document.querySelectorAll('.snail').forEach(s=>s.style.animationPlayState=p?'paused':'');all.setAttribute('aria-pressed',p);all.textContent=p?'⟦Animar tudo‖Play all⟧':'⟦Pausar todas as animações‖Pause all animations⟧'};
if(one)one.onclick=()=>setOne(!paused);all.onclick=()=>setAll(!pausedAll);
if(matchMedia('(prefers-reduced-motion:reduce)').matches)setAll(true);
