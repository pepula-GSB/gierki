import cairocffi as cairo,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto-Italic[wdth,wght].ttf';FN='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def font(p,size,w,wd):
    f=ImageFont.truetype(p,size);f.set_variation_by_axes([w,wd]);return f
def zapisz(s,n): s.write_to_png(n)
# tarcza 512x512 (HUD rysuje 256): 0-200 km/h od -135 do +135 stopni
S=512;c=S/2;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S);g=cairo.Context(s)
g.arc(c,c,236,0,2*math.pi);g.set_source_rgba(.035,.04,.05,.80);g.fill()
g.arc(c,c,236,0,2*math.pi);g.set_line_width(5);g.set_source_rgba(.92,.92,.87,.55);g.stroke()
kat=lambda v:math.radians(-135+v*1.35-90)
g.set_line_width(10);g.set_source_rgba(.75,.12,.10,.95);g.arc(c,c,200,kat(160),kat(200));g.stroke()
for v in range(0,201,5):
    a=kat(v);d=v%20==0;h=v%10==0;r0=200-(28 if d else 18 if h else 10)
    g.set_line_width(6 if d else 3.5 if h else 2.5);g.set_source_rgba(.95,.95,.9,1 if d else .8)
    g.move_to(c+math.cos(a)*r0,c+math.sin(a)*r0);g.line_to(c+math.cos(a)*204,c+math.sin(a)*204);g.stroke()
s.flush();im=Image.frombuffer('RGBA',(S,S),bytes(s.get_data()),'raw','BGRa',0,1).copy();d=ImageDraw.Draw(im);f=font(FN,40,700,85)
for v in range(0,201,20):
    a=kat(v);x,y=c+math.cos(a)*142,c+math.sin(a)*142;d.text((x,y),str(v),font=f,fill=(240,240,232,255),anchor='mm')
d.text((c,c+186),'km/h',font=font(FN,26,600,90),fill=(200,200,192,255),anchor='mm');im.save('T_HUD_licznik.png')
# wskazówka (pionowo do góry, obraca się wokół środka)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S);g=cairo.Context(s)
g.move_to(c-9,c+34);g.line_to(c-3.5,c-196);g.line_to(c+3.5,c-196);g.line_to(c+9,c+34);g.close_path();g.set_source_rgba(.93,.17,.12,1);g.fill()
g.arc(c,c,22,0,7);g.set_source_rgba(.08,.08,.09,1);g.fill_preserve();g.set_line_width(4);g.set_source_rgba(.85,.85,.8,1);g.stroke();s.write_to_png('T_HUD_wskazowka.png')
# nazwa auta jak w grach: gruba kursywa do prawej, z cieniem
def nazwa(t,plik):
    W,H=2048,512;im=Image.new('RGBA',(W,H),(0,0,0,0));f=font(F,300,900,90);d=ImageDraw.Draw(im)
    x=W-40;y=H/2;m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((x,y),t,font=f,anchor='rm',stroke_width=18,stroke_fill=255,fill=255)
    cien=Image.new('RGBA',(W,H),(0,0,0,0));cien.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.75)));im.alpha_composite(cien,(8,10))
    d=ImageDraw.Draw(im);d.text((x,y),t,font=f,anchor='rm',stroke_width=9,stroke_fill=(10,10,12,255),fill=(246,244,236,255));im.resize((1024,256),Image.LANCZOS).save(plik)
nazwa('Bastillo','T_Auto_Bastillo.png')
# podgląd w rogu 1920x1080
B=Image.new('RGB',(1920,1080),(120,130,120));B.paste(Image.open('/home/claude/auto/c_a.png').resize((1920,1280)).crop((0,100,1920,1180)))
L=Image.open('T_HUD_licznik.png').resize((256,256),Image.LANCZOS);N=Image.open('T_HUD_wskazowka.png').resize((256,256),Image.LANCZOS).rotate(-(57*1.35-135),Image.BICUBIC)
B.paste(L,(1920-296,784),L);B.paste(N,(1920-296,784),N);d=ImageDraw.Draw(B);d.text((1920-168,966),'57',font=font(FN,46,600,100),anchor='mt',fill=(235,235,222))
Nn=Image.open('T_Auto_Bastillo.png').resize((512,128),Image.LANCZOS);B.paste(Nn,(1920-552,640),Nn);B.save('hud_podglad.jpg',quality=88)
