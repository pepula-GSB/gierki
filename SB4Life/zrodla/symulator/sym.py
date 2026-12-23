# wykonuje tekst grafu Blueprintu (T3D) poza Unrealem na prostym świecie testowym
import re,math,sys
def parsuj(f):
    N={};P={}
    for b in re.findall(r'Begin Object Class=/Script/BlueprintGraph\.(\w+) Name="(\w+)"(.*?)End Object',open(f).read(),re.S):
        kl,nm,t=b;fn=re.search(r'MemberName="(\w+)"',t);n=dict(kl=kl,nm=nm,fn=fn and fn[1],pins={},out={})
        for p in re.findall(r'CustomProperties Pin \((.*)\)',t):
            pid=re.search(r'PinId=(\w+)',p)[1];pn=re.search(r'PinName="([^"]+)"',p)[1];d=re.search(r'DefaultValue="([^"]*)"',p);L=re.findall(r'(\w+) (\w+),',(re.search(r'LinkedTo=\(([^)]*)\)',p) or [0,''])[1])
            q=dict(id=pid,n=pn,out='EGPD_Output' in p,d=d and d[1],L=L,node=nm);n['pins'][pn]=q;P[pid]=q
        N[nm]=n
    return N,P
def V(x=0,y=0,z=0): return [float(x),float(y),float(z)]
def rm(r):
    p,y,ro=[math.radians(a) for a in (r[1],r[2],r[0])];SP,CP,SY,CY,SR,CR=math.sin(p),math.cos(p),math.sin(y),math.cos(y),math.sin(ro),math.cos(ro)
    return [[CP*CY,CP*SY,SP],[SR*SP*CY-CR*SY,SR*SP*SY+CR*CY,-SR*CP],[-(CR*SP*CY+SR*SY),CY*SR-CR*SP*SY,CR*CP]]
def tl(T,v): M=rm(T[1]);return [T[0][i]+v[0]*M[0][i]+v[1]*M[1][i]+v[2]*M[2][i] for i in range(3)]
def itl(T,w): M=rm(T[1]);d=[w[i]-T[0][i] for i in range(3)];return [sum(d[i]*M[k][i] for i in range(3)) for k in range(3)]
def dv(s):
    if s is None: return None
    if s in('true','false'): return s=='true'
    if re.fullmatch(r'-?[\d.]+(e-?\d+)?',s): return float(s)
    if re.fullmatch(r'-?[\d.]+, -?[\d.]+, -?[\d.]+',s): return [float(q) for q in s.split(',')]
    return s
