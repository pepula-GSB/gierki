from sym_rzut import *
S=Swiat('/home/claude/sb/out/BP_Rzucanie_graf.txt')
for i,p in enumerate([(60,0,8),(60,10,8),(60,-10,8)]): S.dodaj('b%d'%i,p)
for n in ['Kamyk','Bastula','Sordyl','PCK','Matew','Pepula','Wladys']:
    S.var.update({'N_'+n:None,'Faza_'+n:0.,'CzasL_'+n:0.,'Plecy_'+n:False,'YO_'+n:90.,'HP_'+n:[0,-35,0],'HB_'+n:[0,35,0],'WP_'+n:'WP_'+n,'WB_'+n:'WB_'+n,'ST_'+n:'ST_'+n,'PR_'+n:'NoCollision','KH_'+n:'KH','KG_'+n:'KG','KL_'+n:'KL','KR_'+n:'KR'})
S.var.update(TH=[0,0,0],TG=[0,0,0],TL=[0,0,0],TR=[0,0,0])
S.npc['Kamyk']=dict(loc=[900,0,0],kosci=dict(KH=[980,40,15],KG=[1040,40,18],KL=[980,48,15],KR=[980,32,15]));S.var['N_Kamyk']='Kamyk';S.npc['Sordyl']=dict(loc=[400,900,0])
dt=1/60
def run(sek,keys=()):
    for i in range(max(1,int(sek/dt))): S.prev=set(S.keys);S.keys=set(keys);S.tick(dt)
def pokaz(co): print(f"{co:34s} leci={S.var['Leci']} butelki={list(S.b)} odłamki={sum(q['vis'] for q in S.odl.values())} npc={ {k:v.get('profil') for k,v in S.npc.items()} }")
# 1: rzut w Kamyka (prosto, celowanie)
S.kamyaw=0;S.kampitch=-7;run(.1);run(.02,('E',));run(.5,('RightMouseButton',));run(.02,('RightMouseButton','LeftMouseButton'));run(.6,('RightMouseButton',));pokaz('rzut w stronę Kamyka');run(1.5);pokaz('po locie')
# 2: rzut w ziemię blisko
S.kampitch=-35;run(.02,('E',));run(.3,('RightMouseButton',));run(.02,('RightMouseButton','LeftMouseButton'));run(.6,('RightMouseButton',));run(1.0);pokaz('rzut w ziemię')
run(5);pokaz('5 s później')
# 3: G odkłada: nie rozbija się
run(.02,('E',));run(.02,('G',));run(2);pokaz('odłożona G')
# 4: rzut w ścianę x=1500 płasko i daleko
S.npc.clear();S.b['b2']['loc']=list(add(S.gracz['loc'],[40,0,-82]));S.kampitch=2;run(.1);run(.02,('E',));run(.3,('RightMouseButton',));run(.02,('RightMouseButton','LeftMouseButton'));run(.6,('RightMouseButton',));run(2);pokaz('rzut w ścianę')
print('\n'.join(S.log))
