/* --- v18: paleta, monte seu kit, encontre sua fragrância --- */
(()=>{const E=window.DJESS,NG=window.DJNG,NOTES=window.DJNOTES,FAM=window.DJFAM;if(!E)return;
 const PYR={e_laya:['Aldeídos, bergamota','Flor de laranjeira, pêssego','Almíscar branco, baunilha'],
  e_ariana:['Framboesa, cereja','Rosa, jasmim','Amêndoa, baunilha'],
  e_prohibited:['Pera, bergamota','Flor de laranjeira, jasmim, tuberosa','Vetiver, patchouli'],
  e_ladymiss:['Tangerina, rosa','Lírio-do-vale, peônia','Almíscar, madeiras'],
  e_girlblush:['Bergamota, pimenta-rosa','Peônia, ylang-ylang','Baunilha, almíscar'],
  e_wild:['Bergamota, pimenta','Lavanda, gerânio','Âmbar, cedro'],
  e_lina:['Lichia, ruibarbo, bergamota','Rosa, peônia','Baunilha, almíscar']};
 const prem=e=>/Premium/.test(e.t),dose=e=>prem(e)?1:3;
 const brl=v=>v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
 const PR=5.55;
 /* paleta (swatch bar) */
 const bar=$('#swbar');if(bar){bar.innerHTML=E.map((e,i)=>{const n=NOTES[e.id][0];return `<article class="swc reveal" style="--c:${e.c};--k:${e.k};--d:${(i%7)*.05}s;--tilt:${i%2?3:-3}deg" tabindex="0">
   <span class="swc-n">${String(i+1).padStart(2,'0')}</span><span class="swc-fam">${FAM[e.id]}</span>
   <div class="swc-stage"><i class="swc-note">${NG[n]}</i><img loading="lazy" decoding="async" src="${IMG[e.b]}" alt="Essência ${e.n}"></div>
   <h3>${e.n}</h3><em>${e.t.replace('Essência ','')}</em>
   <div class="swc-bars"><div><span>Dosagem</span><b>${dose(e)}%</b><i style="--v:${dose(e)/3}"></i></div><div><span>Rendimento</span><b>${prem(e)?'3×':'1×'}</b><i style="--v:${prem(e)?1:.34}"></i></div></div>
   <div class="swc-foot"><span>${brl(PR)}</span><button class="icon-btn glass tint" data-a="${e.id}" aria-label="Adicionar ${e.n}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></button></div>
  </article>`}).join('');
  $$('#swbar .reveal').forEach(el=>typeof io!=='undefined'&&io.observe(el));
  bar.addEventListener('click',e=>{const c=e.target.closest('.swc');if(!c||e.target.closest('button'))return;c.classList.remove('pop');void c.offsetWidth;c.classList.add('pop')});
  // arrastar com o mouse no computador
  let dn=null;bar.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;dn={x:e.clientX,s:bar.scrollLeft}});addEventListener('pointerup',()=>dn=null);
  bar.addEventListener('pointermove',e=>{if(dn){bar.scrollLeft=dn.s-(e.clientX-dn.x)}});
 }
 /* monte seu kit */
 const pick=$('#kitPick');if(pick){const sel=[];
  pick.innerHTML=E.map((e,i)=>`<button class="kp" data-i="${i}" style="--c:${e.c};--k:${e.k}"><img src="${IMG[e.b]}" alt=""><span>${e.n}</span></button>`).join('');
  const slots=$$('#kitTray .kit-slot'),dots=$$('#kitDots i');
  const draw=()=>{slots.forEach((s,j)=>{const e=sel[j]!==undefined?E[sel[j]]:null;s.classList.toggle('full',!!e);s.style.setProperty('--c',e?e.c:'transparent');s.innerHTML=e?`<img src="${IMG[e.b]}" alt="${e.n}"><b>${e.n}</b><button class="ks-x" data-j="${j}" aria-label="Tirar ${e.n}">×</button>`:`<span>${j+1}</span>`});
   dots.forEach((d,j)=>d.classList.toggle('on',j<sel.length));$('#kitCount').textContent=sel.length;$('#kitTotal').textContent=brl(sel.length*PR);
   const ok=sel.length===3;$('#kitAdd').disabled=!ok;$('.kit-box').classList.toggle('done',ok);
   $$('#kitPick .kp').forEach(b=>b.classList.toggle('on',sel.includes(+b.dataset.i)))};
  pick.addEventListener('click',e=>{const b=e.target.closest('.kp');if(!b)return;const i=+b.dataset.i;const k=sel.indexOf(i);if(k>=0){sel.splice(k,1);draw();return}if(sel.length>=3){const t=$('#kitTray');t.classList.remove('shake');void t.offsetWidth;t.classList.add('shake');return}
   // voo até a bandeja
   const im=b.querySelector('img'),slot=slots[sel.length],a=im.getBoundingClientRect(),z=slot.getBoundingClientRect();
   const f=im.cloneNode();f.className='kit-fly';f.style.cssText=`left:${a.left}px;top:${a.top}px;width:${a.width}px;height:${a.height}px`;document.body.appendChild(f);
   requestAnimationFrame(()=>{f.style.transform=`translate(${z.left+z.width/2-a.left-a.width/2}px,${z.top+z.height/2-a.top-a.height/2}px) scale(${Math.min(2.2,z.height/a.height*.7)}) rotate(-8deg)`;f.style.opacity='.2'});
   setTimeout(()=>{f.remove();sel.push(i);draw();slot.classList.add('land');setTimeout(()=>slot.classList.remove('land'),500)},520)});
  $('#kitTray').addEventListener('click',e=>{const x=e.target.closest('.ks-x');if(!x)return;sel.splice(+x.dataset.j,1);draw()});
  $('#kitClear').onclick=()=>{sel.length=0;draw()};
  $('#kitAdd').onclick=()=>{if(sel.length<3)return;sel.forEach(i=>add(E[i].id,1,true));typeof toast==='function'&&toast('Kit com 3 essências adicionado ao pedido');sel.length=0;draw()};
  draw()}
 /* encontre sua fragrância */
 const sf=$('#fragrancia');if(sf){let cur=0,app='Vela';
  const APPS={Perfume:'perfumes',Vela:'velas','Sabonete':'sabonetes','Body Splash':'body splash','Difusor':'difusores','Home Spray':'home spray'};
  $('#sfApps').innerHTML=Object.keys(APPS).map(a=>`<button data-a="${a}" class="${a===app?'on':''}">${a}</button>`).join('');
  $('#sfPills').innerHTML=E.map((e,i)=>`<button role="tab" data-i="${i}" style="--c:${e.c};--k:${e.k}"><i></i>${e.n}</button>`).join('');
  const set=i=>{cur=i;const e=E[i],p=PYR[e.id];sf.style.setProperty('--sc',e.c);sf.style.setProperty('--sk',e.k);
   ['sfName','sfStripName'].forEach(id=>$('#'+id).textContent=e.n);$('#sfFam').textContent=FAM[e.id]+' · '+e.t;
   [1,2,3].forEach(n=>{const d=$('#sfN'+n);d.textContent=p[n-1];d.classList.remove('flip');void d.offsetWidth;d.classList.add('flip')});
   $$('#sfPills button').forEach((b,j)=>{b.classList.toggle('on',j===i);b.setAttribute('aria-selected',j===i)});
   sf.classList.remove('pour');void sf.offsetWidth;sf.classList.add('pour');dosage()};
  const dosage=()=>{const e=E[cur];$('#sfDose').innerHTML=`Para <b>${APPS[app]}</b>: use <b>${dose(e)}%</b> de essência na receita${prem(e)?' (mais concentrada, rende mais)':''}.`};
  $('#sfApps').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;app=b.dataset.a;$$('#sfApps button').forEach(x=>x.classList.toggle('on',x===b));dosage()});
  $('#sfPills').addEventListener('click',e=>{const b=e.target.closest('button');if(b)set(+b.dataset.i)});
  $('#sfAdd').onclick=e=>{add(E[cur].id);const b=e.currentTarget;b.classList.remove('squash');void b.offsetWidth;b.classList.add('squash')};
  $('#sfSee').onclick=()=>{window.DJvitTo&&window.DJvitTo(cur);$('#essencias').scrollIntoView({behavior:'smooth'})};
  set(0)}
})();
