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
static float sdf(v3 p){
  if(PART==0){ // frasco
    float body=sdBox(sub(p,V(0,-537,0)),V(110,165,110),30);
    float neck=sdCyl(sub(p,V(0,-358,0)),46,24,4);
    float sh=sdBox(sub(p,V(0,-380,0)),V(62,10,62),10);
    float d=fminf(body,neck);d=fminf(d,sh);return d;}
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
  v3 c=mul(WARM,.62f+.25f*sst(-30,60,el));if(d.y<-.05f)c=mul(WARM,.35f+.2f*sst(-90,-5,el));
  float L=sst(-80,-72,az)*(1-sst(-44,-36,az))*sst(-10,0,el)*(1-sst(50,60,el));
  float R=sst(38,44,az)*(1-sst(54,60,az))*sst(-6,2,el)*(1-sst(42,52,el));
  float T=sst(60,72,el);float B=(fabsf(az)>120)?.2f:0;
  return add(c,mul(WARM,4.5f*L+2.8f*R+1.8f*T+B));
}
static unsigned char*LAB;static int LW,LH;
static v3 tex(float u,float v){int x=cl(u*(LW-1),0,LW-1),y=cl(v*(LH-1),0,LH-1);unsigned char*c=LAB+3*(y*LW+x);return V(powf(c[0]/255.f,2.2f),powf(c[1]/255.f,2.2f),powf(c[2]/255.f,2.2f));}
static v3 KEY;
static v3 blurEnv(v3 r,v3 n,float s){v3 t1=nrm(cross(n,V(0,1,.001f))),t2=cross(n,t1);v3 a=env(r);for(int i=0;i<8;i++){float an=i*.785f;a=add(a,env(nrm(add(r,add(mul(t1,s*cosf(an)),mul(t2,s*sinf(an)))))));}return mul(a,1.f/9);}
static v3 shade(v3 p,v3 rd){
  v3 n=N(p);float c=fmaxf(0,-dot(rd,n));v3 r=refl(rd,n);
  if(PART==0){
    // rótulo na face frontal
    float lx=p.x,ly=-p.y;
    if(n.z>.9f&&lx>-64&&lx<64&&ly>508&&ly<620){float u=(lx+64)/128,v=(ly-508)/112;v3 al=tex(u,v);float dif=fmaxf(0,dot(n,KEY));
      float F=fres(c,.04f);return add(mul(mulv(al,V(.5f+.8f*dif,.5f+.78f*dif,.5f+.75f*dif)),1-F*.5f),mul(env(r),F*.6f));}
    float F=fres(c,.045f);v3 e=blurEnv(r,n,.03f);
    return add(V(.006f,.0058f,.0056f),mul(e,F*1.15f));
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
      v3 ro=add(V(sx,sy,0),mul(d,-600));float t=0;int hit=0;v3 p;
      for(int i=0;i<300&&t<1400;i++){p=add(ro,mul(d,t));float h=sdf(p);if(h<.02f){hit=1;break;}t+=h*.9f;}
      if(hit){acc=add(acc,shade(p,d));al+=1;}
    }
    float A=al/9;if(PART==3)A*=.62f;v3 C=A>0?mul(acc,1.f/al):V(0,0,0);C=aces(mul(C,1.05f));
    unsigned char*o=out+4*(y*W+x);
    o[0]=cl(powf(C.x,1/2.2f),0,1)*255;o[1]=cl(powf(C.y,1/2.2f),0,1)*255;o[2]=cl(powf(C.z,1/2.2f),0,1)*255;o[3]=cl(A,0,1)*255;
  }
  FILE*g=fopen(argv[5],"wb");fwrite(out,1,W*H*4,g);fclose(g);printf("%d %d\n",W,H);return 0;
}
