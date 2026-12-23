from sym_rzut import *
S=Swiat('/home/claude/sb/out/BP_Rzucanie_graf.txt');S.dodaj('b0',(60,0,8))
for n in ['Kamyk','Bastula','Sordyl','PCK','Matew','Pepula','Wladys']:
    S.var.update({'N_'+n:None,'Faza_'+n:0.,'CzasL_'+n:0.,'Plecy_'+n:False,'YO_'+n:90.,'HP_'+n:[0,-35,0],'HB_'+n:[0,35,0],'WP_'+n:'WP_'+n,'WB_'+n:'WB_'+n,'ST_'+n:'ST_'+n,'PR_'+n:'NoCollision',
                  'KH_'+n:'KH','KG_'+n:'KG','KL_'+n:'KL','KR_'+n:'KR','KS_'+n:'KS'})
S.var.update(TH=[0,0,0],TG=[0,0,0],TL=[0,0,0],TR=[0,0,0])
S.npc['Kamyk']=dict(loc=[900,0,0]);S.var['N_Kamyk']='Kamyk'
dt=1/60
def run(sek,keys=()):
    for i in range(max(1,int(sek/dt))): S.prev=set(S.keys);S.keys=set(keys);S.tick(dt)
def stan(co): k=S.npc['Kamyk'];print(f"{co:26s} faza={S.var['Faza_Kamyk']} czas={S.var['CzasL_Kamyk']:.2f} profil={k.get('profil')} ragdoll={k.get('ragdoll')} anim={k.get('anim')} poz={[round(q) for q in k['loc']]} obrót={[round(q) for q in k.get('rot',[0,0,0])]} plecy={S.var['Plecy_Kamyk']}")
S.kamyaw=0;S.kampitch=-7;run(.1);run(.02,('E',));run(.5,('RightMouseButton',));run(.02,('RightMouseButton','LeftMouseButton'));run(.6,('RightMouseButton',));run(1.0);stan('po trafieniu')
# ragdoll leży na plecach: biodra w (980,40,15), głowa na wschód (+x), lewe biodro na +y... postać patrzy w górę
H=[980,40,15];S.npc['Kamyk']['kosci']=dict(KH=H,KG=[1040,40,18],KL=[980,48,15],KR=[980,32,15])
# sprawdzenie: głowa +x, L-R = +y -> klatka = cross(+x,+y)=+z: plecy
run(3.5);stan('leży')
run(.3);stan('zaczyna wstawać')
run(2.7);stan('wstał')
S.npc['Kamyk']['kosci']=dict(KH=H,KG=[1040,40,18],KL=[980,32,15],KR=[980,48,15])
S.var['Faza_Kamyk']=1.0;S.var['CzasL_Kamyk']=3.9;run(.2);stan('drugi raz, na brzuchu')

# na boku (klatka w +y, lekko w górę): moment ma obracać klatkę w górę
S.npc['Kamyk']['kosci']=dict(KH=H,KG=[1040,40,15],KL=[980,40,13],KR=[980,40,19]);S.npc['Kamyk'].pop('moment',None)
import math
L_,R_=[980,40,13],[980,40,19]
# lekko w górę: przesuń lewe biodro
S.npc['Kamyk']['kosci']['KL']=[980,41.5,13.2];S.npc['Kamyk']['kosci']['KR']=[980,38.5,18.8]
S.var['Faza_Kamyk']=1.0;S.var['CzasL_Kamyk']=1.0;run(.05);m=S.npc['Kamyk'].get('moment');print('moment',m)
c=cross(sub([1040,40,15],H),sub(S.npc['Kamyk']['kosci']['KL'],S.npc['Kamyk']['kosci']['KR']));c=nor(c);a=nor(sub([1040,40,15],H));d=cross(mul(a,m[0][0]/abs(m[0][0])),c);print('klatka',[round(x,2) for x in c],'zmiana klatki',[round(x,2) for x in d],'-> z rośnie' if d[2]*c[2]>0 or c[2]==0 else 'ŹLE')
