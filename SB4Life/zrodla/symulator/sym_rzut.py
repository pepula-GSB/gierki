# test grafu BP_Rzucanie poza Unrealem: postać, butelki na ziemi, kamera za plecami
import re,math,sys,random
sys.path.insert(0,'/home/claude/sym')
from sym import parsuj,dv
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def mul(a,k): return [x*k for x in a]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def ln(a): return math.sqrt(dot(a,a))
def nor(a,t=1e-4): l=ln(a);return mul(a,1/l) if l>t else [0,0,0]
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def fwd(yaw,pitch=0): y,p=math.radians(yaw),math.radians(pitch);return [math.cos(p)*math.cos(y),math.cos(p)*math.sin(y),math.sin(p)]
class Swiat:
    def __init__(s,graf):
        s.N,s.P=parsuj(graf);txt=open(graf).read()
        for b in re.findall(r'Begin Object Class=/Script/BlueprintGraph\.K2Node_DynamicCast Name="(\w+)"(.*?)End Object',txt,re.S): s.N[b[0]]['cel']=re.search(r"Engine\.(\w+)'",b[1])[1]
        s.var=dict(Kosc='RightHand',KoscPalec='RightHandMiddle1',KoscKciuk='RightHandThumb1',Trzymany=None,Cel=0.,Dl0=0.,Off0=[0,0,0],Celuj=False,Rzuca=False,CzasR=0.,CelujR=False,Anim='Rzut',Leci=None,PozPop=[0,0,0],VPop=[0,0,0],CzasLotu=0.,CzasOdl=0.,OdlWid=False,Traf=False,Uderza=False,**{'Odl_%d'%i:'odl:%d'%i for i in range(8)})
        s.npc={};s.odl={};s.WALL=1500.
        s.ignoruj=0;s.anim=[]
        s.gracz=dict(loc=[0,0,90],yaw=0.,vel=[0,0,0],ctrlyaw=False,orient=True,w_aucie=False)
        s.ramie=dict(TargetArmLength=400.,SocketOffset=[0,0,0]);s.kamyaw=0.;s.kampitch=-10.
        s.b={};s.keys=set();s.prev=set();s.napis=dict(vis=False,loc=None);s.log=[]
    def dodaj(s,nm,loc): s.b[nm]=dict(loc=list(loc),rot=[0,0,0],phys=True,coll='QueryAndPhysics',par=None,hid=False,vel=[0,0,0],tag=True)
    def kosc(s,k):
        R=fwd(s.gracz['yaw']);P=fwd(s.gracz['yaw']+90);g=s.gracz['loc']
        o={'RightHand':(5,22,-5),'RightHandMiddle1':(5,22,-15),'RightHandThumb1':(12,20,-8)}[k]     # ręka zwisa: palce w dół, kciuk do przodu
        return add(add(add(g,mul(R,o[0])),mul(P,o[1])),[0,0,o[2]])
    def kamera(s): return add(s.gracz['loc'],add(mul(fwd(s.kamyaw,s.kampitch),-s.ramie['TargetArmLength']),[0,0,60]))
    def val(s,pin):
        if pin['L']:
            src=s.P[pin['L'][0][1]];n=s.N[src['node']]
            if src['n'] in n['out']: return n['out'][src['n']]
            return s.pure(n,src['n'])
        return dv(pin['d'])
    def we(s,n,k): return s.val(n['pins'][k])
    def pure(s,n,pn):
        f=n['fn'];w=lambda k:s.we(n,k);A=lambda:w('A');B=lambda:w('B')
        if n['kl']=='K2Node_VariableGet':
            if 'self' in n['pins'] and n['pins']['self']['L']:
                o=w('self')
                if o=='ramie': return s.ramie[f]
                return {'CharacterMovement':'cmc','Mesh':'mesh','CapsuleComponent':'kapsula'}[f]
            if f=='Napis': return 'napis'
            return s.var[f]
        if n['kl']=='K2Node_DynamicCast':
            o=w('Object');ok={'SpringArmComponent':o=='ramie','PrimitiveComponent':isinstance(o,str) and o.startswith('root:'),'SkeletalMeshComponent':isinstance(o,str) and o[5:] in s.npc}[n['cel']]
            return ok if pn=='bSuccess' else (o if ok else None)
        O={'FMin':lambda:min(A(),B()),'IsValid':lambda:w('Object') not in (None,'',0.0),'GetPlayerController':lambda:'pc','GetPlayerCameraManager':lambda:'cam','GetPlayerCharacter':lambda:None if s.gracz['w_aucie'] else 'postac',
           'IsInputKeyDown':lambda:w('Key') in s.keys,'WasInputKeyJustPressed':lambda:w('Key') in s.keys and w('Key') not in s.prev,'BooleanAND':lambda:bool(A() and B()),'Not_PreBool':lambda:not A(),'SelectFloat':lambda:w('A') if w('bPickA') else w('B'),
           'FInterpTo':lambda:(lambda c,t,d,sp:c+(t-c)*min(max(d*sp,0),1))(w('Current'),w('Target'),w('DeltaTime'),w('InterpSpeed')),'Less_DoubleDouble':lambda:A()<B(),'Greater_DoubleDouble':lambda:A()>B(),'Add_DoubleDouble':lambda:A()+B(),'GetAnimInstance':lambda:'abp','Multiply_DoubleDouble':lambda:A()*B(),
           'GetComponentByClass':lambda:'ramie','Lerp':lambda:w('A')+(w('B')-w('A'))*w('Alpha'),'VLerp':lambda:add(w('A'),mul(sub(w('B'),w('A')),w('Alpha'))),
           'K2_GetRootComponent':lambda:'root:'+w('self'),'GetCameraRotation':lambda:[0,s.kampitch,s.kamyaw],'GetCameraLocation':lambda:s.kamera(),'GetForwardVector':lambda:fwd(w('InRot')[2],w('InRot')[1]),
           'Multiply_VectorFloat':lambda:mul(A(),B()),'Add_VectorVector':lambda:add(A(),B()),'Subtract_VectorVector':lambda:sub(A(),B()),'Normal':lambda:nor(A()),'Dot_VectorVector':lambda:dot(A(),B()),
           'SelectVector':lambda:w('A') if w('bPickA') else w('B'),'MakeVector':lambda:[w('X'),w('Y'),w('Z')],
           'K2_GetActorLocation':lambda:list(s.gracz['loc']) if w('self')=='postac' else (list(s.npc[w('self')]['loc']) if w('self') in s.npc else list(s.b[w('self')]['loc'])),'GetActorForwardVector':lambda:fwd(s.gracz['yaw']),'GetActorRightVector':lambda:fwd(s.gracz['yaw']+90),'VSize':lambda:ln(A()),'VSizeXY':lambda:math.hypot(A()[0],A()[1]),'Vector_Normal2D':lambda:nor([A()[0],A()[1],0]),'RandomUnitVector':lambda:nor([random.uniform(-1,1) for _ in range(3)]),
           'RandomRotator':lambda:[random.uniform(0,360) for _ in range(3)],'BooleanOR':lambda:bool(A() or B()),'Abs':lambda:abs(A()),'EqualEqual_ObjectObject':lambda:A()==B() and A() is not None,'Cross_VectorVector':lambda:cross(A(),B()),
           'MakeRotFromX':lambda:[0,math.degrees(math.asin(max(-1,min(1,nor(w('X'))[2])))),math.degrees(math.atan2(w('X')[1],w('X')[0]))],'MakeRotator':lambda:[w('Roll'),w('Pitch'),w('Yaw')],'Subtract_DoubleDouble':lambda:A()-B(),
           'GreaterGreater_VectorRotator':lambda:(lambda v,y:[v[0]*math.cos(y)-v[1]*math.sin(y),v[0]*math.sin(y)+v[1]*math.cos(y),v[2]])(A(),math.radians(B()[2])),'GetPlayLength':lambda:{'WP':2.6,'WB':2.8}[w('self')[:2]],
           'ClampVectorSize':lambda:(lambda v,l:mul(v,min(1,w('Max')/l)) if l>0 else v)(A(),ln(A())),'GetVelocity':lambda:s.gracz['vel'] if w('self')=='postac' else list(s.b[w('self')]['vel']),'GetScaledCapsuleHalfHeight':lambda:90.,
           'IsMovingOnGround':lambda:True,'FindLookAtRotation':lambda:[0,0,0],'GetSocketLocation':lambda:s.kosc(w('InSocketName')) if w('self')=='mesh' else s.npc[w('self')[5:]]['kosci'][w('InSocketName')[:2]],
           'MakeRotFromZX':lambda:('obr',w('Z'),w('X'))}
        if f in O: return O[f]()
        if f=='BreakHitResult': return w('Hit').get(pn)
        if f=='BreakVector': return w('InVec')['XYZ'.index(pn)]
        if f=='BreakRotator': return w('InRot')[['Roll','Pitch','Yaw'].index(pn)]
        if f=='GetComponentBounds':
            c=w('Component')
            if c is None: return [1e9,1e9,1e9] if pn!='SphereRadius' else 0.
            q=s.npc[c[5:]]
            return {'Origin':add(q['loc'],[0,0,90]),'BoxExtent':[25,25,90],'SphereRadius':95.}[pn]
        if f=='FindNearestActor':
            L=w('ActorsToCheck');o=w('Origin')
            if not L: return None if pn=='ReturnValue' else 0.
            d,b=min((ln(sub((s.b.get(q) or s.npc[q])['loc'],o)),q) for q in L);return b if pn=='ReturnValue' else d
        raise Exception('brak '+str(f))
    def wykonaj(s,n):
        f=n['fn'];w=lambda k:s.we(n,k)
        if n['kl']=='K2Node_VariableSet':
            if 'self' in n['pins'] and n['pins']['self']['L']:
                o=w('self');v=w(f)
                if o=='ramie': s.ramie[f]=v
                elif f=='bUseControllerRotationYaw': s.gracz['ctrlyaw']=v
                elif f=='bOrientRotationToMovement': s.gracz['orient']=v
                else: raise Exception(f)
            else: s.var[f]=w(f)
            return 'then'
        if n['kl']=='K2Node_IfThenElse': return 'then' if w('Condition') else 'else'
        o=w('self') if 'self' in n['pins'] and n['pins']['self']['L'] else None
        if isinstance(o,str) and o.startswith('odl:'):
            q=s.odl.setdefault(o,dict(vis=False,phys=False,coll='NoCollision',loc=[0,0,0],vel=[0,0,0]))
            k={'SetVisibility':'vis','SetSimulatePhysics':'phys','SetCollisionEnabled':'coll','K2_SetWorldLocationAndRotation':'loc','SetPhysicsLinearVelocity':'vel'}[f];q[k]=w({'vis':'bNewVisibility','phys':'bSimulate','coll':'NewType','loc':'NewLocation','vel':'NewVel'}[k]);return 'then'
        if isinstance(o,str) and o.startswith('root:') and o[5:] in s.npc:
            q=s.npc[o[5:]]
            if f=='SetCollisionProfileName': q['profil']=w('InCollisionProfileName')
            elif f=='SetSimulatePhysics': q['ragdoll']=w('bSimulate')
            elif f=='SetAllPhysicsLinearVelocity': q['v']=w('NewVel')
            elif f=='PlayAnimation': q['anim']=(w('NewAnimToPlay'),w('bLooping'))
            elif f=='AddTorqueInDegrees': q['moment']=(w('Torque'),w('BoneName'))
            s.log.append('%s: %s'%(o[5:],f));return 'then'
        if f=='K2_DestroyActor': s.log.append('rozbita %s w %s'%(o,[round(x) for x in s.b[o]['loc']]));del s.b[o];return 'then'
        if f=='SetVisibility': s.napis['vis']=w('bNewVisibility');return 'then'
        if f=='K2_SetWorldLocationAndRotation': s.napis['loc']=w('NewLocation');return 'then'
        if f=='SetActorHiddenInGame': s.b[w('self')]['hid']=w('bNewHidden');return 'then'
        b=lambda:s.b[w('self')[5:]]
        if f=='SetSimulatePhysics': b()['phys']=w('bSimulate');return 'then'
        if f=='SetCollisionEnabled': b()['coll']=w('NewType');return 'then'
        if f=='SetPhysicsLinearVelocity': b()['vel']=w('NewVel');s.log.append('rzut v=%s'%[round(q) for q in w('NewVel')]);return 'then'
        if f=='SetPhysicsAngularVelocityInDegrees': return 'then'
        if f=='SetIgnoreMoveInput': s.ignoruj+=1;return 'then'
        if f=='ResetIgnoreMoveInput': s.ignoruj=0;return 'then'
        if f=='StopMovementImmediately': s.gracz['vel']=[0,0,0];return 'then'
        if f=='PlaySlotAnimationAsDynamicMontage': s.anim.append((round(s.t,2),w('Asset'),w('SlotNodeName')));return 'then'
        if f=='K2_DetachFromActor': s.b[w('self')]['par']=None;return 'then'
        if f=='K2_SetActorLocationAndRotation' and w('self') in s.npc: q=s.npc[w('self')];q['loc']=w('NewLocation');q['rot']=w('NewRotation');return 'then'
        if f=='K2_SetActorLocationAndRotation':
            q=s.b[w('self')];q['loc']=w('NewLocation');r=w('NewRotation');q['osZ']=r[1];return 'then'
        if f=='K2_AttachToComponent':
            q=s.b[w('self')];q['par']=w('SocketName');q['odH']=sub(q['loc'],s.kosc(q['par']));n['out']['ReturnValue']=True;return 'then'
        if f=='GetAllActorsWithTag': n['out']['OutActors']=[k for k,q in s.b.items() if q['tag']] if w('Tag')=='SB4Life_Przedmiot' else list(s.npc);return 'then'
        if f=='LineTraceSingle':
            a,e=w('Start'),w('End')        # ziemia z=0
            tw=(s.WALL-a[0])/(e[0]-a[0]) if (a[0]-s.WALL)*(e[0]-s.WALL)<0 else 9;tg=a[2]/(a[2]-e[2]) if e[2]<0<=a[2] else 9
            if tw<tg: n['out']['OutHit']=dict(ImpactPoint=add(a,mul(sub(e,a),tw)));n['out']['ReturnValue']=True
            elif e[2]<0: t=a[2]/(a[2]-e[2]);n['out']['OutHit']=dict(ImpactPoint=add(a,mul(sub(e,a),t)));n['out']['ReturnValue']=True
            else: n['out']['OutHit']=dict(ImpactPoint=[0,0,0]);n['out']['ReturnValue']=False
            s.cel=n['out']['OutHit']['ImpactPoint'] if n['out']['ReturnValue'] else e;return 'then'
        if f=='SuggestProjectileVelocity_CustomArc':
            p0,p1=w('StartPos'),w('EndPos');a=w('ArcParam');d=sub(p1,p0);dh=math.hypot(d[0],d[1]);g=980.
            # jak w UE: kierunek między pionem a prostą do celu
            ang=math.atan2(d[2],dh);th=math.pi/2*(1-a)+ang*a
            den=2*math.cos(th)**2*(dh*math.tan(th)-d[2])
            if den<=0: n['out']['ReturnValue']=False;n['out']['OutLaunchVelocity']=[0,0,0];return 'then'
            v=math.sqrt(g*dh*dh/den);h=nor([d[0],d[1],0]);n['out']['OutLaunchVelocity']=add(mul(h,v*math.cos(th)),[0,0,v*math.sin(th)]);n['out']['ReturnValue']=True;return 'then'
        raise Exception('brak exec '+str(f))
    def tick(s,dt):
        s.t=getattr(s,'t',0)+dt
        n=[q for q in s.N.values() if q['fn']=='ReceiveTick'][0];n['out']['DeltaSeconds']=dt;pin=n['pins']['then']
        while pin['L']:
            n=s.N[s.P[pin['L'][0][1]]['node']];pin=n['pins'][s.wykonaj(n)]
        if s.gracz['ctrlyaw']: s.gracz['yaw']=s.kamyaw
        for q in s.b.values():
            if q['par']: q['loc']=add(s.kosc(q['par']),q['odH'])
            elif q['phys']:
                q['vel'][2]-=980*dt;q['loc']=add(q['loc'],mul(q['vel'],dt))
                if q['loc'][2]<=8: q['loc'][2]=8;q['vel']=[0,0,0]
                if q['loc'][0]>s.WALL and q['loc'][0]-q['vel'][0]*dt<=s.WALL: q['vel'][0]*=-.3;q['loc'][0]=s.WALL-1
