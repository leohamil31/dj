// Kit lavabo: frasco square preto, rosca e atuador dourados, tubo translúcido
// gcc -O3 -march=native -ffast-math -fopenmp kit.c -o kit -lm
// uso: kit PART label.rgb LW LH out.rgba x0 y0 x1 y1 scale   (coords no SVG)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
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
static inline float cl(float x,float a,float b){return x<a?a:(x>b?b:x);}
static inline float sst(float a,float b,float x){float t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline v3 refl(v3 d,v3 n){return sub(d,mul(n,2*dot(d,n)));}
static inline float fres(float c,float f0){float m=cl(1-c,0,1);return f0+(1-f0)*m*m*m*m*m;}
static float sdBox(v3 p,v3 b,float r){v3 q=V(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);float o=len(V(fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0)));return o+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static float sdCyl(v3 p,float r,float h,float rr){float dx=sqrtf(p.x*p.x+p.z*p.z)-r+rr,dy=fabsf(p.y)-h+rr;return fminf(fmaxf(dx,dy),0)+sqrtf(fmaxf(dx,0)*fmaxf(dx,0)+fmaxf(dy,0)*fmaxf(dy,0))-rr;}
// mundo: X=svgX-260, Y=-svgY
static int PART;
static float CA=.42f,SA=.906f; // rotação ~25°
static v3 toLocal(v3 p){return V(p.x*SA*0+p.x*.906f-p.z*.423f,p.y,p.x*.423f+p.z*.906f);}
static v3 toWorldN(v3 n){return V(n.x*.906f+n.z*.423f,n.y,-n.x*.423f+n.z*.906f);}
static float sdf(v3 p){
  if(PART==0){ // frasco square de vidro preto brilhoso (3/4)
    v3 q=toLocal(p);
    float body=sdBox(sub(q,V(0,-546,0)),V(76,171,76),9);
    float neck=sdCyl(sub(q,V(0,-352,0)),27,24,3);
    float th=fabsf(fmodf(-q.y+1000,7.f)-3.5f)/3.5f; // rosca
    neck-= (q.y>-370&&q.y<-336)?2.0f*(1-th):0;
    float lip=sdCyl(sub(q,V(0,-331,0)),29,4,2);
    return fminf(fminf(body,neck),lip);}
  if(PART==1){ // rosca 28
    v3 q=sub(p,V(0,-320,0));float d=sdCyl(q,60,24,5);
    float a=atan2f(p.z,p.x);d+=1.3f*(.5f+.5f*cosf(64*a))*sst(19,14,fabsf(q.y));return d;}
  if(PART==2){ // atuador
    float stem=sdCyl(sub(p,V(-5,-258,0)),15,44,2);
    float ring=sdCyl(sub(p,V(-5,-291,0)),20,6,2);
    float top=sdBox(sub(p,V(-5,-195,0)),V(72,24,44),12);
    float noz=sdBox(sub(p,V(103,-194,0)),V(42,10,11),8);
    return fminf(fminf(stem,ring),fminf(top,noz));}
  // tubo
  return sdCyl(sub(p,V(0,-490,0)),5,190,4.5f);
}
static v3 N(v3 p){const float e=.15f;return nrm(V(sdf(add(p,V(e,0,0)))-sdf(sub(p,V(e,0,0))),sdf(add(p,V(0,e,0)))-sdf(sub(p,V(0,e,0))),sdf(add(p,V(0,0,e)))-sdf(sub(p,V(0,0,e)))));}
static v3 WARM={1.0f,.965f,.915f};
static v3 env(v3 d){
  float el=asinf(cl(d.y,-1,1))*57.2958f,az=atan2f(d.x,d.z)*57.2958f;
  v3 c=mul(WARM,.30f+.30f*sst(-20,70,el));
  if(d.y<-.03f)c=mul(V(.9f,.82f,.72f),.10f+.08f*sst(-90,-5,el));
  float L=sst(-128,-120,az)*(1-sst(-88,-80,az))*sst(-34,-26,el)*(1-sst(50,60,el));   // janela grande (face esquerda)
  float R=sst(44.5f,47.5f,az)*(1-sst(50.5f,54,az))*sst(-26,-6,el)*(1-sst(30,44,el));        // tira vertical (face frontal)
  float F=sst(-24,-16,az)*(1-sst(-8,0,az))*sst(14,22,el)*(1-sst(40,48,el));      // rebatedor pequeno
  float T=sst(58,72,el);
  return add(c,mul(WARM,3.2f*L+1.1f*R+.9f*F+1.6f*T));
}
static unsigned char*LAB;static int LW,LH;
static v3 tex(float u,float v){int x=cl(u*(LW-1),0,LW-1),y=cl(v*(LH-1),0,LH-1);unsigned char*c=LAB+3*(y*LW+x);return V(powf(c[0]/255.f,2.2f),powf(c[1]/255.f,2.2f),powf(c[2]/255.f,2.2f));}
static v3 KEY;
static v3 blurEnv(v3 r,v3 n,float s){v3 t1=nrm(cross(n,V(0,1,.001f))),t2=cross(n,t1);v3 a=env(r);for(int i=0;i<8;i++){float an=i*.785f;a=add(a,env(nrm(add(r,add(mul(t1,s*cosf(an)),mul(t2,s*sinf(an)))))));}return mul(a,1.f/9);}
static v3 shade(v3 p,v3 rd){
  v3 n=N(p);float c=fmaxf(0,-dot(rd,n));v3 r=refl(rd,n);
  if(PART==0){
    v3 q=toLocal(p);v3 nl=toLocal(n);
    if(nl.z>.95f&&q.x>-56&&q.x<56&&-q.y>498&&-q.y<622){ // rótulo de papel
      float u=(q.x+56)/112,v=(-q.y-498)/124;v3 al=tex(u,v);float dif=fmaxf(0,dot(n,KEY));
      float F=fres(c,.03f);return add(mul(mulv(al,V(.40f+.85f*dif,.40f+.83f*dif,.40f+.80f*dif)),1-F*.4f),mul(blurEnv(r,n,.12f),F*.35f));}
    float F=fres(c,.045f);v3 e=blurEnv(r,n,.018f);
    // vidro preto: base muito escura com leve tom quente na espessura das quinas
    float edge=1-fabsf(nl.z)*fabsf(nl.z)>0.f?(1-fmaxf(fabsf(nl.x),fabsf(nl.z))):0;
    v3 base=add(V(.0045f,.0042f,.0040f),mul(V(.035f,.022f,.012f),sst(.15f,.6f,edge)));
    return add(base,mul(e,F*1.0f+.012f));
  }
  if(PART==3){float F=fres(c,.05f);return add(mul(V(.82f,.84f,.86f),.55f+.3f*fmaxf(0,dot(n,KEY))),mul(env(r),F));}
  // ouro polido
  v3 gold=V(.95f,.62f,.2f);v3 e=blurEnv(r,n,PART==1?.06f:.035f);
  float F=fres(c,.0f);v3 f0=gold;v3 spec=add(f0,mul(sub(V(1,1,1),f0),F*.6f));
  float dif=fmaxf(0,dot(n,KEY));
  return add(mulv(e,spec),mul(gold,.02f*dif));
}
static v3 aces(v3 x){float a=2.51f,b=.03f,c=2.43f,d=.59f,e=.14f;
#define AC(v) cl((v*(a*v+b))/(v*(c*v+d)+e),0,1)
  return V(AC(x.x),AC(x.y),AC(x.z));}
int main(int argc,char**argv){
  PART=atoi(argv[1]);LW=atoi(argv[3]);LH=atoi(argv[4]);
  if(LW>0){FILE*f=fopen(argv[2],"rb");LAB=malloc(LW*LH*3);if(fread(LAB,1,LW*LH*3,f)){}fclose(f);}
  float x0=atof(argv[6]),y0=atof(argv[7]),x1=atof(argv[8]),y1=atof(argv[9]),sc=atof(argv[10]);
  int W=(int)((x1-x0)*sc),H=(int)((y1-y0)*sc);
  KEY=nrm(V(-.6f,.55f,.6f));
  v3 d=nrm(V(.0f,-.16f,-1));
  unsigned char*out=malloc(W*H*4);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    v3 acc=V(0,0,0);float al=0;
    for(int s=0;s<9;s++){
      float sx=x0+(x+(s%3+.5f)/3)/sc-260,sy=-(y0+(y+(s/3+.5f)/3)/sc);
      v3 C=V(0,-150,1800);v3 dd=nrm(sub(V(sx,sy,0),C));v3 ro=add(V(sx,sy,0),mul(dd,-600));float t=0;int hit=0;v3 p;
      for(int i=0;i<300&&t<1400;i++){p=add(ro,mul(dd,t));float h=sdf(p);if(h<.02f){hit=1;break;}t+=h*.9f;}
      if(hit){acc=add(acc,shade(p,dd));al+=1;}
    }
    float A=al/9;if(PART==3)A*=.62f;v3 C=A>0?mul(acc,1.f/al):V(0,0,0);C=aces(mul(C,1.05f));
    unsigned char*o=out+4*(y*W+x);
    o[0]=cl(powf(C.x,1/2.2f),0,1)*255;o[1]=cl(powf(C.y,1/2.2f),0,1)*255;o[2]=cl(powf(C.z,1/2.2f),0,1)*255;o[3]=cl(A,0,1)*255;
  }
  FILE*g=fopen(argv[5],"wb");fwrite(out,1,W*H*4,g);fclose(g);printf("%d %d\n",W,H);return 0;
}
