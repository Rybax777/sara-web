"""Genera index.html (una sola página) desde src/. Uso: python3 build.py"""
import re,base64,math,urllib.parse,os
R=os.path.dirname(os.path.abspath(__file__));A=R+'/src/assets/'
def uri(f):
    m='image/jpeg' if f.endswith('jpg') else 'image/png'
    return 'data:%s;base64,%s'%(m,base64.b64encode(open(A+f,'rb').read()).decode())
t=open(R+'/src/template.html',encoding='utf-8').read()
car=re.sub(r'\{\{ASSET:([^}]+)\}\}',lambda m:uri(m.group(1)),open(R+'/src/carousel.html',encoding='utf-8').read())
r=40;pts=[(0,0)]
for k in range(6):
    a=math.radians(60*k);pts.append((r*math.cos(a),r*math.sin(a)))
for k in range(6):
    a=math.radians(60*k);pts.append((2*r*math.cos(a),2*r*math.sin(a)))
    a2=math.radians(60*k+30);pts.append((r*math.sqrt(3)*math.cos(a2),r*math.sqrt(3)*math.sin(a2)))
fl=''.join('<circle cx="%.1f" cy="%.1f" r="%d"/>'%(x,y,r) for x,y in pts)+'<circle r="%d"/>'%(3*r)
wa=lambda s:'https://wa.me/50587241679?text='+urllib.parse.quote(s)
rep={'__HEROBOAT__':uri('hero_boat.jpg'),'__EMBLEM__':uri('emblem.png'),'__FLOWER__':fl,'__COVER__':uri('manual_cover.jpg'),
'__PEEK1__':uri('peek1.jpg'),'__PEEK2__':uri('peek2.jpg'),'__LOGOCARD__':uri('logo_card.png'),'__BOAT__':uri('boat_seal.png'),'__LOGOFULL__':uri('logo_full.png'),
'__CAROUSEL__':car,'__SOCIAL__':open(R+'/src/social.html',encoding='utf-8').read(),
'__WA_MANUAL__':wa('Hola Ana, quiero el Manual de Bolsillo S.A.R.A. (US$16.16)'),
'__WA_PILD__':wa('Hola Ana, quiero las 31 Píldoras de Autoliberación Consciente (US$33)'),
'__WA_AUDIO__':wa('Hola Ana, quiero los Audios 7 Días de Afirmaciones S.A.R.A. (US$11.11)'),
'__WA_SESION__':wa('Hola Ana, quiero reservar una Sesión S.A.R.A. 1:1 online (US$160)'),
'__WA_PREMIUM__':wa('Hola Ana, quiero el Acompañamiento Premium S.A.R.A. (US$1,222)'),
'__WA_PRES__':wa('Hola Ana, quiero consultar disponibilidad y precios de las sesiones presenciales en Managua')}
for k,v in rep.items(): t=t.replace(k,v)
open(R+'/index.html','w',encoding='utf-8').write(t);print('index.html',len(t))