# ---------- świat testowy: rampa 10% od x=1500 do 2500, ściana przy x=5000
def grunt(x,y): return 0 if x<1500 else (100 if x>2500 else (x-1500)*.1)
SCIANA=5000.
class Swiat:
    def __init__(s,graf):
        s.N,s.P=parsuj(graf);s.var={};s.loc=V(0,0,90);s.rot=V(0,0,0);s.keys=set();s.prev=set();s.pawn='postac';s.ch=dict(loc=V(-60,-200,90),hid=False,col=True);s.vis=None;s.log=[];s.mouse=(0,0)
        for k in ('Mysz',):s.var[k]=0.5
        s.var['Postac']=None
    def T(s): return [s.loc,s.rot]
    def val(s,pin):
        if pin['L']:
            src=s.P[pin['L'][0][1]];n=s.N[src['node']]
            if src['n'] in n['out']: return n['out'][src['n']]
            return s.pure(n,src['n'])
        return dv(pin['d'])
    def we(s,n,k): return s.val(n['pins'][k])
    def pure(s,n,pn):
        f=n['fn'];w=lambda k:s.we(n,k)
        if n['kl']=='K2Node_VariableGet':
            if f in('CharacterMovement',):return 'cmc'
            if f in s.var: return s.var[f]
            if f in('Ramie','Napis','Nadwozie') or f.startswith('Kolo'): return f
            return 0.0 if f not in('Jedzie','Reczny') else False
        if n['kl']=='K2Node_Self': return 'auto'
        A=lambda:w('A');B=lambda:w('B')
        O={'Multiply_DoubleDouble':lambda:A()*B(),'Add_DoubleDouble':lambda:A()+B(),'Subtract_DoubleDouble':lambda:A()-B(),'Divide_DoubleDouble':lambda:A()/B(),'SelectFloat':lambda:w('A') if w('bPickA') else w('B'),'SelectVector':lambda:w('A') if w('bPickA') else w('B'),
           'Greater_DoubleDouble':lambda:A()>B(),'Less_DoubleDouble':lambda:A()<B(),'BooleanAND':lambda:bool(A() and B()),'BooleanOR':lambda:bool(A() or B()),'Not_PreBool':lambda:not A(),'Abs':lambda:abs(A()),
           'FMax':lambda:max(A(),B()),'FMin':lambda:min(A(),B()),'FClamp':lambda:min(max(w('Value'),w('Min')),w('Max')),'DegAtan':lambda:math.degrees(math.atan(A())),'DegTan':lambda:math.tan(math.radians(A())),'DegSin':lambda:math.sin(math.radians(A())),
           'MakeVector':lambda:[w('X'),w('Y'),w('Z')],'Add_VectorVector':lambda:[a+b for a,b in zip(A(),B())],'Multiply_VectorFloat':lambda:[a*B() for a in A()],'Dot_VectorVector':lambda:sum(a*b for a,b in zip(A(),B())),
           'Vector_Normal2D':lambda:(lambda v,l:[v[0]/l,v[1]/l,0] if l>1e-8 else V())(A(),math.hypot(A()[0],A()[1])),'ProjectVectorOnToPlane':lambda:(lambda v,n:[v[i]-n[i]*sum(a*b for a,b in zip(v,n)) for i in range(3)])(w('V'),w('PlaneNormal')),
           'MakeRotator':lambda:[w('Roll'),w('Pitch'),w('Yaw')],'GetForwardVector':lambda:rm(w('InRot'))[0],'GetRightVector':lambda:rm(w('InRot'))[1],'TransformLocation':lambda:tl(w('T'),w('Location')),'InverseTransformLocation':lambda:itl(w('T'),w('Location')),
           'GetTransform':lambda:s.T(),'K2_GetActorLocation':lambda:list(s.loc) if not n['pins'].get('self',{}).get('L') else list(s.ch['loc']),'K2_GetActorRotation':lambda:list(s.rot),
           'FInterpTo':lambda:(lambda c,t,d,sp:t if sp<=0 else c+(t-c)*min(max(d*sp,0),1))(w('Current'),w('Target'),w('DeltaTime'),w('InterpSpeed')),
           'FInterpTo_Constant':lambda:(lambda c,t,d,sp:c+max(-sp*d,min(sp*d,t-c)))(w('Current'),w('Target'),w('DeltaTime'),w('InterpSpeed')),
           'NormalizeAxis':lambda:(w('Angle')+180)%360-180,'IsInputKeyDown':lambda:w('Key') in s.keys,'WasInputKeyJustPressed':lambda:w('Key') in s.keys and w('Key') not in s.prev,
           'GetPlayerController':lambda:'pc','GetPlayerCameraManager':lambda:'cam','GetCameraLocation':lambda:V(-500,0,300),'GetPlayerCharacter':lambda:'postac' if s.pawn=='postac' else None,'IsValid':lambda:w('Object') is not None,
           'IsMovingOnGround':lambda:True,'K2_GetComponentLocation':lambda:list(s.loc),'FindLookAtRotation':lambda:V(),
           'Round':lambda:float(round(A()))}
        if f in O: return O[f]()
        if f=='BreakVector': v=w('InVec');return v['XYZ'.index(pn)]
        if f=='BreakRotator': r=w('InRot');return r[['Roll','Pitch','Yaw'].index(pn)]
        if f=='BreakHitResult': h=w('Hit');return h.get(pn,False if pn.startswith('b') else 0.0)
        if f=='GetInputMouseDelta': return s.mouse[0 if pn=='DeltaX' else 1]
        raise Exception('brak '+f)
    def wykonaj(s,n):
        f=n['fn'];w=lambda k:s.we(n,k)
        if n['kl']=='K2Node_VariableSet': s.var[f]=w(f);return 'then'
        if n['kl']=='K2Node_IfThenElse': return 'then' if w('Condition') else 'else'
        if f=='K2_AddActorWorldOffset':
            d=w('DeltaLocation');h={}
            if w('bSweep') and s.loc[0]+205+d[0]>SCIANA and d[0]>0:
                t=max(0,(SCIANA-205-s.loc[0])/d[0]);d=[q*t for q in d];h=dict(bBlockingHit=True,Time=t,Normal=V(-1,0,0),bInitialOverlap=t==0)
            s.loc=[a+b for a,b in zip(s.loc,d)];n['out']['SweepHitResult']=h;return 'then'
        if f=='LineTraceSingle':
            a=w('Start');n['out']['OutHit']=dict(ImpactPoint=V(a[0],a[1],grunt(a[0],a[1])),Location=V(a[0],a[1],grunt(a[0],a[1])));n['out']['ReturnValue']=True;return 'then'
        if f in('SphereTraceSingle','CapsuleTraceSingle'):
            a,b=w('Start'),w('End')
            if b[2]<a[2]-10: g=grunt(b[0],b[1])+(w('HalfHeight') or w('Radius'));n['out']['OutHit']=dict(Location=V(b[0],b[1],g));n['out']['ReturnValue']=True
            else: n['out']['OutHit']={};n['out']['ReturnValue']=b[0]>SCIANA
            return 'then'
        if f=='K2_SetActorLocationAndRotation':
            if n['pins']['self']['L'] if 'self' in n['pins'] else False: s.ch['loc']=w('NewLocation')
            else: s.loc=w('NewLocation');s.rot=w('NewRotation')
            return 'then'
        if f=='SetActorHiddenInGame': s.ch['hid']=w('bNewHidden');return 'then'
        if f=='SetActorEnableCollision': s.ch['col']=w('bNewActorEnableCollision');return 'then'
        if f=='Possess': s.pawn='auto' if w('InPawn')=='auto' else 'postac';s.log.append('possess '+s.pawn);return 'then'
        if f=='SetVisibility': s.vis=w('bNewVisibility');return 'then'
        if f in('K2_SetRelativeRotation','K2_SetWorldRotation','SetControlRotation'):
            if 'self' in n['pins'] and n['pins']['self']['L']: s.var['rot_'+str(w('self'))]=w('NewRotation')
            return 'then'
        raise Exception('brak exec '+str(f))
    def zdarzenie(s,nm,dt=None):
        n=[q for q in s.N.values() if q['fn']==nm][0]
        if dt is not None: n['out']['DeltaSeconds']=dt
        pin=n['pins']['then'];k=0
        while pin['L']:
            k+=1;n=s.N[s.P[pin['L'][0][1]]['node']];wy=s.wykonaj(n);pin=n['pins'][wy]
        return k
