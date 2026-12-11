
/* --- v20: cursor contextual, botões magnéticos, revelar imagens, parallax, partículas --- */
(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,FINE=matchMedia('(pointer:fine) and (min-width:901px)').matches;
 /* cursor com rótulo e imã */
 if(FINE&&!RM){const r=$('.cur-r'),d=$('.cur');if(r&&d){
  const L=[['.vit-b.on','Explorar'],['.vit-fan','Arraste'],['.reel','Play'],['.reels,.swbar','Arraste'],['.arc-card .ac-img,.arc-stage','Arraste'],['.card-media,.ct,.lc','Ver'],['.ped','Notas'],['.swc','Sentir']];
  document.addEventListener('pointerover',e=>{const t=e.target;if(!t.closest)return;let lab='';if(!t.closest('button,a')||t.closest('.reel,.ct,.lc')){for(const[s,l]of L){if(t.closest(s)){lab=l;break}}}
   r.dataset.l=lab;r.classList.toggle('lbl',!!lab);const snap=!lab&&t.closest('.btn,.icon-btn,.vit-arrow,.chip,.tabbar a');r.classList.toggle('snap',!!snap);r.classList.remove('big')},true)}}
 /* botões magnéticos em tudo */
 if(FINE&&!RM){$$('.btn,.icon-btn,.vit-arrow,.wa-float,.ac-add,.ped-add').forEach(b=>{if(b.classList.contains('mag'))return;b.classList.add('mag');
  b.addEventListener('pointermove',e=>{const q=b.getBoundingClientRect();b.style.translate=`${(e.clientX-q.left-q.width/2)*.25}px ${(e.clientY-q.top-q.height/2)*.3}px`});
  b.addEventListener('pointerleave',()=>{b.style.translate=''})})}
 /* revelar imagens e cards ao rolar */
 const ob=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ob.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
 const mark=()=>{if(RM)return;$$('.card-media img,.lc img,.about-photo img,.ac-img,.ct .th').forEach((el,i)=>{if(el.dataset.rv)return;el.dataset.rv=1;el.classList.add('rv');el.style.setProperty('--rvd',((i%4)*.07)+'s');ob.observe(el)});
  $$('#grid .card').forEach((el,i)=>{if(el.dataset.rvc)return;el.dataset.rvc=1;el.classList.add('rvc');el.style.setProperty('--rvd',((i%4)*.08)+'s');ob.observe(el)})};
 mark();new MutationObserver(()=>requestAnimationFrame(mark)).observe(document.body,{childList:true,subtree:true});
 /* parallax suave nas fotos grandes (PC e celular) */
 if(!RM){const P=()=>$$('.about-photo img,.hero-photo img,.lc .lc-media img');let tk=false;
  addEventListener('scroll',()=>{if(tk)return;tk=true;requestAnimationFrame(()=>{tk=false;const h=innerHeight;P().forEach(im=>{const r=im.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>h)return;const k=(r.top+r.height/2-h/2)/h;im.style.translate=`0 ${(k*-26).toFixed(1)}px`})})},{passive:true})}
 /* partículas ao adicionar / favoritar */
 const burst=(x,y,c)=>{if(RM)return;for(let i=0;i<12;i++){const s=document.createElement('i');s.className='burst';const a=i/12*6.283+Math.random()*.4,r=30+Math.random()*34;s.style.cssText=`left:${x-3}px;top:${y-3}px;--bx:${Math.cos(a)*r}px;--by:${Math.sin(a)*r}px;--bc:${c}`;document.body.appendChild(s);setTimeout(()=>s.remove(),750)}};
 document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-a],[data-fav],#vitAdd,#sfAdd,#kitAdd,#stAdd,.ac-add,.ped-add');if(!b)return;const q=b.getBoundingClientRect();burst(q.left+q.width/2,q.top+q.height/2,b.hasAttribute('data-fav')?'#E2557A':(Math.random()<.5?'#E9C76B':'#6B2824'))});
})();
