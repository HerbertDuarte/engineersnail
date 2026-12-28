// passo: [quem, texto, estoque depois, explicação, estilo]
const RC=[[
[0,'⟦Lê o estoque: 1‖Reads stock: 1⟧',1,'⟦Ana vê uma unidade e segue para a compra.‖Ana sees one unit and goes on to buy.⟧'],
[1,'⟦Lê o estoque: 1‖Reads stock: 1⟧',1,'⟦Bruno também vê uma unidade. Os dois acham que podem comprar.‖Bruno sees one unit too. Both think they can buy.⟧'],
[0,'⟦Grava 0 e confirma‖Writes 0 and commits⟧',0,'⟦Ana comprou. Bruno não ficou sabendo.‖Ana bought it. Bruno doesn’t know.⟧'],
[1,'⟦Grava 0 e confirma‖Writes 0 and commits⟧',0,'⟦Dois pedidos, um item. O estoque diz 0, e nada parece errado.‖Two orders, one item. Stock says 0, and nothing looks wrong.⟧','bad']],
[[0,'⟦Lê e trava: 1‖Reads and locks: 1⟧',1,'⟦Ana reservou a linha até terminar.‖Ana holds the row until she is done.⟧'],
[1,'⟦Tenta ler… espera‖Tries to read… waits⟧',1,'⟦Bruno fica na fila: a linha está travada.‖Bruno waits in line: the row is locked.⟧','wait'],
[0,'⟦Grava 0, confirma e solta‖Writes 0, commits, releases⟧',0,'⟦Ana comprou e liberou a linha.‖Ana bought it and released the row.⟧'],
[1,'⟦Lê o estoque: 0‖Reads stock: 0⟧',0,'⟦Só agora Bruno lê, e já vê o valor certo.‖Only now does Bruno read, and he sees the right value.⟧'],
[1,'⟦“Acabou o estoque”‖“Out of stock”⟧',0,'⟦Uma venda só. O preço foi a espera de Bruno.‖A single sale. The price was Bruno’s wait.⟧']],
[[0,'⟦Lê 1, versão 7‖Reads 1, version 7⟧',1,'⟦Ana lê o valor e também a versão da linha.‖Ana reads the value and the row’s version too.⟧'],
[1,'⟦Lê 1, versão 7‖Reads 1, version 7⟧',1,'⟦Bruno lê o mesmo, sem esperar.‖Bruno reads the same, without waiting.⟧'],
[0,'⟦Grava se for 7: ok, vira 8‖Writes if 7: ok, now 8⟧',0,'⟦A versão ainda era 7, então a gravação valeu.‖The version was still 7, so the write counted.⟧'],
[1,'⟦Grava se for 7: recusado‖Writes if 7: refused⟧',0,'⟦A versão já é 8. Nenhuma linha muda, e o código percebe.‖The version is already 8. No row changes, and the code notices.⟧','bad'],
[1,'⟦Lê de novo: 0‖Reads again: 0⟧',0,'⟦Bruno tenta outra vez e vê que acabou. Uma venda só, e ninguém esperou.‖Bruno tries again and sees it is gone. A single sale, and nobody waited.⟧']]];
let mode=0,at=0;
const lanes=(id,steps,n,names)=>$(id).innerHTML=`<b>${names[0]}</b><b>${names[1]}</b>`+steps.slice(0,n).map(([w,t,,,c=''],i)=>{const d=`<div class="${c}">${t}</div>`,e='<div class="no"></div>';return w?e+d:d+e}).join('');
const race=()=>{const s=RC[mode];lanes('race',s,at,['Ana','Bruno']);$('stock').textContent=at?s[at-1][2]:1;$('st').textContent=at?s[at-1][3]:'⟦Resta 1 unidade. Toque em “Próximo passo”.‖1 unit left. Tap “Next step”.⟧';$('nx').disabled=at>=s.length;$('nx').style.opacity=at>=s.length?.45:1};
$('nx').onclick=()=>{if(at<RC[mode].length)at++;race()};$('again').onclick=()=>{at=0;race()};
press('[data-m]',b=>{mode=+b.dataset.m;at=0;race()});at=2;race();

