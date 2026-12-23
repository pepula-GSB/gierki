s=open('dom62.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("Hm,He=7.3,5.6","Hm,He=7.3,6.3")
a=s.index("wall((Wd,Dp),(-1,0),Wd-Ex,Hm,zb");b=s.index("\n",a)
s=s[:a]+"wall((Wd,Dp),(-1,0),Wd-Ex,Hm,zb,[(5.4,3.35,.85,2.15,'balkon'),(3.1,1.75,.7,1.25,'okno1')],'Tynk_dom_zac')   # podwórko wg zdjęcia"+s[b:]
r("wall((Ex,Dp),(0,1),Ey-Dp,He,zb,[])","wall((Ex,Dp),(0,1),Ey-Dp,He,zb,[(.75,.3,.95,2.1,'drzwi')])")
r("[(2.5,1.7,1.0,1.2,'okno'),(2.5,4.0,1.0,1.2,'okno')]","[(1.9,4.3,.95,1.45,'okno'),(.75,1.55,.85,1.35,'okno1'),(2.1,2.1,.35,.5,'okno1'),(3.5,.35,.95,2.1,'drzwi')]")
r("(-.13,Dp-.2),(Wd+.07,Dp-.15)]","(-.13,Dp-.2)]")
r("for y in np.arange(.3,7.6,.75)","for y in np.arange(.3,4.4,.75)")
r("(12.6,-4.4),(13.3,9.3)]","(12.6,-4.4),(13.6,2),(14.0,8.4)],[(14.0,13.3),(14.1,21)]")
r("[(8.5,10.0),(19.5,10.0),(19.6,14.3),(5.2,14.3),(5.2,12.6),(8.5,12.6)]","[(19.6,8.5),(19.6,13.2),(13.2,13.2),(10.4,13.4),(9.8,14.6),(5.6,14.8),(4.9,19.5),(.6,19.5),(-1,17),(-1,12.4),(5,12.4),(5,10),(11,10),(11.1,8.5)]")
r("    if m=='Siatka':","    if m.startswith('Siatka'):")
i=s.index("# --- balkon i wejście");j=s.index("# --- zieleń pod ścianami");blk=s[i:j].replace("'Metal_ciemny'","'Rdza'")
old="bx('Rdza',Wd,Wd+.12,9.35,9.7,3.15,3.4)"; assert old in blk
s=s[:i]+blk.replace(old,"bx('Metal_ciemny',Wd,Wd+.06,9.45,9.7,3.2,3.4);bx('Metal_ciemny',Wd-.5,Wd-.15,Dp,Dp+.05,3.2,3.42);bx('Skrzynka_gaz',Wd,Wd+.35,5.9,7.0,1.0,1.6);bx('Metal_ciemny',Wd+.35,Wd+.36,6.1,6.8,1.1,1.45);bx('Cokol',Wd,Wd+.4,5.85,7.05,1.6,1.66)")+s[j:]
r("        if k=='wneka':","        if k=='wneka0': continue\n        if k=='otwor': quad('Czern',P(a0,b,-R),P(a1,b,-R),P(a1,b1,-R),P(a0,b1,-R)); continue\n        if k=='wneka':")
k=s.index("T['Siatka']=(");s=s[:k]+"T['Siatka_zielona']=(Image.fromarray(np.dstack([np.full((m,m),40,np.uint8),np.full((m,m),120,np.uint8),np.full((m,m),75,np.uint8),np.where(g<.07,255,0).astype(np.uint8)]),'RGBA'),.16);"+s[k:]
r("    y,x=np.mgrid[:n,:n]/n;b=noise(n,3)","    mo_=np.clip(noise(n,51,((4,1),(8,.9),(32,.8),(128,.7),(256,.5)))-.35,0,1.6)[...,None];T['Tynk_dom_zac']=(img(c*(1+.011*a+.02*f)[...,None]*(1-mo_*np.array([.27,.29,.32]))),4.)\n    y,x=np.mgrid[:n,:n]/n;b=noise(n,3)")
r("'Sztachety':(.23","'Tabliczka':(.86,.52,.12),'Tynk_dom_zac':(.80,.66,.48),'Zielony':(.11,.42,.26),'Zielony_jasny':(.22,.72,.22),'Siatka_zielona':(.16,.47,.3),'Rdza':(.33,.19,.14),'Blacha':(.40,.39,.38),'Beton_stary':(.36,.37,.35),'Czern':(.03,.03,.03),'Deski_szare':(.30,.26,.23),'Kwiaty_biale':(.95,.93,.88),'Skrzynka_gaz':(.72,.56,.30),'Sztachety':(.23")
r("T['Deski_ciemne']=","T['Deski_szare']=(img(np.array([96,84,74.])*(1+.14*w2)[...,None]),.8);T['Deski_ciemne']=")
D62=s
s=open('build.py').read()
r(",dom91\n",",dom91,dom92\n"); r("MOD={91:","G92=dom92.build(z62)\nMOD={92:('Bud_092_garaz_bastuli_',g62,G92,fr62,5.2),91:")
r("if k!='Siatka'}","if not k.startswith('Siatka')}"); BLD=s
s=open('page.tpl').read()
r("const V={plo:","const V={bra:[[-.9,4.3,-25.5],[-12.5,3.2,-14.5]],plo:"); r('<button data-v="bli">','<button data-v="bra">Brama i garaż Bastuli</button><button data-v="bli">'); PG=s
s=open('out/sb4life_import.py').read();r('(91, "garaz"))','(91, "garaz"), (92, "garaz"))');compile(s,'x','exec');IM=s
s=open('out/CZYTAJ.txt').read();r("zgadnięta ściana od podwórka","ze wszystkich stron wg zdjęć");r("   Bud_091  ","   Bud_092        garaż Bastuli, studnia i zielona brama   zgadnięty tył i bok od zachodu\n   Bud_091  ");RD=s
for f,t in (('dom62.py',D62),('build.py',BLD),('page.tpl',PG),('out/sb4life_import.py',IM),('out/CZYTAJ.txt',RD)): open(f,'w').write(t)
