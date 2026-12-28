// Busca do site. O índice de cada idioma (/busca/pt.json e /busca/en.json) sai de tools/build.py
// e só é baixado quando alguém abre a lupa.
(()=>{
const b=document.querySelector('.site .lupa');if(!b||!window.HTMLDialogElement)return;
const pt=b.dataset.l==='pt',T=pt?{ph:'Ex.: kafka, cache, p99',lab:'Pesquisar no site',x:'Fechar',all:'Todos os temas',none:'Nada encontrado para',hint:'Tente uma palavra só, ou veja todos os temas:',err:'Não foi possível carregar a busca. Confira a conexão e tente de novo.',load:'Carregando…',more:n=>n===1?'Ver mais 1 trecho':`Ver mais ${n} trechos`,sum:n=>n===1?'1 tema encontrado':`${n} temas encontrados`}
:{ph:'E.g. kafka, cache, p99',lab:'Search the site',x:'Close',all:'All topics',none:'Nothing found for',hint:'Try a single word, or see all topics:',err:'Search could not load. Check your connection and try again.',load:'Loading…',more:n=>n===1?'See 1 more passage':`See ${n} more passages`,sum:n=>n===1?'1 topic found':`${n} topics found`};
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
// Uma letra vira sempre uma letra, para a posição valer também no texto original.
const plain=s=>s.replace(/[^\x00-\x7f]|[A-Z]/g,c=>{const n=c.normalize('NFD')[0].toLowerCase();return n.length===c.length?n:c});
const an=/[a-z0-9]/;
const hits=(t,w)=>{const r=[];for(let i=t.indexOf(w);i>=0;i=t.indexOf(w,i+w.length))if(!i||!an.test(t[i-1])||!an.test(w[0]))r.push([i,i+w.length]);return r};
const paint=(s,h,a=0,z=s.length)=>{let o='',p=a;for(const [i,j] of h.sort((x,y)=>x[0]-y[0]))if(i>=p&&j<=z){o+=esc(s.slice(p,i))+'<mark>'+esc(s.slice(i,j))+'</mark>';p=j}return o+esc(s.slice(p,z))};
const all=(p,ws)=>ws.flatMap(w=>hits(p,w));
const snip=(s,p,ws)=>{const h=all(p,ws);if(!h.length)return s.length>120?esc(s.slice(0,s.lastIndexOf(' ',120)))+'…':esc(s);const f=Math.min(...h.map(x=>x[0]));let a=Math.max(0,f-50),z=Math.min(s.length,f+110);
if(a)a=Math.min(f,s.indexOf(' ',a)+1||f);if(z<s.length){const e=s.lastIndexOf(' ',z);if(e>f+12)z=e}return (a?'…':'')+paint(s,h,a,z)+(z<s.length?'…':'')};
let D,inp,out,sum,data;
const list=()=>`<ul>${data.map(t=>`<li><a href="${t.u}"><b>${esc(t.t)}</b></a></li>`).join('')}</ul>`;
const show=()=>{if(!data)return;const q=inp.value.trim(),ws=[...new Set(plain(q).split(/[^a-z0-9]+/).filter(Boolean))];
if(!ws.length||(ws.length===1&&ws[0].length<2)){sum.textContent=T.all;out.innerHTML=list();return}
const R=[];for(const t of data){const inT=ws.filter(w=>hits(t.pt,w).length),S=t.s.map(s=>{const H=ws.filter(w=>hits(s.ph,w).length),X=ws.filter(w=>hits(s.px,w).length),n=new Set([...H,...X]);return {s,n,v:n.size*10+H.length*5+Math.min(4,all(s.px,ws).length)}}).filter(o=>o.n.size);
if(!ws.every(w=>inT.includes(w)||S.some(o=>o.n.has(w))))continue;S.sort((a,b)=>b.v-a.v);R.push({t,S,v:inT.length*100+(S[0]?S[0].v:0)*2+Math.min(20,S.length)})}
R.sort((a,b)=>b.v-a.v);
if(!R.length){sum.textContent=`${T.none} “${q}”`;out.innerHTML=`<p>${T.hint}</p>`+list();return}
sum.textContent=T.sum(R.length);
const item=({s})=>`<li><a href="${s.u}"><span>${paint(s.h,all(s.ph,ws))}</span><small>${snip(s.x,s.px,ws)}</small></a></li>`;
out.innerHTML=R.map(({t,S})=>`<section><h3><a href="${t.u}">${paint(t.t,all(t.pt,ws))}</a></h3><ul>${S.slice(0,3).map(item).join('')}</ul>${S.length>3?`<details><summary>${T.more(S.length-3)}</summary><ul>${S.slice(3).map(item).join('')}</ul></details>`:''}</section>`).join('')};
const load=async()=>{if(data)return show();sum.textContent=T.load;out.innerHTML='';try{const r=await fetch(`/busca/${b.dataset.l}.json`);if(!r.ok)throw 0;const j=await r.json();
data=j.map(t=>({...t,pt:plain(t.t),s:t.s.map(([a,h,x])=>({h,x,u:t.u+(a?'#'+a:''),ph:plain(h),px:plain(x)}))}));show()}catch{sum.textContent=T.err}};
const open=()=>{if(!D){D=document.createElement('dialog');D.className='busca';D.setAttribute('aria-label',T.lab);
D.innerHTML=`<form role="search"><input type="search" aria-label="${T.lab}" placeholder="${T.ph}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"><button type="button">${T.x}</button></form><p class="sum" aria-live="polite"></p><div class="res"></div>`;
document.body.append(D);inp=D.querySelector('input');sum=D.querySelector('.sum');out=D.querySelector('.res');
inp.oninput=show;D.querySelector('form').onsubmit=e=>{e.preventDefault();inp.blur()};D.querySelector('button').onclick=()=>D.close();
D.onclick=e=>{if(e.target===D||e.target.closest('a'))D.close()}}
if(!D.open)D.showModal();inp.focus();inp.select();load()};
b.onclick=open;
addEventListener('keydown',e=>{if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)&&!document.querySelector('dialog[open]')){e.preventDefault();open()}});
})();
