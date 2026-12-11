import json
def shade(h,f):
    h=h.lstrip('#');r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    if f<1: r,g,b=[int(c*f) for c in (r,g,b)]
    else: r,g,b=[int(c+(255-c)*(f-1)) for c in (r,g,b)]
    return f'#{r:02x}{g:02x}{b:02x}'
BODY="M206 168 L254 168 L254 182 C254 196 306 204 310 236 L310 382 C310 394 300 402 288 402 L172 402 C160 402 150 394 150 382 L150 236 C154 204 206 196 206 182 Z"
def bottle(name,liquid,labelc,amber=False,sub='ESSÊNCIA AROMÁTICA',ml='100 ml',acc=None):
    import random;R=random.Random(name);acc=acc or [liquid]
    bloom='<g filter="url(#b8)" opacity=".55">'+''.join(f'<circle cx="{R.uniform(110,350):.0f}" cy="{R.uniform(150,370):.0f}" r="{R.uniform(30,70):.0f}" fill="{R.choice(acc)}"/>' for _ in range(7))+'</g>'+''.join(f'<ellipse cx="{R.uniform(80,380):.0f}" cy="{R.uniform(110,390):.0f}" rx="{R.uniform(6,13):.0f}" ry="{R.uniform(3,6):.0f}" transform="rotate({R.uniform(0,180):.0f} 0 0)" fill="{R.choice(acc)}" opacity=".8"/>' for _ in range(0))
    glass='#8A4512' if amber else liquid
    lv=214 if not amber else 200
    L=lambda f:shade(liquid,f); G=lambda f:shade(glass,f)
    fs=30 if len(name)<7 else (24 if len(name)<10 else 20)
    ribs=''.join(f'<rect x="{196+i*4.2:.1f}" y="100" width="2.1" height="58" fill="#000" opacity=".38"/>' for i in range(17))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="920" viewBox="46 70 368 368">
