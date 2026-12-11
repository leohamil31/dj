/* --- v19: fita, arco de criações, reels + stories, curadoria --- */
(()=>{const E=window.DJESS||[],NG=window.DJNG||{},NOTES=window.DJNOTES||{},FAM=window.DJFAM||{};
 const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,byId=id=>E.find(e=>e.id===id)||{};
 /* 1. fita em S desenhada pelo scroll */
 const rib=$('#fita');if(rib){const ps=$$('#fita .rib-p,#fita .rib-h'),bt=$('#ribBottle'),pet=$('#ribPetals');
  pet.innerHTML=Array.from({length:22},(_,i)=>`<i style="--a:${(i*360/22)|0}deg;--r:${120+Math.random()*180}px;--s:${8+Math.random()*14}px;--o:${(Math.random()*.6+.4).toFixed(2)};--h:${['#E8B23A','#F4B4C6','#C7A3E3','#F6BCA3','#fff'][i%5]}"></i>`).join('');
  const upd=()=>{const r=rib.getBoundingClientRect(),k=Math.max(0,Math.min(1,-r.top/(r.height-innerHeight)));
   ps.forEach(p=>p.style.strokeDashoffset=String(1-Math.min(1,k*1.25)));rib.style.setProperty('--k',k.toFixed(3));
   if(bt)bt.style.transform=`translate(-50%,-50%) rotate(${k*360}deg) scale(${.8+Math.sin(k*Math.PI)*.35})`};
  addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});upd()}
 /* 2. arco de criações (anel visto por dentro) */
 const ring=$('#arcRing');if(ring){
  const C=[['Vela de pote','vela150','e_laya','Cera de coco, pavio de algodão e Laya a 1%.'],['Difusor de varetas','varmadeira','e_ariana','Base para difusor, varetas e Ariana.'],['Sabonete glicerinado','basetransp','e_ladymiss','Base transparente com Lady Miss.'],['Body splash','body','e_girlblush','Kit para iniciante com Girl Blush.'],['Home spray','cil120','e_wild','Frasco cilindro com válvula spray e Wild.'],['Vela em lata','latinha','e_lina','Latinha prata, cera de palma e Lina.'],['Perfume artesanal','cat_perfumaria','e_prohibited','Frasco com válvula luxo e Prohibited.'],['Sabonete coração','coracao','e_ladymiss','Forma de silicone e base branca.'],['Kit lavabo','sqbrilho','e_ariana','Square preto, pump dourado e Ariana.'],['Vela de coco','coco','e_laya','Cera de coco T02, perfeita para potes.']];
  const N=C.length;ring.innerHTML=C.map((c,i)=>{const e=byId(c[2]);return `<article class="arc-card" style="--i:${i};--c:${e.c||'#E8B23A'};--k:${e.k||'#9A6E0E'}"><span class="ac-n">${String(i+1).padStart(2,'0')}</span><div class="ac-img"><img loading="lazy" decoding="async" src="${IMG[c[1]]}" alt="${c[0]}" draggable="false"></div><h3>${c[0]}</h3><p>${c[3]}</p><div class="ac-foot"><em>${e.n||''}</em><span>R$ 5,55</span><button class="ac-add" data-a="${c[2]}">Adicionar +</button></div></article>`}).join('');
  const cards=[...ring.children];let rot=0,vel=0,drag=null,hover=false,last=performance.now();
  const R=()=>Math.max(380,Math.min(900,innerWidth*.62));
  const place=()=>{const r=R(),st=360/N;cards.forEach((c,i)=>{const a=i*st+rot;let d=((a%360)+540)%360-180;const ad=Math.abs(d);
    c.style.transform=`translate(-50%,-50%) translateZ(${r*.86}px) rotateY(${d}deg) translateZ(${-r}px)`;c.style.opacity=ad>72?0:String(Math.min(1,1.25-ad/72));c.style.zIndex=String(200-Math.round(ad));c.style.pointerEvents=ad>40?'none':''})};
  const tick=now=>{const dt=Math.min(.05,(now-last)/1000);last=now;if(!drag){if(Math.abs(vel)>.02){rot+=vel;vel*=.94}else if(!hover&&!RM)rot-=dt*6}place();requestAnimationFrame(tick)};requestAnimationFrame(tick);
  const st=$('#arcStage');st.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')hover=true});st.addEventListener('pointerleave',()=>hover=false);
  st.addEventListener('pointerdown',e=>{if(e.target.closest('.ac-add'))return;drag={x:e.clientX,r:rot,lx:e.clientX,t:performance.now()};st.setPointerCapture(e.pointerId)});
  st.addEventListener('pointermove',e=>{if(!drag)return;rot=drag.r-(e.clientX-drag.x)*.12;const n=performance.now();vel=-(e.clientX-drag.lx)*.12*Math.min(1,16/Math.max(1,n-drag.t));drag.lx=e.clientX;drag.t=n});
  const up=()=>{drag=null};st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);
  ring.addEventListener('click',e=>{const b=e.target.closest('.ac-add');if(b){add(b.dataset.a);b.classList.remove('squash');void b.offsetWidth;b.classList.add('squash')}});
  const tr=$('#arcTrack');const words=['Velas','<i>perfumes</i>','Sabonetes','<i>difusores</i>','Body splash','<i>home spray</i>','Incensos','<i>kits</i>'];tr.innerHTML=(words.map(w=>`<span>${w}</span><b>✦</b>`).join('')).repeat(4)}
 /* 3. reels + visualizador estilo stories */
 const rl=$('#reels');if(rl){
  const S=[['cat_perfumaria','Perfumaria','Bandeja de perfumes com Laya','Monte uma bandeja de perfumes artesanais com a linha premium.','e_laya'],['vela150','Velas','Vela de pote em 3 passos','Derreta a cera, adicione 3% de essência e despeje no pote.','e_lina'],['basetransp','Saboaria','Sabonete cristal','Base glicerinada transparente, corante e Lady Miss.','e_ladymiss'],['varmadeira','Difusores','Difusor de varetas','Vire as varetas a cada semana para renovar o aroma.','e_ariana'],['e_girlblush','Lançamento','Girl Blush chegou','Floral gourmand com excelente difusão.','e_girlblush'],['coco','Insumos','Cera de coco T02','Queima limpa e ótima fixação do aroma.','e_laya'],['body','Iniciante','Kit body splash','Tudo para o seu primeiro body splash.','e_girlblush'],['cat_citric','Essências','Citric Orange','Cítrica, fresca e cheia de energia.','e_wild']];
  rl.innerHTML=S.map((s,i)=>`<button class="reel" data-i="${i}" aria-label="${s[2]}"><img loading="lazy" decoding="async" src="${IMG[s[0]]}" alt=""><span class="rl-n">${String(i+1).padStart(2,'0')}</span><span class="rl-play"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></span><span class="rl-tag">${s[1]}</span><b>${s[2]}</b><span class="rl-t">0:0${5+(i%4)}</span><i class="rl-p"><i></i></i></button>`).join('');
  const rs=[...rl.children];let act=0,play=!RM,t0=performance.now();const D=5200;
  const focus=i=>{act=(i+rs.length)%rs.length;rs.forEach((r,j)=>r.classList.toggle('on',j===act));const r=rs[act];rl.scrollTo({left:r.offsetLeft-rl.clientWidth/2+r.clientWidth/2,behavior:'smooth'});t0=performance.now()};
  let vis=false;new IntersectionObserver(e=>{vis=e[0].isIntersecting},{threshold:.3}).observe(rl);
  const loop=n=>{if(play&&vis&&!rl.matches(':hover')&&$('#story').hidden){const k=(n-t0)/D;const p=rs[act].querySelector('.rl-p i');if(p)p.style.transform=`scaleX(${Math.min(1,k)})`;if(k>=1){p&&(p.style.transform='scaleX(0)');focus(act+1)}}else t0=n-((n-t0));requestAnimationFrame(loop)};
  focus(0);requestAnimationFrame(loop);
  $('#rlPrev').onclick=()=>focus(act-1);$('#rlNext').onclick=()=>focus(act+1);
  $('#rlPlay').onclick=e=>{play=!play;e.currentTarget.innerHTML=play?'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';e.currentTarget.setAttribute('aria-label',play?'Pausar':'Reproduzir')};
  let dn=null;rl.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse')dn={x:e.clientX,s:rl.scrollLeft,m:false}});addEventListener('pointerup',()=>setTimeout(()=>dn=null));rl.addEventListener('pointermove',e=>{if(dn){if(Math.abs(e.clientX-dn.x)>5)dn.m=true;rl.scrollLeft=dn.s-(e.clientX-dn.x)}});
  /* visualizador */
  const st=$('#story'),bars=$('#stBars');let si=0,sp=0,hold=false,sraf,slast;
  bars.innerHTML=S.map(()=>'<i><i></i></i>').join('');
  const show=i=>{si=(i+S.length)%S.length;sp=0;const s=S[si],e=byId(s[4]);$('#stImg').src=IMG[s[0]];$('#stBg').style.backgroundImage=`url(${IMG[s[0]]})`;$('#stTag').textContent=s[1]+(e.n?' · '+e.n:'');$('#stTitle').textContent=s[2];$('#stDesc').textContent=s[3];$('#stAdd').dataset.a=s[4];
   [...bars.children].forEach((b,j)=>b.firstChild.style.transform=`scaleX(${j<si?1:0})`);$('#stImg').classList.remove('kb');void $('#stImg').offsetWidth;$('#stImg').classList.add('kb')};
  const step=n=>{if(st.hidden)return;const dt=n-(slast||n);slast=n;if(!hold)sp+=dt/D;const b=bars.children[si];if(b)b.firstChild.style.transform=`scaleX(${Math.min(1,sp)})`;$('#stTime').textContent='0:0'+Math.min(5,Math.floor(sp*5));if(sp>=1)show(si+1);sraf=requestAnimationFrame(step)};
  const open=i=>{st.hidden=false;document.documentElement.style.overflow='hidden';show(i);slast=0;cancelAnimationFrame(sraf);sraf=requestAnimationFrame(step);requestAnimationFrame(()=>st.classList.add('on'))};
  const close=()=>{st.classList.remove('on');document.documentElement.style.overflow='';setTimeout(()=>{st.hidden=true;cancelAnimationFrame(sraf)},300)};
  rl.addEventListener('click',e=>{const r=e.target.closest('.reel');if(!r||(dn&&dn.m))return;open(+r.dataset.i)});
  $('#stX').onclick=close;$('#stL').onclick=()=>show(si-1);$('#stR').onclick=()=>show(si+1);
  $('#stAdd').onclick=e=>add(e.currentTarget.dataset.a);$('#stLink').onclick=close;
  addEventListener('keydown',e=>{if(st.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(si+1);if(e.key==='ArrowLeft')show(si-1)});
  const fr=$('#stFrame');let sy=null,ht;fr.addEventListener('pointerdown',e=>{if(e.target.closest('button,a'))return;sy=e.clientY;ht=setTimeout(()=>hold=true,180)});
  fr.addEventListener('pointermove',e=>{if(sy!==null){const dy=Math.max(0,e.clientY-sy);fr.style.transform=`translateY(${dy}px) scale(${1-dy/2000})`}});
  const rel=e=>{clearTimeout(ht);hold=false;if(sy===null)return;const dy=e.clientY-sy;sy=null;fr.style.transform='';if(dy>110)close()};fr.addEventListener('pointerup',rel);fr.addEventListener('pointercancel',rel)}
 /* 4. curadoria em pedestais */
 const ed=$('#editStage');if(ed){const pick=['e_ladymiss','e_laya','e_prohibited','e_girlblush','e_wild'],H=[38,58,74,52,34];
  const PYR={e_laya:'Bergamota · flor de laranjeira · baunilha',e_ariana:'Framboesa · rosa · amêndoa',e_prohibited:'Pera · jasmim · vetiver',e_ladymiss:'Tangerina · peônia · almíscar',e_girlblush:'Bergamota · peônia · baunilha',e_wild:'Pimenta · lavanda · cedro',e_lina:'Lichia · rosa · baunilha'};
  ed.insertAdjacentHTML('beforeend',pick.map((id,i)=>{const e=byId(id);return `<div class="ped" style="--x:${10+i*20}%;--h:${H[i]}cqh;--c:${e.c};--k:${e.k};--d:${i*.08}s" tabindex="0"><img src="${IMG[e.b]}" alt="Essência ${e.n}"><div class="ped-col"></div><div class="ped-card"><small>DJM-${String(E.indexOf(e)+1).padStart(3,'0')} · ${FAM[id]||''}</small><b>${e.n}</b><p>${PYR[id]}</p><div><span>R$ 5,55</span><button class="ped-add" data-a="${id}" aria-label="Adicionar ${e.n}">+</button></div></div></div>`}).join(''));
  ed.addEventListener('click',e=>{const b=e.target.closest('.ped-add');if(b){add(b.dataset.a);return}const p=e.target.closest('.ped');if(p){const on=p.classList.contains('show');$$('#editStage .ped').forEach(x=>x.classList.remove('show'));if(!on)p.classList.add('show')}})}
})();