draw('f1',{nodes:[[120,6,140,'⟦Transferência‖Transfer⟧'],[20,130,150,'Ana','−100','on'],[210,130,150,'Bruno','⟦não recebeu‖got nothing⟧','hot']],flows:[['M160 46L95 130','w',1,1.7],['M220 46L252 88','w',1,1.2]],queue:'<path d="M247 88l18 18M265 88l-18 18" stroke="var(--hot)" stroke-width="4" fill="none"/>'});
draw('f2',{nodes:[[120,6,140,'⟦Transferência‖Transfer⟧'],[30,118,150,'Ana','−100'],[200,118,150,'Bruno','+100']],flows:[['M160 46L105 118','w',1,1.6],['M220 46L275 118','w',1,1.6]],queue:'<rect x="16" y="104" width="348" height="80" rx="8" fill="none" stroke="var(--blue)" stroke-width="2.5" stroke-dasharray="6 4"/>',labels:[[190,94,'⟦Uma transação‖One transaction⟧','middle']]});
const q=[[20,8,120,'Ana'],[240,8,120,'Bruno'],[20,130,120,'⟦Produto‖Product⟧ 1'],[240,130,120,'⟦Produto‖Product⟧ 2']];
draw('f3',{nodes:q.map((n,i)=>[...n,'',i<2?'hot':'']),flows:[['M80 48V130','w',1,1.5],['M300 48V130','w',1,1.5],['M130 48L240 130','r',1,1.9,,'dash'],['M250 48L140 130','r',1,1.9,,'dash']],labels:[[72,92,'⟦tem‖has⟧','end'],[310,92,'⟦tem‖has⟧'],[190,74,'⟦quer‖wants⟧','middle']]});
draw('f4',{nodes:q.map((n,i)=>[...n,'',i===0?'on':'']),flows:[['M80 48V130','w',1,1.5],['M140 150H240','w',1,1.6],['M240 34L140 134','r',1,2.2,,'dash']],labels:[[72,92,'⟦tem‖has⟧','end'],[212,96,'⟦espera na porta‖waits at the door⟧']]});

const L4=['Read uncommitted','Read committed','Repeatable read','Serializable'];
const AN=[
[[[0,'⟦Muda o preço para 10‖Changes the price to 10⟧'],[1,'⟦Lê o preço: 10‖Reads the price: 10⟧',,,'bad'],[0,'⟦Desiste: ROLLBACK‖Gives up: ROLLBACK⟧'],[1,'⟦Vende por 10, um preço que nunca valeu‖Sells for 10, a price that never counted⟧',,,'bad']],'⟦Ler o que ainda não foi confirmado‖Reading what isn’t committed yet⟧','⟦B usou um valor que A desistiu de gravar.‖B used a value that A gave up on writing.⟧',1],
[[[0,'⟦Lê o saldo: 100‖Reads the balance: 100⟧'],[1,'⟦Grava 40 e confirma‖Writes 40 and commits⟧'],[0,'⟦Lê de novo: 40‖Reads again: 40⟧',,,'bad']],'⟦A mesma linha muda no meio‖The same row changes halfway⟧','⟦A leu a mesma linha duas vezes e recebeu valores diferentes. Uma conta feita com os dois sai errada. O nome técnico é leitura não repetível.‖A read the same row twice and got different values. Any sum using both comes out wrong.⟧',2],
[[[0,'⟦Conta os pedidos de hoje: 5‖Counts today’s orders: 5⟧'],[1,'⟦Insere um pedido e confirma‖Inserts an order and commits⟧'],[0,'⟦Conta de novo: 6‖Counts again: 6⟧',,,'bad']],'⟦Aparecem linhas novas‖New rows show up⟧','⟦Nenhuma linha lida mudou, mas surgiu outra que atende ao mesmo filtro.‖None of the rows read changed, but another one matching the same filter appeared.⟧',3],
[[[0,'⟦Há 2 médicos de plantão?‖Are 2 doctors on call?⟧'],[1,'⟦Há 2 médicos de plantão?‖Are 2 doctors on call?⟧'],[0,'⟦Sim: tiro o meu e confirmo‖Yes: removes mine, commits⟧'],[1,'⟦Sim: tiro o meu e confirmo‖Yes: removes mine, commits⟧',,,'bad']],'⟦Duas decisões certas, um resultado errado‖Two right decisions, one wrong result⟧','⟦Cada um mudou uma linha diferente, então não houve conflito. Ficou zero médico de plantão, e a regra era ter ao menos um.‖Each changed a different row, so there was no clash. No doctor is left on call, and the rule was to have at least one.⟧',3]];
const anom=i=>{const [s,t,p,n]=AN[i];lanes('an',s,9,['A','B']);$('at').textContent=t;$('ap').textContent=p;$('al').innerHTML=L4.map((l,k)=>`<li class="${k<n?'x':''}">${l}</li>`).join('')};
press('[data-a]',b=>anom(+b.dataset.a));anom(0);
