/* --- vista explodida: número gigante + flocos dourados --- */
(()=>{const st=$('#xvSteps'),num=$('#xvNum'),cv=$('#xvFlakes');if(!st||!num)return;
 const upd=()=>{const lis=[...st.children];let k=0;lis.forEach((l,i)=>{if(l.classList.contains('on'))k=i});const v=String(k+1).padStart(2,'0');if(num.textContent!==v){num.textContent=v;num.classList.remove('flip');void num.offsetWidth;num.classList.add('flip')}};
 new MutationObserver(upd).observe(st,{subtree:true,attributes:true,attributeFilter:['class']});upd();
 if(!cv||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const c=cv.getContext('2d');let W=0,H=0,vis=false,F=[];
 const size=()=>{const d=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;c.setTransform(d,0,0,d,0,0)};
 const mk=()=>({x:Math.random()*W,y:-20-Math.random()*H,s:3+Math.random()*7,v:.4+Math.random()*1.1,a:Math.random()*6.28,va:(Math.random()-.5)*.05,w:Math.random()*6.28});
 size();F=Array.from({length:W<700?28:60},mk).map(f=>(f.y=Math.random()*H,f));addEventListener('resize',size);
 new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis)loop()},{threshold:0}).observe(cv);
 const loop=()=>{if(!vis)return;c.clearRect(0,0,W,H);for(const f of F){f.y+=f.v;f.w+=.02;f.x+=Math.sin(f.w)*.5;f.a+=f.va;if(f.y>H+20)Object.assign(f,mk(),{y:-20});
  c.save();c.translate(f.x,f.y);c.rotate(f.a);c.scale(1,Math.abs(Math.cos(f.a*1.7))*.8+.2);const g=c.createLinearGradient(-f.s,0,f.s,0);g.addColorStop(0,'#9A6E0E');g.addColorStop(.5,'#FFE6A6');g.addColorStop(1,'#C98A1C');c.fillStyle=g;c.globalAlpha=.55;c.beginPath();c.ellipse(0,0,f.s,f.s*.55,0,0,6.28);c.fill();c.restore()}
  requestAnimationFrame(loop)};
})();
/* --- rodapé: nome gigante acompanha a rolagem --- */
(()=>{const g=$('.foot-giant span');if(!g)return;addEventListener('scroll',()=>{const r=g.parentElement.getBoundingClientRect();const k=Math.max(0,Math.min(1,1-(r.top-innerHeight*.4)/(innerHeight*.7)));g.style.transform=`translateY(${(1-k)*40}%) scale(${.92+k*.08})`},{passive:true})})();
