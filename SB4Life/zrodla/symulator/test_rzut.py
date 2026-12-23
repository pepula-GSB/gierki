from sym_rzut import *
S=Swiat('/home/claude/sb/out/BP_Rzucanie_graf.txt');S.dodaj('butelka1',(60,0,8));S.dodaj('butelka2',(600,300,8))
dt=1/60;t=[0.]
def run(sek,keys=(),co='',ruch=None):
    for i in range(max(1,int(sek/dt))):
        S.prev=set(S.keys);S.keys=set(keys)
        if ruch and S.ignoruj: ruch=None
        if ruch: S.gracz['loc']=add(S.gracz['loc'],mul(ruch,dt));S.gracz['vel']=ruch
        else: S.gracz['vel']=[0,0,0]
        S.tick(dt);t[0]+=dt
    Z=dict(loc=[0,0,0],phys=0,coll='-');b1,b2=S.b.get('butelka1',Z),S.b.get('butelka2',Z);v=S.var
    print(f"{co:30s} t={t[0]:5.2f} rzuca={v['Rzuca']} stoi={S.ignoruj>0} trzyma={v['Trzymany']} cel={v['Cel']:.2f} ramię={S.ramie['TargetArmLength']:5.0f} off={[round(q) for q in S.ramie['SocketOffset']]} obrót_za_kamerą={S.gracz['ctrlyaw']} napis={S.napis['vis']} b1={[round(q) for q in b1['loc']]} fiz={b1['phys']} kol={b1['coll']} b2={[round(q) for q in b2['loc']]}")
run(.3,co='stoi przy butelce')
run(.02,('E',),co='E');run(.3,co='trzyma, idzie',ruch=[150,0,0])
S.kamyaw=30;run(.5,('RightMouseButton',),co='celuje (kamera w prawo 30°)')
print('  osZ butelki',[round(q,2) for q in S.b['butelka1']['osZ']] if isinstance(S.b['butelka1']['osZ'],list) else S.b['butelka1'].get('osZ'))
run(.02,('RightMouseButton','LeftMouseButton'),co='LPM: zamach');run(.3,('RightMouseButton',),co='zamach trwa');run(.2,('RightMouseButton',),co='puszcza');print('  cel kamery',[round(q) for q in S.cel])
run(.4,('RightMouseButton',),co='koniec animacji',ruch=[100,0,0]);run(1.0,co='leci');run(.5,co='kamera wraca')
S.kamyaw=0;S.gracz['loc']=[520,300,90];run(.2,co='podchodzi do butelki 2')
run(.02,('E',),co='E');run(.02,('G',),co='G odkłada');run(1,co='leży')
run(.02,('E',),co='E znowu');run(.02,('LeftMouseButton',),co='LPM bez celowania');run(.6,co='',ruch=[100,0,0]);run(1.5,co='leci')
S.gracz['loc']=[5000,0,90];run(.1,co='daleko od butelek')
S.gracz['loc']=[S.b['butelka2']['loc'][0]-40,S.b['butelka2']['loc'][1],90];run(.02,('E',),co='podnosi b2');S.gracz['w_aucie']=True;run(.1,co='w aucie');print('  b2 ukryta',S.b['butelka2']['hid'])
S.gracz['w_aucie']=False;run(.1,co='wysiada');print('  b2 ukryta',S.b['butelka2']['hid'])
print(S.log);print(S.anim)
