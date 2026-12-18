// Renderizador de frasco âmbar (SDF + refração + absorção + Fresnel + softboxes)
// gcc -O3 -march=native -ffast-math -fopenmp rt.c -o rt -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}v3;
static inline v3 V(float x,float y,float z){v3 r={x,y,z};return r;}
static inline v3 add(v3 a,v3 b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline v3 sub(v3 a,v3 b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline v3 mul(v3 a,float s){return V(a.x*s,a.y*s,a.z*s);}
static inline v3 mulv(v3 a,v3 b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(v3 a,v3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(v3 a){return sqrtf(dot(a,a));}
static inline v3 nrm(v3 a){return mul(a,1.f/len(a));}
static inline v3 cross(v3 a,v3 b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float clampf(float x,float a,float b){return x<a?a:(x>b?b:x);}
static inline float smin(float a,float b,float k){float h=clampf(.5f+.5f*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h);}
static inline float smoothstep(float a,float b,float x){float t=clampf((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline v3 reflect(v3 d,v3 n){return sub(d,mul(n,2*dot(d,n)));}
static int refract(v3 d,v3 n,float eta,v3*o){float c=-dot(n,d),k=1-eta*eta*(1-c*c);if(k<0)return 0;*o=add(mul(d,eta),mul(n,eta*c-sqrtf(k)));return 1;}
static inline float fres(float c,float f0){float m=1-c;m=clampf(m,0,1);return f0+(1-f0)*m*m*m*m*m;}

/* ---------- geometria ---------- */
static float LEVEL=6.35f; // nível do líquido
static float sdRoundCyl(v3 p,float r,float h,float rr){float dx=sqrtf(p.x*p.x+p.z*p.z)-r+rr,dy=fabsf(p.y)-h+rr;float ox=fmaxf(dx,0),oy=fmaxf(dy,0);return fminf(fmaxf(dx,dy),0)+sqrtf(ox*ox+oy*oy)-rr;}
static int CYL=0;
static int PROF=0,PN;static float PYMAX,PYCAP,PYTOP,*PRG,*PRC;
static float profR(float*R,float y){float t=y/PYMAX*(PN-1);if(t<0)return 0;if(t>PN-1)return 0;int i=(int)t;if(i>=PN-1)return R[PN-1];float f=t-i;return R[i]*(1-f)+R[i+1]*f;}
static float lathe(v3 p,float*R,float y0,float y1){
  float rx=sqrtf(p.x*p.x+p.z*p.z);float y=clampf(p.y,y0+1e-4f,y1-1e-4f);
  float rr=profR(R,y);float e=.02f;float dr=(profR(R,y+e)-profR(R,y-e))/(2*e);
  float d=(rx-rr)/sqrtf(1+dr*dr);
  float dy=fmaxf(y0-p.y,p.y-y1);
  if(dy>0){float o=fmaxf(rx-rr,0);return sqrtf(dy*dy+o*o)+fminf(0,d);} 
  return d;}
static float outer(v3 p){
  if(PROF){return lathe(p,PRG,0,PYCAP);}
  if(CYL){ // frasco cilíndrico alto (linha 100 ml, igual ao Lucky)
    float body=sdRoundCyl(sub(p,V(0,3.9f,0)),2.0f,3.9f,.62f);
    float neck=sdRoundCyl(sub(p,V(0,8.05f,0)),1.12f,.42f,.04f);
    return smin(body,neck,.45f);
  }
  float body=sdRoundCyl(sub(p,V(0,3.25f,0)),2.6f,3.25f,.55f);
  float neck=sdRoundCyl(sub(p,V(0,7.7f,0)),1.0f,1.45f,.05f);
  float d=smin(body,neck,1.25f);
  // anel do gargalo
  v3 q=sub(p,V(0,8.95f,0));float tr=sqrtf(q.x*q.x+q.z*q.z)-1.02f;float tor=sqrtf(tr*tr+q.y*q.y)-.13f;
  return fminf(d,tor);
}
static int NOCAP=0;
static float cap(v3 p){
  if(NOCAP)return 1e3f;
  if(PROF){float d=lathe(p,PRC,PYCAP-.02f,PYTOP);float a=atan2f(p.z,p.x);
    float rib=.02f*(.5f+.5f*cosf(64*a))*smoothstep(PYTOP-.15f,PYTOP-.35f,p.y)*smoothstep(PYCAP+.55f,PYCAP+.75f,p.y);return d+rib;}
  if(CYL){ v3 q=sub(p,V(0,9.18f,0));float d=sdRoundCyl(q,1.28f,.78f,.12f);
    float band=sdRoundCyl(sub(p,V(0,8.5f,0)),1.31f,.14f,.05f);d=fminf(d,band);
    float a=atan2f(p.z,p.x);float rib=.024f*(.5f+.5f*cosf(60*a))*smoothstep(.72f,.55f,fabsf(q.y-.12f));
    return d+rib;}
  v3 q=sub(p,V(0,10.1f,0));float d=sdRoundCyl(q,1.32f,1.15f,.14f);
  float a=atan2f(p.z,p.x);float rib=.028f*(.5f+.5f*cosf(54*a))*smoothstep(1.05f,.85f,fabsf(q.y));
  return d+rib;
}
static float FIL(v3 p){return fmaxf(outer(p),p.y-LEVEL);} // sólido preenchido (vidro+líquido)
static float scene(v3 p,int*id){float a=outer(p),b=cap(p);if(a<b){*id=1;return a;}*id=2;return b;}
#define GRAD(f,p,o) { const float e=.0015f; o=nrm(V(f(add(p,V(e,0,0)))-f(sub(p,V(e,0,0))),f(add(p,V(0,e,0)))-f(sub(p,V(0,e,0))),f(add(p,V(0,0,e)))-f(sub(p,V(0,0,e))))); }

/* ---------- ambiente de estúdio ---------- */
static v3 WARM={1.0f,.965f,.915f};
static v3 env(v3 d){
  float el=asinf(clampf(d.y,-1,1))*57.2958f,az=atan2f(d.x,d.z)*57.2958f;
  v3 c=mul(WARM,.78f+.17f*smoothstep(-30,60,el));
  if(d.y<-.05f)c=mul(WARM,.55f+.2f*smoothstep(-90,-5,el));
  // softbox esquerda (grande)
  float L=smoothstep(-82,-74,az)*(1-smoothstep(-46,-38,az))*smoothstep(-8,2,el)*(1-smoothstep(48,58,el));
  // softbox direita (tira)
  float R=smoothstep(40,46,az)*(1-smoothstep(56,62,az))*smoothstep(-4,4,el)*(1-smoothstep(40,50,el));
  // teto
  float T=smoothstep(62,72,el);
  // fundo atrás (visto pela refração)
  float B=(fabsf(az)>120)?.25f:0;
  return add(c,mul(WARM,4.2f*L+2.6f*R+1.6f*T+B));
}

/* ---------- rótulo ---------- */
static unsigned char*LAB;static int LW,LH;
static float LAB_Y0=1.25f,LAB_Y1=5.45f,LAB_A=1.22f;
static int labelUV(v3 p,float*u,float*v){
  if(p.y<LAB_Y0||p.y>LAB_Y1)return 0;float a=atan2f(p.x,p.z);if(fabsf(a)>LAB_A)return 0;
  float r=sqrtf(p.x*p.x+p.z*p.z);if(r<(PROF?2.2f:(CYL?1.85f:2.4f)))return 0;*u=(a+LAB_A)/(2*LAB_A);*v=1-(p.y-LAB_Y0)/(LAB_Y1-LAB_Y0);return 1;}
static v3 texel(int x,int y){x=x<0?0:(x>=LW?LW-1:x);y=y<0?0:(y>=LH?LH-1:y);unsigned char*c=LAB+3*(y*LW+x);return V(powf(c[0]/255.f,2.2f),powf(c[1]/255.f,2.2f),powf(c[2]/255.f,2.2f));}
static v3 tex(float u,float v){float fx=u*(LW-1),fy=v*(LH-1);int x=(int)floorf(fx),y=(int)floorf(fy);float ax=fx-x,ay=fy-y;
  return add(mul(add(mul(texel(x,y),1-ax),mul(texel(x+1,y),ax)),1-ay),mul(add(mul(texel(x,y+1),1-ax),mul(texel(x+1,y+1),ax)),ay));}

static v3 KEY;
static v3 SIG; static v3 THIN={1.6f,4.2f,8.5f}; // absorção (cm^-1)
static float softShadow(v3 ro,v3 rd,float k){float res=1,t=.05f;for(int i=0;i<60&&t<20;i++){int id;float h=scene(add(ro,mul(rd,t)),&id);if(h<.002f)return 0;res=fminf(res,k*h/t);t+=clampf(h,.02f,.6f);}return clampf(res,0,1);}

static v3 traceAir(v3 ro,v3 rd,int depth);
/* atravessa o sólido preenchido (vidro+líquido) com refração */
static v3 traceInside(v3 p,v3 d,int depth){
  v3 tint=V(1,1,1);
  for(int bounce=0;bounce<4;bounce++){
    float t=.02f,dist=0;v3 q=p;int hit=0;
    for(int i=0;i<200&&t<14;i++){q=add(p,mul(d,t));float h=-FIL(q);if(h<.001f){hit=1;break;}t+=fmaxf(h*.9f,.004f);}
    dist=t;tint=mulv(tint,V(expf(-SIG.x*dist),expf(-SIG.y*dist),expf(-SIG.z*dist)));
    if(!hit)return mulv(tint,env(d));
    v3 n;GRAD(FIL,q,n); // normal para fora
    if(q.y>LEVEL-.02f){ // saiu pela superfície do líquido: ar dentro do gargalo, vidro fino
      v3 o;if(!refract(d,mul(n,-1),1.36f,&o))o=reflect(d,mul(n,-1));
      // atravessa o espaço de ar até a parede e segue (vidro fino)
      v3 thin=V(expf(-THIN.x*.3f),expf(-THIN.y*.3f),expf(-THIN.z*.3f));
      float tt=.03f;v3 r=q;for(int i=0;i<120&&tt<8;i++){r=add(q,mul(o,tt));float h=-outer(r)-.14f;if(h<.001f)break;tt+=fmaxf(h*.9f,.005f);}
      float t2=.02f;v3 s=r;for(int i=0;i<60;i++){s=add(r,mul(o,t2));if(outer(s)>0)break;t2+=.02f;}
      return mulv(mulv(tint,thin),traceAir(add(s,mul(o,.01f)),o,depth+1));
    }
    v3 o;float c=-dot(d,mul(n,-1));
    if(refract(d,mul(n,-1),1.5f,&o)){
      float F=fres(fabsf(dot(o,n)),.04f);
      v3 out=traceAir(add(q,mul(n,.01f)),o,depth+1);
      if(bounce==3||F<.05f)return mulv(tint,out);
      // parte refletida internamente continua (aproximação: mistura)
      v3 rr=reflect(d,mul(n,-1));p=q;d=rr;v3 rest=V(1,1,1);(void)rest;
      v3 inner=traceInside(add(q,mul(n,-.01f)),rr,depth+2>6?6:depth+2);
      return mulv(tint,add(mul(out,1-F),mul(inner,F)));
    }else{ d=reflect(d,mul(n,-1));p=add(q,mul(n,-.01f)); }
    (void)c;
  }
  return mulv(tint,env(d));
}
static v3 shadeCap(v3 p,v3 rd){
  v3 n;GRAD(cap,p,n);
  float F=fres(fmaxf(0,-dot(rd,n)),.045f);
  v3 r=reflect(rd,n);
  // reflexo levemente desfocado
  v3 acc=V(0,0,0);v3 t1=nrm(cross(n,V(0,1,0.001f))),t2=cross(n,t1);
  for(int i=0;i<6;i++){float a=i*1.047f;v3 rj=nrm(add(r,add(mul(t1,.04f*cosf(a)),mul(t2,.04f*sinf(a)))));v3 e=env(rj);float lum=(e.x+e.y+e.z)/3;acc=add(acc,mul(e,smoothstep(.9f,1.6f,lum)*1.4f+.25f));}
  acc=mul(acc,1.f/6);
  float dif=fmaxf(0,dot(n,KEY))*(PROF?1.f:softShadow(add(p,mul(n,.01f)),KEY,8));
  if(getenv("CAPW")){ // tampa branca de PP, fosca-acetinada
    float ao=.55f+.45f*smoothstep(-1.2f,1.0f,p.y-(PROF?(PYCAP+PYTOP)*.5f:(CYL?9.18f:10.1f)));
    float sky=.5f+.5f*n.y;
    v3 base=mul(V(.93f,.92f,.90f),(.30f+.55f*dif+.25f*sky)*ao);
    return add(base,mul(acc,F*.9f));
  }
  return add(V(.006f+.012f*dif,.0055f+.011f*dif,.005f+.01f*dif),mul(acc,F*1.25f));
}
static v3 traceAir(v3 ro,v3 rd,int depth){
  if(depth>6)return env(rd);
  float t=.01f;int id=0;v3 p=ro;int hit=0;
  for(int i=0;i<220&&t<70;i++){p=add(ro,mul(rd,t));float h=scene(p,&id);if(h<.0008f){hit=1;break;}t+=h*.85f;}
  if(!hit)return env(rd);
  if(id==2)return shadeCap(p,rd);
  v3 n;GRAD(outer,p,n);
  float cosi=fmaxf(0,-dot(rd,n));float F=fres(cosi,.045f);
  v3 refl=env(reflect(rd,n));
  float u,v;
  if(labelUV(p,&u,&v)){ // papel colado no vidro
    v3 alb=tex(u,v);
    float dif=fmaxf(0,dot(n,KEY));float sh=PROF?1.f:softShadow(add(p,mul(n,.02f)),KEY,10);
    float edge=smoothstep(0,.04f,u)*smoothstep(0,.04f,1-u)*smoothstep(0,.02f,v)*smoothstep(0,.02f,1-v);
    v3 col=mulv(alb,PROF?V(.62f+.78f*dif,.62f+.77f*dif,.62f+.75f*dif):V(.42f+.9f*dif*sh,.42f+.88f*dif*sh,.42f+.84f*dif*sh));
    col=mul(col,.75f+.25f*edge);
    return add(mul(col,1-F*.6f),mul(refl,F*.9f));
  }
  v3 trans;
  if(p.y<LEVEL-.03f){ v3 o;refract(rd,n,1.f/1.5f,&o);trans=traceInside(add(p,mul(n,-.01f)),o,depth+1); }
  else { // vidro fino com ar dentro: atravessa reto com tom âmbar
    v3 thin=V(expf(-THIN.x*.6f),expf(-THIN.y*.6f),expf(-THIN.z*.6f));
    float tt=.05f;v3 q=p;for(int i=0;i<200&&tt<12;i++){q=add(p,mul(rd,tt));float h=-outer(q);if(h<.0008f)break;tt+=fmaxf(h*.85f,.004f);}
    // se o caminho passa pelo líquido, escurece
    float liq=0;for(int i=0;i<24;i++){v3 s=add(p,mul(rd,tt*(i+.5f)/24));if(s.y<LEVEL&&outer(s)<-.14f)liq+=tt/24;}
    v3 a=V(expf(-SIG.x*liq),expf(-SIG.y*liq),expf(-SIG.z*liq));
    trans=mulv(mulv(thin,a),traceAir(add(q,mul(rd,.02f)),rd,depth+1));
  }
  return add(mul(trans,1-F),mul(refl,F));
}

static v3 aces(v3 x){float a=2.51f,b=.03f,c=2.43f,d=.59f,e=.14f;
  #define AC(v) clampf((v*(a*v+b))/(v*(c*v+d)+e),0,1)
  return V(AC(x.x),AC(x.y),AC(x.z));}

int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"uso: rt label.png.rgb LW LH out.rgba [W H]\n");return 1;}
  LW=atoi(argv[2]);LH=atoi(argv[3]);FILE*f=fopen(argv[1],"rb");LAB=malloc(LW*LH*3);fread(LAB,1,LW*LH*3,f);fclose(f);
  int W=argc>5?atoi(argv[5]):660,H=argc>6?atoi(argv[6]):1020;
  if(argc>7)LEVEL=atof(argv[7]);
  SIG=V(.34f,1.05f,2.3f);if(argc>13){SIG=V(atof(argv[8]),atof(argv[9]),atof(argv[10]));THIN=V(atof(argv[11]),atof(argv[12]),atof(argv[13]));}
  NOCAP=getenv("NOCAP")!=0;
  if(getenv("PROFILE")){FILE*pf=fopen(getenv("PROFILE"),"r");fscanf(pf,"%d %f %f %f",&PN,&PYMAX,&PYCAP,&PYTOP);PRG=malloc(PN*4);PRC=malloc(PN*4);for(int i=0;i<PN;i++)fscanf(pf,"%f %f",PRG+i,PRC+i);fclose(pf);PROF=1;
    LAB_Y0=getenv("LY0")?atof(getenv("LY0")):1.02f;LAB_Y1=getenv("LY1")?atof(getenv("LY1")):6.56f;LAB_A=getenv("LA")?atof(getenv("LA")):1.5f;}
  if(getenv("CYL")){CYL=1;LAB_Y0=2.55f;LAB_Y1=5.6f;LAB_A=1.2f;}
  KEY=nrm(V(-.65f,.55f,.55f));int NOF=getenv("NOFLOOR")!=0;
  v3 ro=V(0,7.4f,33),ta=V(0,5.35f,0);v3 fw=nrm(sub(ta,ro)),rt=nrm(cross(fw,V(0,1,0))),up=cross(rt,fw);
  float fov=tanf(11.5f*3.14159f/180);float asp=(float)W/H;
  unsigned char*out=malloc(W*H*4);
  v3 LSH=nrm(V(-.55f,1.0f,.45f));
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    v3 acc=V(0,0,0);float al=0;v3 sc=V(0,0,0);
    for(int s=0;s<4;s++){
      float sx=(x+.25f+.5f*(s&1))/W*2-1,sy=1-(y+.25f+.5f*(s>>1))/H*2;
      v3 rd=nrm(add(fw,add(mul(rt,sx*fov*asp),mul(up,sy*fov))));
      // primeiro: atinge o frasco?
      float t=.01f;int id;int hit=0;for(int i=0;i<200&&t<70;i++){float h=scene(add(ro,mul(rd,t)),&id);if(h<.001f){hit=1;break;}t+=h*.9f;}
      if(hit){acc=add(acc,traceAir(ro,rd,0));al+=1;}
      else if(rd.y<0&&!NOF){ // chão: sombra suave + AO + cáustica âmbar
        float tp=-ro.y/rd.y;v3 p=add(ro,mul(rd,tp));
        float s1=softShadow(p,LSH,7);int i2;float dd=scene(p,&i2);float ao=clampf(dd/1.4f,0,1);
        float a=(1-s1)*.42f+(1-ao)*(1-ao)*.5f;
        // cáustica: luz atravessando o âmbar
        v3 cp=sub(p,V(-1.6f,0,-1.2f));float cr=sqrtf(cp.x*cp.x/1.4f+cp.z*cp.z);float cau=(1-smoothstep(.0f,2.2f,cr))*(1-s1);
        {float aa=clampf(a,0,.85f);al+=aa;sc=add(sc,mul(V(.10f+.55f*cau,.06f+.22f*cau,.03f),aa));}
      }
    }
    float A=al/4;v3 C=mul(acc,1.f/4);
    v3 m=aces(mul(C,1.05f));
    // pixels de chão: cor da sombra pré-multiplicada
    float hitFrac=0;// aproximação: se A vem de sombra, usar cor sc
    v3 shc=mul(sc,1.f/4);
    v3 fin=add(m,shc);
    (void)hitFrac;
    unsigned char*o=out+4*(y*W+x);
    float g=1/2.2f;
    o[0]=(unsigned char)(clampf(powf(clampf(fin.x/(A>0?fmaxf(A,1e-4f):1),0,1),g),0,1)*255);
    o[1]=(unsigned char)(clampf(powf(clampf(fin.y/(A>0?fmaxf(A,1e-4f):1),0,1),g),0,1)*255);
    o[2]=(unsigned char)(clampf(powf(clampf(fin.z/(A>0?fmaxf(A,1e-4f):1),0,1),g),0,1)*255);
    o[3]=(unsigned char)(clampf(A,0,1)*255);
  }
  FILE*g=fopen(argv[4],"wb");fwrite(out,1,W*H*4,g);fclose(g);return 0;
}
