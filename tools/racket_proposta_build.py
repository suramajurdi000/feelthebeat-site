import re,sys
src='/home/claude/feelthebeat-site/site/racketclubsp/index.html'
h=open(src).read()
def cut(a,b):
    global h
    i=h.index(a);j=h.index(b,i);h=h[:i]+h[j:]
# ticket block (incluso) from inscricao
tk=re.search(r'<div class="ticket rv">.*?</div></div>',h).group(0)
# replace inscricao section
i=h.index('<!-- INSCRIÇÃO · branco -->');j=h.index('<!-- FAQ · branco -->')
INV='''<!-- INVESTIMENTO · proposta -->
<section class="sec w" id="invest"><div class="in">
  <div class="rv"><span class="lbl">Investimento</span>
  <h2>Seu lugar <span class="gt">na manhã</span></h2>
  <p class="lead one" id="pvsub">Os valores abaixo foram preparados para você e valem por tempo limitado.</p></div>
  <div class="pv rv"><div class="pvl" id="pvrows"></div><div class="pvr"><small>Proposta válida até</small><b id="pvdate"></b><div class="pvcd" id="pvcd"></div></div></div>
  <div class="pay rv"><span><b>Pagamento:</b> Pix à vista ou boleto bancário parcelado, com quitação até 20 dias antes do evento. Os lugares são confirmados por ordem de pagamento.</span></div>
  <div class="rv" style="margin-top:22px"><a class="btn g bump" id="ctaF2" href="https://inscricao.feelthebeatglobal.com.br/racket/">Quero confirmar minha inscrição <svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></a></div>
  '''+tk+'''
  <div class="nx rv"><div><span class="lbl">Próximo passo</span><h3>Sua manhã <b>começa hoje</b></h3><p>Preencha a sua ficha de inscrição e a nossa equipe entra em contato para combinar a forma de pagamento. Quem garante antes escolhe primeiro as atividades da trilha.</p></div><a class="btn g bump" id="ctaF" href="https://inscricao.feelthebeatglobal.com.br/racket/">Quero confirmar minha vaga <svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></a></div>
</div></section>

'''
h=h[:i]+INV+h[j:]
# links
h=h.replace('href="#ficha"','href="#invest"').replace('href="#inscricao"','href="#invest"')
h=h.replace('<a href="#invest">Inscrição</a>','<a href="#invest">Investimento</a>')
h=h.replace('>Quero participar<','>Ver minha proposta<').replace('>Garantir minha inscrição ','>Ver minha proposta ').replace('>Garantir minha vaga<','>Ver minha proposta<').replace('>Garantir minha inscrição<','>Ver minha proposta<')
# hero name
h=h.replace('<span class="eyb"><i></i>28 de fevereiro de 2027 · Racket Club Morumbi</span>','<span class="eyb"><i></i>Proposta personalizada · 28 de fevereiro de 2027</span><div class="pname" id="pname" hidden>Para <b id="pnm"></b></div>',1)
# remove edit bar
h=re.sub(r'<div class="edbar edt" id="edbar">.*?</div>\n','',h)
# paths
h=re.sub(r'(?<=["\'`(])(m|b)/',r'../\1/',h)
h=h.replace("$('ledm').innerHTML=","if($('ledm'))$('ledm').innerHTML=")
# title/meta
h=re.sub(r'<title>[^<]*</title>','<title>Proposta · Feel the Beat Race x Racket Club</title>',h,count=1)
h=h.replace('<head>','<head><meta name="robots" content="noindex,nofollow">',1)
CSS='''
.pname{margin:14px 0 6px;font-size:clamp(20px,2.4vw,30px);font-weight:200;color:#fff}.pname b{font-weight:900}
.pv{margin-top:50px;display:grid;grid-template-columns:1.5fr 1fr;gap:16px}
@media(max-width:860px){.pv{grid-template-columns:1fr}}
.pvl{border:1px solid #e8e4ee;border-radius:28px;padding:10px 30px;background:#fff}
.prow{display:flex;justify-content:space-between;align-items:center;gap:18px;padding:20px 0;border-bottom:1px solid #eee}
.prow:last-child{border-bottom:0}.prow span{color:#5a5560;font-size:15.5px;line-height:1.4}.prow span small{display:block;font-size:11px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#DA0D41;margin-bottom:4px}
.prow b{font-size:19px;font-weight:800;white-space:nowrap;text-align:right}.prow b s{font-weight:300;color:#9a95a0;font-size:15px;margin-right:6px}
.prow.total b{font-size:30px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:900}.prow.total span{color:#000;font-weight:800}
.pvr{border-radius:28px;padding:30px;background:#000;color:#fff;display:flex;flex-direction:column;justify-content:center;gap:6px;position:relative;overflow:hidden}
.pvr::before{content:"";position:absolute;left:0;right:0;top:0;height:6px;background:var(--grad)}
.pvr small{font-size:11px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#ffffff99}.pvr>b{font-size:24px;font-weight:800}
.pvcd{display:flex;gap:10px;margin-top:16px}.pvcd .pd{flex:1;background:#ffffff14;border-radius:14px;padding:12px 6px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px}.pvcd .pd b{display:block;font-size:28px;font-weight:900;line-height:1}.pvcd .pd small{font-size:10px;letter-spacing:.14em;color:#ffffffa0}
.nx{margin-top:30px;border-radius:32px;padding:44px;background:var(--grad);color:#fff;display:flex;align-items:center;justify-content:space-between;gap:30px;flex-wrap:wrap}
.nx .lbl{color:#fff}.nx h3{font-size:clamp(30px,3.4vw,44px);font-weight:200;line-height:1.05;margin-top:10px}.nx h3 b{font-weight:900}.nx p{max-width:560px;margin-top:12px;color:#ffffffe0;line-height:1.6}
.nx .btn{background:#fff;color:#000}
.pmsg{min-height:70vh;display:flex;align-items:center;text-align:center}.pmsg .in{max-width:720px}.pmsg h2{margin-top:14px}.pmsg p{margin:18px auto 0;color:#5a5560;line-height:1.7}.pmsg .btn{margin-top:30px}
'''
h=h.replace('</style>',CSS+'</style>',1)
JS=r'''<script>
(function(){
const SALT='FTB-RC-2027-sj',VALID=4,WA='5511942509557',ANCHOR=680,PRICE={i:620,s:580,g:580},ACOMP=340;
const h53=(str,seed=0)=>{let h1=0xdeadbeef^seed,h2=0x41c6ce57^seed;for(let i=0,ch;i<str.length;i++){ch=str.charCodeAt(i);h1=Math.imul(h1^ch,2654435761);h2=Math.imul(h2^ch,1597334677)}h1=Math.imul(h1^(h1>>>16),2246822507);h1^=Math.imul(h2^(h2>>>13),3266489909);h2=Math.imul(h2^(h2>>>16),2246822507);h2^=Math.imul(h1^(h1>>>13),3266489909);return (4294967296*(2097151&h2)+(h1>>>0)).toString(36)};
const rdK=t=>{if(!t||t.indexOf('.')<0)return null;const [b,s]=t.split('.');if(h53(SALT+b).slice(0,6)!==s)return null;try{const a=decodeURIComponent(escape(atob(b.replace(/-/g,'+').replace(/_/g,'/')))).split('~');const d=a[4]?new Date(parseInt(a[4],36)*864e5).toISOString().slice(0,10):'';return{n:a[0],p:Math.max(0,+a[1]||0),c:a[2]||'i',a:Math.max(0,+a[3]||0),d}}catch(_){return null}};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const R=n=>'R$ '+Math.round(n).toLocaleString('pt-BR');
const expOf=d=>{const e=new Date(d+'T23:59:59-03:00');e.setDate(e.getDate()+VALID);return e};
const Q=new URLSearchParams(location.search),K=Q.get('k'),o=rdK(K);
let st='invalid';if(o&&/^\d{4}-\d{2}-\d{2}$/.test(o.d)&&(o.p+o.a)>0)st=Date.now()>expOf(o.d).getTime()?'expired':'ok';
const nome=o&&o.n?String(o.n).trim():'';
if(st!=='ok'){
  const top=document.getElementById('top'),hero=document.getElementById('hero');
  [...document.body.children].forEach(el=>{if(el!==top&&!/^(STYLE|SCRIPT|svg|LINK|TITLE)$/i.test(el.tagName)&&el.tagName!=='svg')el.remove()});
  const t=st==='expired'?{e:'Proposta encerrada',h:'Esta proposta <span class="gt">expirou</span>',p:'O prazo desta proposta'+(nome?' para <b>'+esc(nome)+'</b>':'')+' terminou. Fale com a nossa equipe para receber uma proposta atualizada para o Feel the Beat Race x Racket Club.',m:'Minha proposta do Feel the Beat Race x Racket Club expirou e quero receber uma nova.'+(nome?' ('+nome+')':'')}
   :{e:'Proposta personalizada',h:'Esta proposta <span class="gt">é pessoal</span>',p:'Este link não está completo. Fale com a nossa equipe para receber a sua proposta do Feel the Beat Race x Racket Club.',m:'Quero receber a minha proposta do Feel the Beat Race x Racket Club.'};
  const s=document.createElement('section');s.className='sec w pmsg';s.innerHTML='<div class="in"><span class="lbl">'+t.e+'</span><h2>'+t.h+'</h2><p>'+t.p+'</p><a class="btn g" href="https://wa.me/'+WA+'?text='+encodeURIComponent(t.m)+'" target="_blank" rel="noopener">Falar com a equipe</a><p><a href="/racketclubsp/" style="color:inherit">Conheça o Feel the Beat Race x Racket Club</a></p></div>';
  top.style.background='#0c1f2c';top.querySelectorAll('nav,a.btn').forEach(e=>e.style.display='none');top.after(s);return;
}
document.getElementById('pnm').textContent=nome||'você';document.getElementById('pname').hidden=!nome;
document.title='Proposta · Feel the Beat Race x Racket Club'+(nome?' · '+nome:'');
const c=PRICE[o.c]?o.c:'i',per=PRICE[c];
const LAB={i:'Ingresso Participante · 1º lote',s:'Condição Ex-alunos · SJ Club',g:'Condição especial para grupo'};
let rows='';
if(o.p)rows+=`<div class="prow"><span><small>Sua condição</small>${LAB[c]}${o.p>1?' · '+o.p+' participantes':''}</span><b><s>${R(ANCHOR)}</s>${R(per)}${o.p>1?' cada':''}</b></div>`;
if(o.a)rows+=`<div class="prow"><span><small>Acompanhante</small>Café da manhã e talk${o.a>1?' · '+o.a+' acompanhantes':''}</span><b>${R(ACOMP)}${o.a>1?' cada':''}</b></div>`;
const tot=o.p*per+o.a*ACOMP;
rows+=`<div class="prow total"><span>Investimento total</span><b>${R(tot)}</b></div>`;
document.getElementById('pvrows').innerHTML=rows;
const exp=expOf(o.d);document.getElementById('pvdate').textContent=exp.toLocaleDateString('pt-BR',{day:'2-digit',month:'long',year:'numeric',timeZone:'America/Sao_Paulo'});
const cd=document.getElementById('pvcd'),p2=n=>String(n).padStart(2,'0');
const tick=()=>{let ms=Math.max(0,exp-Date.now());const D=Math.floor(ms/864e5);ms-=D*864e5;const H=Math.floor(ms/36e5);ms-=H*36e5;const M=Math.floor(ms/6e4);const S=Math.floor((ms-M*6e4)/1e3);cd.innerHTML=`<div class="pd"><b>${p2(D)}</b><small>DIAS</small></div><div class="pd"><b>${p2(H)}</b><small>HORAS</small></div><div class="pd"><b>${p2(M)}</b><small>MIN</small></div><div class="pd"><b>${p2(S)}</b><small>SEG</small></div>`};tick();setInterval(tick,1000);
['ctaF','ctaF2'].forEach(i=>{const a=document.getElementById(i);if(a)a.href='https://inscricao.feelthebeatglobal.com.br/racket/?k='+encodeURIComponent(K)});
})();
</script>
'''
i=h.rindex('</body>');h=h[:i]+JS+h[i:]
open(sys.argv[1],'w').write(h)
print('ok',len(h))
