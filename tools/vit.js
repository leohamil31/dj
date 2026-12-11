/* --- vitrine de essências: leque diagonal, selo giratório, palavra gigante --- */
(()=>{const sec=$('#essencias');if(!sec)return;
 const ESS=[
  {id:'e_laya',b:'b_laya',n:'Laya',c:'#C7A3E3',k:'#5E2F93',t:'Essência Oleosa Premium',i:'Inspiração olfativa: Valaya · Parfums de Marly',d:'Quente, envolvente e sofisticada. Use 1% na receita: é mais concentrada que as essências comuns.'},
  {id:'e_ariana',b:'b_ariana',n:'Ariana',c:'#EDB1CF',k:'#A33A74',t:'Essência Oleosa Premium',i:'Inspiração olfativa: Oriana · Parfums de Marly',d:'Doce, floral e marcante. Uma das favoritas para difusores de varetas e home spray.'},
  {id:'e_prohibited',b:'b_prohibited',n:'Prohibited',c:'#A9C3E8',k:'#1F4C8F',t:'Essência Oleosa Premium',i:"Inspiração olfativa: L'Interdit · Givenchy",d:'Intensa e misteriosa, com ótima fixação. Ideal para velas e sprays com assinatura própria.'},
  {id:'e_ladymiss',b:'b_ladymiss',n:'Lady Miss',c:'#F4B4C6',k:'#B83463',t:'Essência Oleosa Premium',i:'Inspiração olfativa: Miss Dior · Christian Dior',d:'Feminina e elegante, inspirada em um clássico. Perfeita para kits de presente e body splash.'},
  {id:'e_girlblush',b:'b_girlblush',n:'Girl Blush',c:'#F6BCA3',k:'#C24A2C',t:'Essência Exclusiva Ginger',i:'Inspiração olfativa: Good Girl Blush · Carolina Herrera',d:'Delicada e frutada, com excelente difusão em velas, sabonetes e ambientes.'},
  {id:'e_wild',b:'b_wild',n:'Wild',c:'#AEC3D1',k:'#24465C',t:'Essência Exclusiva Ginger',i:'Inspiração olfativa: Sauvage · Dior',d:'Fresca e amadeirada, com caráter marcante. Combina com velas de pote e difusores.'},
  {id:'e_lina',b:'b_lina',n:'Lina',c:'#F3D29A',k:'#A8741E',t:'Essência Exclusiva Ginger',i:'Inspiração olfativa: Delina · Parfums de Marly',d:'Floral, leve e aconchegante. Para aromatizar a casa todos os dias.'}];
 const N=ESS.length,fan=$('#vitFan'),word=$('#vitWord'),brush=$('#vitBrush'),dots=$('#vitDots'),pill=$('#vitPill');
 // selo em estrela (16 pontas)
 (()=>{let d='';for(let i=0;i<32;i++){const a=i/32*Math.PI*2-Math.PI/2,r=i%2?150:172;d+=(i?'L':'M')+(200+r*Math.cos(a)).toFixed(1)+' '+(200+r*Math.sin(a)).toFixed(1)}$('.vit-seal .star').setAttribute('d',d+'Z')})();
 fan.innerHTML=ESS.map((e,i)=>`<button class="vit-b" role="option" data-i="${i}" aria-label="${e.n}"><span class="fl"><img src="${IMG[e.b]}" alt="Essência ${e.n}" draggable="false"></span></button>`).join('');
 dots.innerHTML=ESS.map((e,i)=>`<button role="tab" data-i="${i}" aria-label="${e.n}"></button>`).join('');
 $('#vitPetals').innerHTML=Array.from({length:16},(_,i)=>{const s=10+Math.random()*18;return `<i style="left:${Math.random()*100}%;top:${Math.random()*100}%;width:${s}px;height:${s*.55}px;--r:${(Math.random()*360)|0}deg;--x:${(Math.random()*120-60)|0}px;--y:${(Math.random()*90-45)|0}px;--d:${7+Math.random()*7}s;--w:${i%3?0:1}"></i>`}).join('');
 const items=[...fan.children],dts=[...dots.children];
 let pos=0,cur=0,target=0;const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const wrapK=k=>{k=((k%N)+N)%N;return k>N/2?k-N:k};
 function layout(p){const W=sec.clientWidth,mob=W<760,sp=mob?W*.30:Math.min(260,W*.17),H=sec.clientHeight;
  items.forEach((el,i)=>{const k=wrapK(i-p),a=Math.abs(k);
   const x=k*sp,y=-k*sp*(mob?.30:.42)+a*a*(mob?10:16);
   const s=Math.max(.34,1-a*(mob?.30:.26)),r=k*7;
   el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) rotate(${r}deg) scale(${s})`;
   el.style.zIndex=String(100-Math.round(a*10));el.style.opacity=a>3.2?0:String(1-Math.max(0,a-2.2)*.8);
   el.style.filter=a>.5?`saturate(${1-a*.12}) brightness(${1-a*.06})`:'none';el.classList.toggle('on',a<.5)})}
 function paint(i){const e=ESS[i];sec.style.setProperty('--c',e.c);sec.style.setProperty('--k',e.k);
  word.innerHTML=[...e.n].map((ch,j)=>`<b style="--j:${j}">${ch===' '?'&nbsp;':ch}</b>`).join('');
  word.parentElement.classList.remove('go');void word.offsetWidth;word.parentElement.classList.add('go');
  $('#vitNum').textContent=String(i+1).padStart(2,'0');$('#vitType').textContent=e.t;$('#vitDesc').textContent=e.d;$('#vitInsp').textContent=e.i;
  dts.forEach((d,j)=>{d.classList.toggle('on',j===i);d.setAttribute('aria-selected',j===i)});
  items.forEach((el,j)=>el.setAttribute('aria-selected',j===i))}
 function go(d){target=Math.round(target)+d;t0=performance.now()}
 function to(i){let k=wrapK(i-target);target=Math.round(target)+k;t0=performance.now()}
 // animação: mola suave entre posições
 let vel=0,last=performance.now(),drag=null,t0=performance.now(),vis=true;
 const tick=now=>{const dt=Math.min(.05,(now-last)/1000);last=now;
  if(!drag){const f=RM?1:1-Math.exp(-dt*9);pos+=(target-pos)*f}
  layout(pos);const c=((Math.round(pos)%N)+N)%N;if(c!==cur){cur=c;paint(cur)}
  if(vis&&!drag&&!RM&&!sec.matches(':hover')&&now-t0>5200){go(1)}
  requestAnimationFrame(tick)};
 paint(0);requestAnimationFrame(tick);
 new IntersectionObserver(es=>{vis=es[0].isIntersecting},{threshold:.3}).observe(sec);
 $('#vitPrev').onclick=()=>go(-1);$('#vitNext').onclick=()=>go(1);
 dts.forEach(d=>d.onclick=()=>to(+d.dataset.i));
 // arrastar
 fan.addEventListener('pointerdown',e=>{drag={x:e.clientX,p:pos,m:false,t:performance.now()};fan.setPointerCapture(e.pointerId)});
 fan.addEventListener('pointermove',e=>{if(!drag)return;const W=sec.clientWidth,sp=W<760?W*.30:Math.min(260,W*.17);const dx=e.clientX-drag.x;if(Math.abs(dx)>6)drag.m=true;pos=drag.p-dx/sp;target=pos});
 const end=e=>{if(!drag)return;const m=drag.m;drag=null;target=Math.round(pos);t0=performance.now();
  if(!m){const b=e.target.closest&&e.target.closest('.vit-b');if(b){const i=+b.dataset.i;if(i===cur){typeof openModal==='function'&&openModal(ESS[i].id)}else to(i)}}};
 fan.addEventListener('pointerup',end);fan.addEventListener('pointercancel',end);
 // roda do mouse (horizontal ou com shift) e setas
 let wl=0;sec.addEventListener('wheel',e=>{const d=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:(e.shiftKey?e.deltaY:0);if(!d)return;e.preventDefault();const n=performance.now();if(n-wl>380){go(d>0?1:-1);wl=n}},{passive:false});
 sec.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){go(1);e.preventDefault()}if(e.key==='ArrowLeft'){go(-1);e.preventDefault()}});
 addEventListener('keydown',e=>{if(e.target!==document.body)return;const r=sec.getBoundingClientRect();if(r.bottom<100||r.top>innerHeight*.5)return;if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});
 // pílula "Ver" que segue o cursor
 if(matchMedia('(pointer:fine)').matches){fan.addEventListener('pointermove',e=>{const r=sec.getBoundingClientRect(),on=!!(e.target.closest&&e.target.closest('.vit-b.on'));pill.style.transform=`translate(${e.clientX-r.left}px,${e.clientY-r.top}px)`;pill.classList.toggle('show',on&&!drag);pill.textContent=on?'Ver':'Girar'});
  fan.addEventListener('pointerleave',()=>pill.classList.remove('show'))}
 $('#vitAdd').onclick=e=>{const b=e.currentTarget,im=items[cur].querySelector('img');typeof fly==='function'&&fly(im);add(ESS[cur].id);b.classList.remove('squash');void b.offsetWidth;b.classList.add('squash')};
 addEventListener('resize',()=>layout(pos));
})();