<defs>
<radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="#FFFDF8"/><stop offset=".6" stop-color="#F3ECE0"/><stop offset="1" stop-color="#E2D7C5"/></radialGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#6b5434" stop-opacity=".10"/></linearGradient>
<filter id="b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.4"/></filter>
<filter id="b1"><feGaussianBlur stdDeviation=".8"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .4  0 0 0 .05 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="{G(.45)}"/><stop offset=".12" stop-color="{G(.8)}"/><stop offset=".4" stop-color="{G(1.08)}"/><stop offset=".7" stop-color="{G(.9)}"/><stop offset=".93" stop-color="{G(.55)}"/><stop offset="1" stop-color="{G(.35)}"/></linearGradient>
<linearGradient id="lq" x1="0" x2="1"><stop offset="0" stop-color="{L(.35)}"/><stop offset=".18" stop-color="{L(.72)}"/><stop offset=".45" stop-color="{L(1.0)}"/><stop offset=".75" stop-color="{L(.78)}"/><stop offset="1" stop-color="{L(.3)}"/></linearGradient>
<linearGradient id="air" x1="0" x2="1"><stop offset="0" stop-color="{G(.6)}" stop-opacity=".55"/><stop offset=".3" stop-color="#fff" stop-opacity=".18"/><stop offset=".75" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="{G(.5)}" stop-opacity=".6"/></linearGradient>
<linearGradient id="lab" x1="0" x2="1"><stop offset="0" stop-color="{shade(labelc,.78)}"/><stop offset=".14" stop-color="{shade(labelc,.95)}"/><stop offset=".42" stop-color="{shade(labelc,1.06)}"/><stop offset=".8" stop-color="{shade(labelc,.97)}"/><stop offset="1" stop-color="{shade(labelc,.74)}"/></linearGradient>
<linearGradient id="cap" x1="0" x2="1"><stop offset="0" stop-color="#050505"/><stop offset=".2" stop-color="#2a2a2c"/><stop offset=".36" stop-color="#5a5a5e"/><stop offset=".5" stop-color="#232325"/><stop offset=".85" stop-color="#121213"/><stop offset="1" stop-color="#020202"/></linearGradient>
<linearGradient id="capTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d6d72"/><stop offset="1" stop-color="#1a1a1b"/></linearGradient>
<linearGradient id="rf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="bc"><path d="{BODY}"/></clipPath>
<mask id="rm"><rect x="0" y="402" width="460" height="60" fill="url(#rf)"/></mask>
</defs>
<rect width="460" height="460" fill="url(#bg)"/>
<rect y="330" width="460" height="130" fill="url(#floor)"/>
{bloom}
<g mask="url(#rm)" opacity=".55"><g transform="translate(0 804) scale(1 -1)"><path d="{BODY}" fill="url(#gl)"/></g></g>
<ellipse cx="236" cy="404" rx="96" ry="10" fill="#2a1d0c" opacity=".38" filter="url(#b8)"/>
<ellipse cx="232" cy="402" rx="74" ry="4.5" fill="#1b1206" opacity=".45" filter="url(#b3)"/>
<ellipse cx="300" cy="414" rx="70" ry="9" fill="{L(1.15)}" opacity=".45" filter="url(#b8)"/>
<g clip-path="url(#bc)">
<rect x="140" y="160" width="180" height="250" fill="url(#air)"/>
<rect x="140" y="{lv}" width="180" height="200" fill="url(#lq)"/>
{'<rect x="140" y="160" width="180" height="250" fill="url(#gl)" opacity=".92"/>' if amber else ''}
<ellipse cx="230" cy="{lv}" rx="82" ry="4" fill="{L(1.35)}" opacity=".55"/>
<rect x="140" y="384" width="180" height="20" fill="{G(.35)}" opacity=".55"/>
<rect x="150" y="386" width="160" height="1.4" fill="#fff" opacity=".35"/>
</g>
<path d="{BODY}" fill="none" stroke="{G(.3)}" stroke-opacity=".6" stroke-width="1.2"/>
<g>
<rect x="164" y="250" width="132" height="112" rx="3" fill="url(#lab)"/>
<rect x="164" y="250" width="132" height="112" rx="3" fill="#000" filter="url(#grain)"/>
<rect x="170" y="256" width="120" height="100" rx="2" fill="none" stroke="{shade(labelc,.55)}" stroke-opacity=".55" stroke-width=".7"/>
<text x="230" y="276" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="8.5" letter-spacing="3" fill="#5c4a36">DJ MORCH</text>
<line x1="208" y1="283" x2="252" y2="283" stroke="#a07a2a" stroke-width=".8"/>
<text x="230" y="{311 if fs>24 else 309}" text-anchor="middle" font-family="Lora" font-weight="600" font-size="{fs}" fill="#231b14">{name}</text>
<text x="230" y="327" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="{6.6 if len(sub)<20 else 5.4}" letter-spacing="{1.6 if len(sub)<20 else 1.0}" fill="#6a5640">{sub}</text>
<text x="230" y="345" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="7.5" letter-spacing="1" fill="#8a6a2a">{ml}</text>
</g>
<g clip-path="url(#bc)">
<rect x="160" y="190" width="11" height="200" fill="#fff" opacity=".75" filter="url(#b3)"/>
<rect x="176" y="200" width="2.6" height="185" fill="#fff" opacity=".45" filter="url(#b1)"/>
<rect x="294" y="210" width="5" height="175" fill="#fff" opacity=".28" filter="url(#b3)"/>
<path d="M176 214 C 192 200 212 196 222 192" stroke="#fff" stroke-width="5" opacity=".55" fill="none" filter="url(#b3)" stroke-linecap="round"/>
</g>
<rect x="204" y="156" width="52" height="16" fill="{G(.5)}"/>
<rect x="206" y="157" width="5" height="14" fill="#fff" opacity=".35"/>
<rect x="194" y="98" width="72" height="62" rx="4" fill="url(#cap)"/>
{ribs}
<rect x="194" y="98" width="72" height="62" rx="4" fill="url(#cap)" opacity=".35"/>
<rect x="194" y="96" width="72" height="7" rx="3.5" fill="url(#capTop)"/>
<rect x="212" y="104" width="4" height="52" fill="#fff" opacity=".22" filter="url(#b1)"/>
<rect x="194" y="154" width="72" height="6" fill="#000" opacity=".5"/>
</svg>'''

def box():
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="920" viewBox="0 0 460 460"><defs>
<radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="#FFFDF8"/><stop offset=".6" stop-color="#F3ECE0"/><stop offset="1" stop-color="#E2D7C5"/></radialGradient>
<filter id="b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="kraft"><feTurbulence type="fractalNoise" baseFrequency=".75 .12" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .35 0 0 0 0 .22 0 0 0 0 .1 0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<linearGradient id="top" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9AE78"/><stop offset="1" stop-color="#C69660"/></linearGradient>
<linearGradient id="lf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B8844E"/><stop offset="1" stop-color="#A9763F"/></linearGradient>
<linearGradient id="rt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E6033"/><stop offset="1" stop-color="#7A5029"/></linearGradient>
<linearGradient id="st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1a15"/><stop offset="1" stop-color="#0f0d0a"/></linearGradient>
</defs><rect width="460" height="460" fill="url(#bg)"/>
<ellipse cx="236" cy="372" rx="170" ry="22" fill="#2a1d0c" opacity=".35" filter="url(#b8)"/>
<path d="M90 190 L230 252 L230 382 L90 320 Z" fill="url(#lf)"/><path d="M90 190 L230 252 L230 382 L90 320 Z" filter="url(#kraft)"/>
<path d="M230 252 L370 190 L370 320 L230 382 Z" fill="url(#rt)"/><path d="M230 252 L370 190 L370 320 L230 382 Z" filter="url(#kraft)"/>
<path d="M90 190 L230 128 L370 190 L230 252 Z" fill="url(#top)"/><path d="M90 190 L230 128 L370 190 L230 252 Z" filter="url(#kraft)"/>
<path d="M90 190 L230 252 L370 190" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.2"/>
<path d="M90 206 L230 268 L370 206" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="1"/>
<path d="M160 159 L300 221" stroke="#E8DCC6" stroke-width="7"/><path d="M160 159 L300 221 L300 351" stroke="#D8C8AA" stroke-width="7" fill="none"/>
<path d="M300 159 L160 221 L160 351" stroke="#E8DCC6" stroke-width="7" fill="none" opacity=".95"/>
<path d="M230 190 c-14 -16 -34 -10 -26 2 c6 8 20 4 26 -2 c6 6 20 10 26 2 c8 -12 -12 -18 -26 -2z" fill="none" stroke="#efe3cc" stroke-width="4"/>
<g transform="translate(286 268) skewY(-24)"><rect x="-34" y="-22" width="68" height="44" rx="4" fill="url(#st)"/><text x="0" y="-2" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="9" letter-spacing="2" fill="#E8B23A">DJ MORCH</text><text x="0" y="11" text-anchor="middle" font-family="Poppins" font-size="5.5" letter-spacing="1" fill="#d9cbb0">EMBALAGENS</text></g>
</svg>'''
E=[('Laya','#7A4BA8','#F6F0E2',['#C9A3E6','#F2C98A','#E8B7C9']),('Ariana','#9B7BD6','#F6F0E2',['#F4B6C2','#C7B3F0','#FFE0A3']),('Prohibited','#3F7FC4','#F6F0E2',['#F7B7A3','#2C2C2C','#F4D9A6'])]
A=[('Wild','#A0571F','#F6F0E2',['#9DB7C9','#B9A27E','#6E8FA8']),('Lina','#C98A2B','#F6F0E2',['#F4B6C2','#E7C1CF','#F9D9A8'])]
out={}
for n,l,c,a in E: out['e_'+n.lower().replace(' ','')]=bottle(n,l,c,amber=True,sub='ESSÊNCIA OLEOSA PREMIUM',ml='100 ml',acc=a)
for n,l,c,a in A: out['e_'+n.lower().replace(' ','')]=bottle(n,l,c,amber=True,sub='ESSÊNCIA OLEOSA',acc=a)
out['embalagem']=box()
out['e_rosa']=bottle('Rosa Mosqueta','#B8325A','#FBEFF2',sub='EXTRATO GLICÓLICO')
for k,v in out.items(): open(k+'.svg','w').write(v)
print(list(out))
