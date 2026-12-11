/* --- v21: logo na abertura, seção ativa no menu, nome da seção no celular --- */
(()=>{const $=q=>document.querySelector(q),$$=q=>[...document.querySelectorAll(q)];
 const lg=$('#in2Logo'),src=$('.logo img.l-dark');if(lg&&src)lg.src=src.src;
 const menu=$('.menu');if(!menu)return;
 const ind=document.createElement('span');ind.className='menu-ind';menu.prepend(ind);
 const links=$$('.menu a[href^="#"]');
 const NAMES={essencias:'Vitrine',lancamentos:'Lançamentos',anatomia:'Anatomia',fita:'Da fórmula',criacoes:'Criações',paleta:'Paleta',kit:'Monte seu kit',bastidores:'Bastidores',fragrancia:'Fragrância',curadoria:'Curadoria',categorias:'Catálogo',produtos:'Produtos','quem-somos':'Quem somos',canais:'Onde comprar',frete:'Frete',faq:'Dúvidas',comece:'Fale com a gente',contato:'Contato'};
 const secs=Object.keys(NAMES).map(id=>document.getElementById(id)).filter(Boolean);
 const now=document.createElement('div');now.className='sec-now';now.setAttribute('aria-hidden','true');const nav=$('.nav');nav&&nav.appendChild(now);
 let cur='';
 const upd=()=>{const y=innerHeight*.38;let act=null;for(const s of secs){const r=s.getBoundingClientRect();if(r.top<=y&&r.bottom>y){act=s}}
  const id=act?act.id:'';if(id===cur)return;cur=id;
  const l=links.find(a=>a.getAttribute('href')==='#'+id);
  links.forEach(a=>a.classList.toggle('on',a===l));
  if(l){const mr=menu.getBoundingClientRect(),r=l.getBoundingClientRect();ind.style.width=r.width+'px';ind.style.transform=`translateX(${r.left-mr.left}px)`;ind.style.opacity='1'}else ind.style.opacity='0';
  now.innerHTML=id?`<span>${NAMES[id]}</span>`:'';now.classList.toggle('show',!!id&&scrollY>200)};
 addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});addEventListener('resize',()=>{cur='';upd()});setTimeout(upd,400);
})();
