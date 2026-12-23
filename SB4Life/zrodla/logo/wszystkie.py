import cairocffi as cairo,math,os
from PIL import Image,ImageDraw,ImageFont
GF='/usr/share/fonts/truetype/google-fonts/ofl/'
FONT=dict(mont=GF+'montserrat/Montserrat[wght].ttf',anton=GF+'anton/Anton-Regular.ttf',archivo=GF+'archivoblack/ArchivoBlack-Regular.ttf',fira=GF+'firasans/FiraSans-ExtraBoldItalic.ttf',firab=GF+'firasans/FiraSans-Black.ttf',bitter=GF+'bitter/Bitter[wght].ttf')
W,H=1600,800;OUT='/mnt/user-data/outputs/Logo_marek';os.makedirs(OUT,exist_ok=True)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def poly(g,pts):
    g.move_to(*pts[0]);[g.line_to(*p) for p in pts[1:]];g.close_path()
def kolo(g,x,y,r): g.new_sub_path();g.arc(x,y,r,0,2*math.pi)
def linia(g,pts,w,c):
    g.move_to(*pts[0]);[g.line_to(*p) for p in pts[1:]];g.set_line_width(w);g.set_line_cap(1);g.set_line_join(1);g.set_source_rgb(*c);g.stroke()
# ---- ikony: układ od -200 do 200, środek w zerze; a=kolor główny, b=akcent
def voltz(g,a,b):
    poly(g,[(0+200*math.cos(math.pi/6+i*math.pi/3),200*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)]);g.set_source_rgb(*a);g.fill()
    poly(g,[(30,-150),(-70,15),(5,15),(-35,150),(85,-25),(10,-25),(55,-150)]);g.set_source_rgb(*b);g.fill()
def opos(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*a);g.fill()
    kolo(g,0,15,115);g.set_source_rgb(*b);g.fill();kolo(g,0,15,62);g.set_source_rgb(*a);g.fill()
    for s in (-1,1): poly(g,[(s*55,-80),(s*105,-160),(s*118,-55)]);g.set_source_rgb(*b);g.fill()
    g.move_to(100,85);g.curve_to(180,120,170,190,110,175);g.curve_to(70,165,85,125,120,135);g.set_line_width(22);g.set_line_cap(1);g.set_source_rgb(*b);g.stroke()
def strata(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*a);g.fill()
    linia(g,[(-130,-95),(-45,-10),(5,-60),(115,75)],34,b);poly(g,[(140,100),(60,95),(130,25)]);g.set_source_rgb(*b);g.fill()
def raban(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*a);g.fill()
    poly(g,[(-120,-40),(-60,-40),(20,-100),(20,100),(-60,40),(-120,40)]);g.set_source_rgb(*b);g.fill()
    for r in (60,105,150): g.new_sub_path();g.arc(20,0,r,-.75,.75);g.set_line_width(20);g.set_line_cap(1);g.stroke()
def tomata(g,a,b):
    g.save();g.scale(1.15,1);kolo(g,0,25,165);g.restore();g.set_source_rgb(*a);g.fill()
    g.save();g.scale(1.15,1);kolo(g,-55,-25,45);g.restore();g.set_source_rgba(1,1,1,.25);g.fill()
    poly(g,[(0+90*math.cos(i*math.pi/5-math.pi/2)*(1 if i%2==0 else .35),-120+60*math.sin(i*math.pi/5-math.pi/2)*(1 if i%2==0 else .35)) for i in range(10)]);g.set_source_rgb(*b);g.fill()
    linia(g,[(0,-130),(15,-185)],16,b)
def walach(g,a,b):
    g.move_to(0,-200);g.line_to(185,-130);g.line_to(150,120);g.line_to(0,200);g.line_to(-150,120);g.line_to(-185,-130);g.close_path();g.set_source_rgb(*a);g.fill()
    g.move_to(-70,150);g.curve_to(-80,60,-60,0,-30,-40);g.line_to(-45,-110);g.line_to(-5,-75);g.curve_to(40,-110,95,-80,110,-30);g.line_to(120,20);g.curve_to(105,40,80,35,70,20);g.curve_to(45,10,25,30,40,150);g.close_path();g.set_source_rgb(*b);g.fill()
    kolo(g,50,-45,11);g.set_source_rgb(*a);g.fill()
    g.move_to(-30,-40);g.curve_to(-90,-20,-100,40,-90,90);g.set_line_width(20);g.set_source_rgb(*b);g.stroke()
