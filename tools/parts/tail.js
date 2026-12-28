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

const svgs=[...document.querySelectorAll('svg')],pause=$('pause');
const setPause=p=>{paused=p;svgs.forEach(s=>p?s.pauseAnimations():s.unpauseAnimations());pause.setAttribute('aria-pressed',p);pause.textContent=p?'⟦Animar‖Play⟧':'⟦Pausar‖Pause⟧'};
pause.onclick=()=>setPause(pause.getAttribute('aria-pressed')!=='true');
if(matchMedia('(prefers-reduced-motion:reduce)').matches)setPause(true);
