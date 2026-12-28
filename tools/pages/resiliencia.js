const HANG=20000,OKT=700,LIM=1500,OPEN=4000;
const N={};const init=()=>Object.assign(N,{t:0,next:0,th:[],ok:0,bad:0,fast:0,cb:0,fails:0,since:0,probe:false});init();
const O={down:false,to:false,br:false};
const fail=()=>{N.bad++;N.fails++;if(O.br&&(N.cb===2||N.fails>=3)){N.cb=1;N.since=N.t;N.probe=false}};
const arrive=()=>{if(O.br&&N.cb===1&&N.t-N.since>=OPEN){N.cb=2;N.probe=false}
if(O.br&&(N.cb===1||N.cb===2&&N.probe)){N.fast++;return}
const i=[...Array(10).keys()].find(i=>!N.th[i]);if(i===undefined){N.bad++;return}
if(N.cb===2)N.probe=true;N.th[i]={t:0,d:O.down}};
const tickN=()=>{N.t+=100;if(N.t>=N.next){N.next=N.t+400;arrive()}
N.th.forEach((x,i)=>{if(!x)return;x.t+=100;
if(!x.d&&x.t>=OKT){N.th[i]=null;N.ok++;N.fails=0;if(N.cb===2){N.cb=0;N.probe=false}}
else if(x.d&&(O.to&&x.t>=LIM||x.t>=HANG)){N.th[i]=null;fail()}})};
const showN=()=>{const u=N.th.filter(Boolean).length;$('use').textContent=u+' ⟦de 10 ocupadas‖of 10 busy⟧';
$('th').innerHTML=Array.from({length:10},(_,i)=>{const x=N.th[i];return `<i class="${x&&x.d?'h':''}"><u style="width:${x?Math.min(100,x.d?(O.to?x.t/LIM*100:100):x.t/OKT*100):0}%"></u></i>`}).join('');
[...$('cb').children].forEach((e,i)=>e.className=O.br&&N.cb===i?'on':'');$('cbt').textContent=O.br?'':'⟦desligado‖off⟧';
$('tri').innerHTML=[[N.ok,'⟦cobradas‖charged⟧'],[N.bad,'⟦falharam‖failed⟧'],[N.fast,'⟦plano B imediato‖instant plan B⟧']].map(([n,t])=>`<div><b>${n}</b>${t}</div>`).join('');
const m=u>=10?'⟦A loja travou: não sobra thread para ninguém, nem para quem só quer ver produtos.‖The shop is stuck: no threads left for anyone, not even people just browsing.⟧':O.down?(O.br&&N.cb===1?'⟦Circuito aberto: a loja responde na hora com o plano B e está livre.‖Circuit open: the shop answers right away with plan B and stays free.⟧':O.br&&N.cb===2?'⟦Uma chamada de teste para ver se pagamentos voltou.‖One test call to see whether payments is back.⟧':O.to?'⟦O timeout solta as threads. A loja segue de pé, mas cada tentativa ainda custa 1,5 s.‖The timeout frees the threads. The shop stays up, but each attempt still costs 1.5 s.⟧':'⟦Pagamentos não responde. As threads vão ficando presas…‖Payments isn’t answering. Threads are getting stuck…⟧'):N.cb?'⟦Pagamentos voltou. O circuito vai descobrir no próximo teste.‖Payments is back. The circuit will find out on its next test.⟧':u&&N.th.some(x=>x&&x.d)?'⟦Pagamentos voltou, mas ainda há threads presas em chamadas antigas.‖Payments is back, but some threads are still stuck on old calls.⟧':'⟦Tudo normal: cada cobrança leva menos de 1 segundo.‖All normal: each charge takes less than 1 second.⟧';
if($('st').textContent!==m)$('st').textContent=m};
const tog=(id,k,cb)=>$(id).onclick=()=>{O[k]=!O[k];$(id).setAttribute('aria-pressed',O[k]);cb&&cb();showN()};
tog('down','down',()=>$('down').textContent=O.down?'⟦Religar pagamentos‖Bring payments back⟧':'⟦Derrubar pagamentos‖Take payments down⟧');
tog('to','to');tog('br','br',()=>{N.cb=0;N.fails=0;N.probe=false});
$('again').onclick=()=>{init();showN()};
setInterval(()=>{if(!paused){tickN();showN()}},100);showN();