def burda(g,a,b):
    poly(g,[(200*math.cos(math.pi/8+i*math.pi/4),200*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]);g.set_source_rgb(*a);g.fill()
    g.move_to(-95,-60);g.curve_to(-100,-150,90,-160,100,-60);g.line_to(100,40);g.curve_to(100,80,70,90,40,90);g.line_to(-60,90);g.curve_to(-90,90,-100,60,-95,30);g.close_path();g.set_source_rgb(*b);g.fill()
    g.save();g.translate(-100,-10);g.rotate(-.3);g.scale(.55,1);kolo(g,0,0,55);g.restore();g.set_source_rgb(*b);g.fill()
    g.rectangle(-70,100,150,55);g.fill();linia(g,[(-70,40),(15,45)],10,a)
def fahrdi(g,a,b):
    g.save();g.scale(1.3,1);kolo(g,0,0,150);g.restore();g.set_source_rgb(*a);g.fill()
    poly(g,[(-40,-95),(105,-95),(95,-55),(-5,-55),(-15,-15),(70,-15),(60,25),(-25,25),(-45,100),(-90,100)]);g.set_source_rgb(*b);g.fill()
    for y,x0 in ((-75,-170),(5,-160),(80,-185)): linia(g,[(x0,y),(x0+70,y)],16,b)
def prusak(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*b);g.fill()
    for s in (-1,1):
        for y,dx in ((-25,1),(25,0),(70,-1)): linia(g,[(s*35,y),(s*95,y-15+dx*10),(s*130,y+30)],12,a)
        g.move_to(s*12,-95);g.curve_to(s*40,-150,s*90,-170,s*130,-160);g.set_line_width(8);g.set_source_rgb(*a);g.stroke()
    g.save();g.scale(.62,1);kolo(g,0,30,110);g.restore();g.set_source_rgb(*a);g.fill()
    g.save();g.scale(.8,.6);kolo(g,0,-140,50);g.restore();g.fill()
    linia(g,[(0,-40),(0,130)],4,b)
def szwindel(g,a,b):
    poly(g,[(-170,-110),(70,-110),(180,0),(70,110),(-170,110)]);g.set_source_rgb(*a);g.fill();kolo(g,115,0,18);g.set_source_rgb(*b);g.fill()
    kolo(g,-95,-35,22);g.set_source_rgb(*b);g.fill();linia(g,[(-30,-35),(20,-35)],14,b)
    g.new_sub_path();g.arc(-55,0,70,.35,2.8);g.set_line_width(16);g.set_line_cap(1);g.set_source_rgb(*b);g.stroke()
def markt(g,a,b):
    g.rectangle(-190,-190,380,380);g.set_source_rgb(*a);g.fill()
    g.new_sub_path();g.arc(0,-30,95,math.pi,2*math.pi);g.set_line_width(22);g.set_source_rgb(*b);g.stroke()
    poly(g,[(-145,-30),(145,-30),(110,135),(-110,135)]);g.fill()
    for x in (-60,0,60): linia(g,[(x,0),(x*.8,110)],12,a)
def golomp(g,a,b): pass
def golab_wklej(im):
    import numpy as np
    z=np.array(Image.open('/mnt/user-data/uploads/b16bd965-image.png').convert('L'))<110
    kr=np.array(Image.open('/mnt/user-data/uploads/370dfee6-image.png').convert('L'))<128;yy,xx=np.where(kr);kr=kr[yy.min():yy.max()+1,xx.min():xx.max()+1]
    km=Image.fromarray((kr*255).astype('uint8'));kk=440/km.height;km=km.resize((int(km.width*kk),440),Image.LANCZOS)
    im.paste(Image.new('RGBA',km.size,(17,17,17,255)),(int(330-km.width/2),180),km)
    ys,xs=np.where(z);z=z[ys.min():ys.max()+1,xs.min():xs.max()+1][:,::-1]
    m=Image.fromarray((z*255).astype('uint8'));k=min(255/m.width,235/m.height);m=m.resize((int(m.width*k),int(m.height*k)),Image.LANCZOS)
    biel=Image.new('RGBA',m.size,(255,255,255,255));im.paste(biel,(int(330-m.width/2),int(400+40-m.height/2)),m)
def bobr(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*a);g.fill()
    for s in (-1,1): kolo(g,s*100,-110,38);g.set_source_rgb(*b);g.fill()
    g.save();g.scale(1,.9);kolo(g,0,0,125);g.restore();g.set_source_rgb(*b);g.fill()
    for s in (-1,1): kolo(g,s*45,-30,14);g.set_source_rgb(*a);g.fill()
    g.save();g.scale(1.4,1);kolo(g,0,30,32);g.restore();g.set_source_rgb(*a);g.fill()
    g.rectangle(-30,55,28,50);g.rectangle(2,55,28,50);g.set_source_rgb(1,1,.95);g.fill();linia(g,[(0,55),(0,105)],4,a)
def myskie(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*a);g.fill()
    for s in (-1,1): kolo(g,s*95,-80,62);g.set_source_rgb(*b);g.fill()
    g.save();g.scale(1,.95);kolo(g,0,30,105);g.restore();g.set_source_rgb(*b);g.fill()
    for s in (-1,1): kolo(g,s*38,5,12);g.set_source_rgb(*a);g.fill();linia(g,[(s*30,70),(s*150,55)],5,b);linia(g,[(s*30,80),(s*150,95)],5,b)
    kolo(g,0,60,16);g.set_source_rgb(.9,.35,.4);g.fill()
def szczyniec(g,a,b):
    kolo(g,0,0,195);g.set_source_rgb(*a);g.fill()
    g.move_to(0,-140);g.curve_to(60,-40,115,10,115,65);g.curve_to(115,135,60,165,0,165);g.curve_to(-60,165,-115,135,-115,65);g.curve_to(-115,10,-60,-40,0,-140);g.close_path();g.set_source_rgb(*b);g.fill()
    for x,y,r in ((-40,-40,32),(0,-60,36),(40,-38,30),(-10,-20,30),(30,-10,24)): kolo(g,x,y,r);g.set_source_rgb(1,.98,.92);g.fill()
    kolo(g,-45,90,14);g.set_source_rgba(1,1,1,.5);g.fill()
# nazwa, ikona, kolor główny, akcent, kolor napisu, tło szyldu, krój, wielkie litery
M=[('Voltz',voltz,'#1D4ED8','#FDE047','#1E3A8A','#0B1B3F','archivo',False),
   ('Opos',opos,'#4B5563','#F3F4F6','#374151','#111827','firab',False),
   ('Strata',strata,'#166534','#F8FAFC','#14532D','#052E16','archivo',True),
   ('Raban',raban,'#F59E0B','#1F2937','#1F2937','#1F2937','anton',True),
   ('Tomata',tomata,'#DC2626','#16A34A','#991B1B','#450A0A','fira',False),
   ('Walach',walach,'#7C2D12','#FDE68A','#7C2D12','#2A0F05','bitter',True),
   ('Burda',burda,'#B91C1C','#F8FAFC','#111827','#111111','anton',True),
   ('Fahrdi',fahrdi,'#334155','#E2E8F0','#1E293B','#0F172A','fira',True),
   ('Prusak',prusak,'#5B2C0E','#F59E0B','#5B2C0E','#1C0D04','archivo',False),
   ('Szwindel',szwindel,'#7C3AED','#FEF08A','#5B21B6','#2E1065','firab',False),
   ('Markt',markt,'#EA580C','#FFFFFF','#9A3412','#431407','archivo',True),
   ('GO łomp',golomp,'#111111','#FFFFFF','#D21F26','#F4F4F2','mont',True),
   ('Bóbr',bobr,'#78350F','#D6A35C','#78350F','#2B1206','anton',True),
   ('Myskie',myskie,'#CA8A04','#E5E7EB','#713F12','#1C1405','bitter',False),
   ('Szczyniec',szczyniec,'#A16207','#FDE047','#713F12','#1F1300','anton',True)]
def rysuj(nm,ikona,a,b,kn,tlo,kroj,wiel,szyld):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);g=cairo.Context(s)
    if szyld: g.set_source_rgb(*hx(tlo));g.paint()
    g.save();g.translate(330,400);g.scale(1.05,1.05);ikona(g,hx(a),hx(b));g.restore();s.write_to_png('/tmp/_i.png')
    im=Image.open('/tmp/_i.png').convert('RGBA')
    if nm=='GO łomp': golab_wklej(im)
    d=ImageDraw.Draw(im);t=nm.upper() if wiel else nm
    sz=260
    while True:
        f=ImageFont.truetype(FONT[kroj],sz)
        if kroj in ('bitter','mont'): f.set_variation_by_axes([800])
        bb=d.textbbox((0,0),t,font=f)
        if bb[2]-bb[0]<=860 or sz<80: break
        sz-=10
    kol=(250,247,240) if szyld and nm!='GO łomp' else tuple(int(c*255) for c in hx(kn))
    d.text((620,400),t,font=f,anchor='lm',fill=kol);return im
