from sym import *
S=Swiat('/home/claude/sb/out/BP_Auto_graf.txt');S.zdarzenie('ReceiveBeginPlay')
dt=1/60;t=0;rows=[]
def run(sek,keys=(),mouse=(0,0),co=''):
    global t
    for i in range(int(sek/dt)):
        S.prev=set(S.keys);S.keys=set(keys) if i>0 or not ('F' in keys) else set(keys);S.mouse=mouse;S.zdarzenie('ReceiveTick',dt);t+=dt
    v=S.var;print(f"{co:28s} t={t:5.1f} pawn={S.pawn:6s} poz=({S.loc[0]:7.0f},{S.loc[1]:6.0f},{S.loc[2]:5.0f}) yaw={v.get('Yaw',0):6.1f} pitch={S.rot[1]:5.1f} V={v.get('V',0)*.036:6.1f} km/h skręt={v.get('Skret',0):5.1f} ślizg={v.get('Slizg',0):5.1f} napis={S.vis} postać={[round(q) for q in S.ch['loc']]} ukryta={S.ch['hid']}")
run(.5,(),co='stoi, gracz obok')
run(.05,('F',),co='F: wsiada');run(.1,(),co='')
run(3,('W',),co='gaz 3 s');run(4,('W',),co='gaz 7 s (rampa)');run(3,('W',),co='gaz 10 s, ściana?');run(2,(),co='puszcza')
run(2,('S',),co='S hamuje/wsteczny');run(3,('S',),co='wsteczny dalej')
run(1,(),co='')
run(4,('W','D'),co='gaz+prawo');run(2,('W','D','SpaceBar'),co='ręczny w zakręcie');run(3,('SpaceBar',),co='ręczny stop')
run(.05,('F',),co='F: wysiada');run(.2,(),co='');run(.5,('W',),co='W po wyjściu (auto stoi)')
print(S.log)