draw('f1',{nodes:[[110,6,160,'⟦Loja‖Shop⟧','⟦travada‖stuck⟧','hot'],[110,104,160,'⟦Pedidos‖Orders⟧','⟦travado‖stuck⟧','hot'],[110,202,160,'⟦Pagamentos‖Payments⟧','⟦não responde‖not answering⟧','hot']],flows:[['M190 58V104','w',2,2.4],['M190 156V202','w',2,2.4]]});
draw('f2',{nodes:[[110,6,160,'⟦Loja‖Shop⟧','⟦de pé‖up⟧','on'],[110,104,160,'⟦Pedidos‖Orders⟧','⟦responde com plano B‖answers with plan B⟧','on'],[110,202,160,'⟦Pagamentos‖Payments⟧','⟦não responde‖not answering⟧','hot']],flows:[['M175 58V104','w',1,1.4],['M205 104V58','r',1,1.4]],queue:'<path d="M190 156V168M190 190V202" stroke="var(--soft)" stroke-width="2"/><path d="M190 190L210 170" stroke="var(--hot)" stroke-width="3"/>',labels:[[222,183,'⟦circuito aberto‖open circuit⟧']]});
$('f3').innerHTML=[[4,4,372,182,'Retry'],[34,38,312,138,'Circuit breaker'],[64,72,252,94,'Timeout'],[94,106,192,48,'⟦Chamada‖Call⟧']].map(([x,y,w,h,t],i)=>`<g class="n ${i===3?'on':''}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6"/><text class="t" x="190" y="${y+(i===3?29:22)}" text-anchor="middle">${t}</text></g>`).join('');

const a=[20,96,140,'⟦Pedidos‖Orders⟧'],b=c=>[230,96,140,'⟦Pagamentos‖Payments⟧','',c];
const LV=[
[{nodes:[a,b('on')],flows:[['M160 108H230','w',2,1.4],['M230 126H160','r',2,1.4]],labels:[[195,176,'⟦as chamadas passam‖calls go through⟧','middle']]},'⟦Tudo passa, e as falhas são contadas‖Everything goes through, and failures are counted⟧','⟦É o estado normal. O circuito só observa quantas das últimas chamadas falharam.‖This is the normal state. The circuit only watches how many of the latest calls failed.⟧','⟦A taxa de falha passa do limite: vira aberto.‖The failure rate goes over the limit: it opens.⟧'],
[{nodes:[a,b('hot')],flows:[['M80 136V196H120V136','w',1,1.6]],queue:'<path d="M160 116H182M208 116H230" stroke="var(--soft)" stroke-width="2"/><path d="M182 116L202 98" stroke="var(--hot)" stroke-width="3"/>',labels:[[100,218,'⟦plano B na hora‖plan B right away⟧','middle']]},'⟦Nada passa‖Nothing goes through⟧','⟦As chamadas são recusadas sem tocar na rede. O outro serviço ganha tempo para voltar.‖Calls are refused without touching the network. The other service gets time to recover.⟧','⟦Passa o tempo de espera: vira meio-aberto.‖The waiting time is over: it becomes half-open.⟧'],
[{nodes:[a,b('')],flows:[['M160 116H230','w',1,2.2]],labels:[[195,176,'⟦só algumas, de teste‖just a few, as a test⟧','middle']]},'⟦Um teste antes de confiar‖A test before trusting again⟧','⟦Poucas chamadas passam para ver se o serviço voltou. As outras ainda recebem o plano B.‖A few calls go through to see whether the service is back. The rest still get plan B.⟧','⟦Se o teste der certo, fecha. Se falhar, abre de novo.‖If the test works, it closes. If it fails, it opens again.⟧']];
const state=i=>{const [o,t,p,g]=LV[i];draw('lv',o);$('lt').textContent=t;$('lp').textContent=p;$('lg').textContent=g};
press('[data-c]',e=>state(+e.dataset.c));state(0);

const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(11);
const J=Array.from({length:300},rnd);
const hist=m=>{const B=Array(35).fill(0);for(let c=0;c<100;c++){let t=0;for(let k=0;k<3;k++){t+=m===0?1:m===1?2**k:2**k*J[c*3+k];B[Math.min(34,Math.floor(t/7*35-1e-9))]++}}
const mx=Math.max(...B);$('hist').innerHTML=B.map(v=>`<i class="${v>=100?'h':''}" style="height:${v}%"></i>`).join('');
$('pk').textContent=`⟦Pico de ${mx} chamadas juntas‖Peak of ${mx} calls at once⟧`;$('pkt').textContent=['⟦A cada segundo, os 100 voltam juntos. O serviço nem respira.‖Every second, all 100 come back together. The service can’t catch its breath.⟧','⟦O <em>backoff</em> dá mais tempo entre as ondas, mas elas continuam do mesmo tamanho.‖Backoff leaves more time between waves, but they are still the same size.⟧','⟦O sorteio, chamado de jitter, espalha as chamadas. O serviço recebe um fluxo que consegue atender.‖The randomness, called jitter, spreads the calls out. The service gets a flow it can handle.⟧'][m].replace(/<.?em>/g,'')};
press('[data-r]',e=>hist(+e.dataset.r));hist(0);