lista=[]
for m in M:
    for sz in (False,True):
        im=rysuj(*m,sz);p=os.path.join(OUT,'%s_%s.png'%(m[0].replace(' ','_').replace('ł','l').replace('ó','o'),'szyld' if sz else 'logo'));im.save(p)
        if not sz: lista.append(im)
S=Image.new('RGB',(1600,400*len(lista)//2+400),(238,238,232))
for i,im in enumerate(lista): S.paste(im.resize((800,400)),(i%2*800,i//2*400),im.resize((800,400)))
S.save('/mnt/user-data/outputs/Logo_marek_przeglad.jpg',quality=88)

# GO łomp: kropla z gołębiem zamiast litery Ł
def golomp_napis(szyld):
    import numpy as np
    im=Image.new('RGBA',(W,H),(244,244,242,255) if szyld else (0,0,0,0));d=ImageDraw.Draw(im)
    f=ImageFont.truetype(FONT['mont'],235);f.set_variation_by_axes([800]);red=(210,31,38)
    caps=d.textbbox((0,0),'O',font=f);ch=caps[3]-caps[1]
    kr=np.array(Image.open('/mnt/user-data/uploads/370dfee6-image.png').convert('L'))<128;yy,xx=np.where(kr);kr=kr[yy.min():yy.max()+1,xx.min():xx.max()+1]
    kh0=int(ch*1.32);_k0=Image.fromarray((kr*255).astype('uint8'));kw0=int(_k0.width*kh0/_k0.height)
    kh=int(ch*1.62);km=_k0.resize((int(_k0.width*kh/_k0.height),kh),Image.LANCZOS)
    z=np.array(Image.open('/mnt/user-data/uploads/b16bd965-image.png').convert('L'))<110;ys,xs=np.where(z);z=z[ys.min():ys.max()+1,xs.min():xs.max()+1][:,::-1]
    gm=Image.fromarray((z*255).astype('uint8')).rotate(-30,Image.BICUBIC,expand=True);k=min(km.width*.86/gm.width,kh*.66/gm.height);gm=gm.resize((int(gm.width*k),int(gm.height*k)),Image.LANCZOS)
    w1=d.textlength('GO',font=f);w2=d.textlength('OMP',font=f);gap=18;tot=w1+gap+kw0+gap+w2;x0=(W-tot)/2;base=400+ch/2
    d.text((x0,base),'GO',font=f,fill=red,anchor='ls')
    kx0=x0+w1+gap;kx=int(kx0+kw0/2-km.width/2);ky=int(base-kh0/2-kh/2-ch*.08);im.paste(Image.new('RGBA',km.size,(17,17,17,255)),(kx,ky),km)
    im.paste(Image.new('RGBA',gm.size,(255,255,255,255)),(int(kx+km.width/2-gm.width/2),int(ky+kh*.62-gm.height/2)),gm)
    d.text((kx0+kw0+gap,base),'OMP',font=f,fill=red,anchor='ls');return im
for sz in (False,True): golomp_napis(sz).save(os.path.join(OUT,'GO_lomp_%s.png'%('szyld' if sz else 'logo')))
