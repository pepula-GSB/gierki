import cairocffi as cairo,math
from PIL import Image,ImageDraw,ImageFont
W,H=1600,800
def traszka(g,cx,cy,s,kol_cialo,kol_brzuch,kol_oko):
    g.save();g.translate(cx,cy);g.scale(s,s)
    # ogon falisty
    g.move_to(-60,10);g.curve_to(-160,40,-200,-60,-300,-20);g.curve_to(-250,10,-190,70,-60,40);g.close_path();g.set_source_rgb(*kol_cialo);g.fill()
    # łapy: przednie do przodu, tylne do tyłu
    g.set_line_cap(cairo.LINE_CAP_ROUND);g.set_line_width(15);g.set_source_rgb(*kol_cialo)
    for x,y,dx,k in ((75,0,1,1),(75,0,1,-1),(-35,5,-1,1),(-35,5,-1,-1)):
        x1,y1=x+dx*18,y+k*48;x2,y2=x+dx*38,y+k*62
        g.move_to(x,y+k*12);g.curve_to(x+dx*5,y+k*35,x1,y1,x2,y2);g.stroke()
        for a in (-.7,0,.7):
            ang=math.atan2(k*1,dx*1)+a;g.move_to(x2,y2);g.line_to(x2+math.cos(ang)*14,y2+math.sin(ang)*14);g.set_line_width(7);g.stroke()
        g.set_line_width(15)
    # ciało
    g.save();g.scale(1,.42);g.arc(10,10,110,0,2*math.pi);g.restore();g.set_source_rgb(*kol_cialo);g.fill()
    # brzuch / pas
    g.save();g.scale(1,.18);g.arc(15,90,85,0,2*math.pi);g.restore();g.set_source_rgb(*kol_brzuch);g.fill()
    # grzebień
    g.move_to(-95,-30)
    for i in range(9): x=-95+i*20;g.line_to(x+10,-58+ (6 if i%2 else 0));g.line_to(x+20,-38)
    g.line_to(90,-38);g.close_path();g.set_source_rgb(*kol_cialo);g.fill()
    # głowa
    g.save();g.scale(1,.75);g.arc(125,0,46,0,2*math.pi);g.restore();g.set_source_rgb(*kol_cialo);g.fill()
    # oko i uśmiech
    g.arc(140,-14,12,0,7);g.set_source_rgb(1,1,1);g.fill();g.arc(143,-14,6.5,0,7);g.set_source_rgb(*kol_oko);g.fill()
    g.arc(130,6,26,.25,1.15);g.set_line_width(5);g.set_source_rgb(*kol_oko);g.stroke()
    # kropki
    for x,y,r in ((-40,-12,7),(-5,-22,6),(30,-10,7),(60,-24,5),(-70,0,5)): g.arc(x,y,r,0,7);g.set_source_rgb(*kol_brzuch);g.fill()
    g.restore()
def logo(plik,tlo):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);g=cairo.Context(s)
    if tlo:
        g.set_source_rgb(.06,.27,.30);g.paint()
        # pomarańczowy znaczek w kształcie liścia
    g.save();g.translate(330,400);g.rotate(-.12)
    g.move_to(-250,0);g.curve_to(-250,-230,250,-230,270,-10);g.curve_to(250,230,-250,230,-250,0);g.close_path();g.set_source_rgb(.98,.55,.10);g.fill_preserve()
    g.set_line_width(14);g.set_source_rgb(1,.93,.80);g.stroke();g.restore()
    traszka(g,350,400,.95,(.06,.27,.30),(.99,.80,.25),(.06,.27,.30))
    s.write_to_png('/tmp/_l.png')
    im=Image.open('/tmp/_l.png').convert('RGBA');d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf',250);f.set_variation_by_axes([900,100])
    kol=(255,240,215) if tlo else (15,69,77)
    d.text((660,400),'traszka',font=f,anchor='lm',fill=kol)
    im.save(plik)
logo('/mnt/user-data/outputs/Traszka_logo.png',False);logo('/mnt/user-data/outputs/Traszka_szyld.png',True)
