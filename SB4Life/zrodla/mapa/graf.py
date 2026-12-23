# robi tekst węzłów Blueprintu BP_Brama do wklejenia w Event Graph
import uuid,random
random.seed(5);G=lambda:uuid.UUID(int=random.getrandbits(128)).hex.upper()
ST=lambda n:'PinType.PinCategory="struct",PinType.PinSubCategoryObject="/Script/CoreUObject.ScriptStruct\'/Script/CoreUObject.%s\'"'%n
TY={'exec':'PinType.PinCategory="exec"','bool':'PinType.PinCategory="bool"','d':'PinType.PinCategory="real",PinType.PinSubCategory="double"','f':'PinType.PinCategory="real",PinType.PinSubCategory="float"','V':ST('Vector'),'R':ST('Rotator'),'T':ST('Transform'),'i':'PinType.PinCategory="int"',
 'key':"PinType.PinCategory=\"struct\",PinType.PinSubCategoryObject=\"/Script/CoreUObject.ScriptStruct'/Script/InputCore.Key'\""}
def ob(c): return 'PinType.PinCategory="object",PinType.PinSubCategoryObject="/Script/CoreUObject.Class\'%s\'"'%c
N=[]
class W:
    def __init__(s,kl,props,x,y):
        s.kl=kl;s.pr=props;s.x=x;s.y=y;s.p={};s.n='%s_%d'%(kl,sum(w.kl==kl for w in N)+100);N.append(s)
    def pin(s,nm,ty,out=False,val=None):
        if nm not in s.p: s.p[nm]=dict(id=G(),ty=ty,out=out,val=val,l=[])
        return s,nm
def lacz(a,b):
    (x,p),(y,q)=a,b;x.p[p]['l'].append((y.n,y.p[q]['id']));y.p[q]['l'].append((x.n,x.p[p]['id']))
def fun(kl,nm,x,y,pure=True,wy=None,**we):
    w=W('K2Node_CallFunction',[*(['bIsPureFunc=True','bDefaultsToPureFunc=True'] if pure else []),'FunctionReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.%s\'",MemberName="%s")'%(kl,nm)],x,y)
    if not pure: w.pin('execute','exec');w.pin('then','exec',True)
    for k,(ty,v) in we.items():
        k={'self_':'self'}.get(k,k);w.pin(k,ty,False,None if isinstance(v,tuple) else v)
        if isinstance(v,tuple): lacz(v,(w,k))
    if wy: w.pin('ReturnValue',wy,True);return w,'ReturnValue'
    return w
def get(nm,ty,x,y): w=W('K2Node_VariableGet',['VariableReference=(MemberName="%s",bSelfContext=True)'%nm],x,y);return w.pin(nm,ty,True)
def ustaw(nm,ty,v,x,y):
    w=W('K2Node_VariableSet',['VariableReference=(MemberName="%s",bSelfContext=True)'%nm],x,y);w.pin('execute','exec');w.pin('then','exec',True);w.pin(nm,ty,False,None if isinstance(v,tuple) else v)
    if isinstance(v,tuple): lacz(v,(w,nm))
    return w
def jesli(c,x,y):
    w=W('K2Node_IfThenElse',[],x,y);w.pin('execute','exec');w.pin('Condition','bool');w.pin('then','exec',True);w.pin('else','exec',True);lacz(c,(w,'Condition'));return w
K,S='KismetMathLibrary','GameplayStatics'
m=lambda nm,wy,x,y,**we:fun(K,nm,x,y,True,wy,**we)
tick=W('K2Node_Event',['EventReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.Actor\'",MemberName="ReceiveTick")','bOverrideFunction=True'],0,0);tick.pin('then','exec',True);tick.pin('DeltaSeconds','f',True);dt=(tick,'DeltaSeconds')
# środek skrzydła, gracz, kamera
pawn=fun(S,'GetPlayerPawn',-1900,500,True,ob('/Script/Engine.Pawn'),PlayerIndex=('i','0'))
kam=fun(S,'GetPlayerCameraManager',-1900,900,True,ob('/Script/Engine.PlayerCameraManager'),PlayerIndex=('i','0'))
kon=fun(S,'GetPlayerController',300,700,True,ob('/Script/Engine.PlayerController'),PlayerIndex=('i','0'))
tr=fun('Actor','GetTransform',-1900,200,True,'T')
sr=m('TransformLocation','V',-1600,250,T=('T',tr),Location=('V',get('Srodek','V',-1900,350)))
pl=fun('Actor','K2_GetActorLocation',-1600,500,True,'V',self_=(ob('/Script/Engine.Actor'),pawn))
ro=m('Subtract_VectorVector','V',-1300,350,A=('V',sr),B=('V',pl))
od=m('VSizeXY','d',-1050,300,A=('V',ro))
blisko=m('Less_DoubleDouble','bool',-800,300,A=('d',od),B=('d',m('Add_DoubleDouble','d',-950,420,A=('d',get('Zasieg','d',-1250,420)),B=('d',m('SelectFloat','d',-1250,520,A=('d','0.000000'),B=('d','260.000000'),bPickA=('bool',fun('KismetSystemLibrary','IsValid',-1500,620,True,'bool',Object=(ob('/Script/CoreUObject.Object'),fun(S,'GetPlayerCharacter',-1750,620,True,ob('/Script/Engine.Character'),PlayerIndex=('i','0'))))))))))
przod=m('GetForwardVector','V',-1300,900,InRot=('R',fun('PlayerCameraManager','GetCameraRotation',-1600,900,True,'R',self_=(ob('/Script/Engine.PlayerCameraManager'),kam))))
dot=m('Dot_VectorVector','d',-800,700,A=('V',m('Vector_Normal2D','V',-1050,600,A=('V',ro))),B=('V',m('Vector_Normal2D','V',-1050,900,A=('V',przod))))
patrzy=m('BooleanOR','bool',-350,600,A=('bool',m('Greater_DoubleDouble','bool',-600,700,A=('d',dot),B=('d','0.600000'))),B=('bool',m('Less_DoubleDouble','bool',-600,500,A=('d',od),B=('d','100.000000'))))
moze=m('BooleanAND','bool',-150,350,A=('bool',blisko),B=('bool',patrzy))
nap=get('Napis',ob('/Script/Engine.TextRenderComponent'),100,300);Sc=ob('/Script/Engine.SceneComponent')
wid=fun('SceneComponent','SetVisibility',300,0,False,self_=(Sc,nap),bNewVisibility=('bool',moze))
b1=jesli(moze,650,0)
gdz=fun('SceneComponent','K2_GetComponentLocation',300,350,True,'V',self_=(Sc,nap))
kl=fun('PlayerCameraManager','GetCameraLocation',300,500,True,'V',self_=(ob('/Script/Engine.PlayerCameraManager'),kam))
obr=fun('SceneComponent','K2_SetWorldRotation',950,-100,False,self_=(Sc,nap),NewRotation=('R',m('FindLookAtRotation','R',650,350,Start=('V',gdz),Target=('V',kl))))
e=fun('PlayerController','IsInputKeyDown',650,700,True,'bool',self_=(ob('/Script/Engine.PlayerController'),kon),Key=('key','E'))
t1=ustaw('Trzyma','d',m('SelectFloat','d',1150,450,A=('d',m('Add_DoubleDouble','d',900,500,A=('d',get('Trzyma','d',700,500)),B=('d',dt))),B=('d','0.000000'),bPickA=('bool',e)),1400,-100)
t0=ustaw('Trzyma','d','0.000000',1400,250)
b2=jesli(m('Greater_DoubleDouble','bool',1600,150,A=('d',get('Trzyma','d',1450,120)),B=('d','0.350000')),1750,-100)
ot=ustaw('Otwarta','bool',m('Not_PreBool','bool',1900,100,A=('bool',get('Otwarta','bool',1750,150))),2050,-200)
t2=ustaw('Trzyma','d','-1000.000000',2350,-200)
cel=m('SelectFloat','d',2350,400,A=('d','1.000000'),B=('d','0.000000'),bPickA=('bool',get('Otwarta','bool',2150,450)))
al=ustaw('Alfa','d',m('FInterpTo_Constant','d',2550,250,Current=('d',get('Alfa','d',2350,250)),Target=('d',cel),DeltaTime=('d',dt),InterpSpeed=('d','0.800000')),2800,0)
A=get('Alfa','d',2700,450)
ruch=fun('SceneComponent','K2_SetRelativeLocationAndRotation',3350,0,False,self_=(Sc,get('Skrzydlo',ob('/Script/Engine.StaticMeshComponent'),3100,150)),NewLocation=('V',m('VLerp','V',3000,300,A=('V','0, 0, 0'),B=('V',get('LocB','V',2750,350)),Alpha=('f',A))),NewRotation=('R',m('RLerp','R',3000,550,A=('R','0, 0, 0'),B=('R',get('RotB','R',2750,600)),Alpha=('f',A),bShortestPath=('bool','false'))))
for a,b in (((tick,'then'),wid),((wid,'then'),b1),((b1,'then'),obr),((b1,'else'),t0),((obr,'then'),t1),((t1,'then'),b2),((b2,'then'),ot),((b2,'else'),al),((ot,'then'),t2),((t2,'then'),al),((t0,'then'),al),((al,'then'),ruch)): lacz(a,(b,'execute'))
def zapisz(plik):
    o=[]
    for w in N:
        o.append('Begin Object Class=/Script/BlueprintGraph.%s Name="%s"'%(w.kl,w.n));o+=['   '+p for p in w.pr];o+=['   NodePosX=%d'%w.x,'   NodePosY=%d'%w.y,'   NodeGuid=%s'%G()]
        for nm,p in w.p.items():
            L=''.join('%s %s,'%l for l in p['l']);o.append('   CustomProperties Pin (PinId=%s,PinName="%s",%s%s%s%s,PersistentGuid=00000000000000000000000000000000,)'%(p['id'],nm,'Direction="EGPD_Output",' if p['out'] else '',TY.get(p['ty'],p['ty']),(',DefaultObject="%s"'%p['val'][1:] if str(p['val']).startswith('@') else ',DefaultValue="%s"'%p['val']) if p['val'] is not None else '',',LinkedTo=(%s)'%L if L else ''))
        o.append('End Object')
    open('out/'+plik,'w').write('\n'.join(o)+'\n')
    # kontrola: każde połączenie w obie strony, wejścia danych mają jedno źródło
    ID={p['id']:(w.n,nm,p) for w in N for nm,p in w.p.items()}
    for w in N:
        for nm,p in w.p.items():
            for n,i in p['l']:
                assert ID[i][0]==n and (w.n,p['id']) in ID[i][2]['l'] and ID[i][2]['out']!=p['out'],(w.n,nm)
            if not p['out'] and p['ty']!='exec': assert len(p['l'])==(0 if p['val'] is not None else 1),(w.n,nm,p)
    print(plik,'węzłów',len(N),'znaków',len('\n'.join(o)))
zapisz('BP_Brama_graf.txt')
# --- bieganie: na Shift 500 cm/s, bez niego spokojny chód 200 cm/s; działa na każdą postać gracza
N.clear()
tick=W('K2Node_Event',['EventReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.Actor\'",MemberName="ReceiveTick")','bOverrideFunction=True'],0,0);tick.pin('then','exec',True);tick.pin('DeltaSeconds','f',True)
PO=ob('/Script/Engine.Character');RU=ob('/Script/Engine.CharacterMovementComponent')
post=fun(S,'GetPlayerCharacter',0,300,True,PO,PlayerIndex=('i','0'));kon=fun(S,'GetPlayerController',0,500,True,ob('/Script/Engine.PlayerController'),PlayerIndex=('i','0'))
jest=fun('KismetSystemLibrary','IsValid',250,200,True,'bool',Object=(ob('/Script/CoreUObject.Object'),post))
b=jesli(jest,450,0)
def czlonek(kl,nm,x,y,typ,zr_):
    w=W('K2Node_VariableGet',['VariableReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.%s\'",MemberName="%s")'%(kl,nm),'SelfContextInfo=NotSelfContext'],x,y);w.pin('self',ob('/Script/Engine.'+kl));lacz(zr_,(w,'self'));return w.pin(nm,typ,True)
cmc=czlonek('Character','CharacterMovement',300,350,RU,post);teraz=czlonek('CharacterMovementComponent','MaxWalkSpeed',550,350,'f',cmc)
sh=fun('PlayerController','IsInputKeyDown',300,550,True,'bool',self_=(ob('/Script/Engine.PlayerController'),kon),Key=('key','LeftShift'))
ile=m('FInterpTo_Constant','d',950,300,Current=('d',teraz),Target=('d',m('SelectFloat','d',650,500,A=('d','500.000000'),B=('d','200.000000'),bPickA=('bool',sh))),DeltaTime=('d',(tick,'DeltaSeconds')),InterpSpeed=('d','900.000000'))
u=W('K2Node_VariableSet',['VariableReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.CharacterMovementComponent\'",MemberName="MaxWalkSpeed")','SelfContextInfo=NotSelfContext'],1250,0)
u.pin('execute','exec');u.pin('then','exec',True);u.pin('MaxWalkSpeed','f');u.pin('self',RU);lacz(ile,(u,'MaxWalkSpeed'));lacz(cmc,(u,'self'))
lacz((tick,'then'),(b,'execute'));lacz((b,'then'),(u,'execute'));zapisz('BP_Bieganie_graf.txt')
# --- HUD: minimapa, tabliczka z nazwą miejsca, paski i kasa (układ liczony dla 1080 px wysokości, skala K_ = wysokość/1080)
import json
N.clear();TY['s']='PinType.PinCategory="string"';TY['n']='PinType.PinCategory="name"';TY['LC']=ST('LinearColor');TY['V2']=ST('Vector2D');TY['bm']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.EBlendMode\'"'
TX=ob('/Script/Engine.Texture');AR=ob('/Script/Engine.Actor')+',PinType.ContainerType=Array';MAP=504.
T_=lambda n:'@/Game/SB4Life/UI/HUD/%s.%s'%(n,n)
ev=W('K2Node_Event',['EventReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.HUD\'",MemberName="ReceiveDrawHUD")','bOverrideFunction=True'],0,0);ev.pin('then','exec',True);ev.pin('SizeX','i',True);ev.pin('SizeY','i',True)
g_=[0]
def mm(nm,wy='d',**w_): g_[0]+=1;return m(nm,wy,-400-(g_[0]//9)*220,300+(g_[0]%9)*150,**w_)
def mul(a,b): return mm('Multiply_DoubleDouble',A=('d',a),B=('d',b))
def dod(a,b): return mm('Add_DoubleDouble',A=('d',a),B=('d',b))
sy=mm('Conv_IntToDouble',InInt=('i',(ev,'SizeY')));sx=mm('Conv_IntToDouble',InInt=('i',(ev,'SizeX')));K_=mul(sy,'%.8f'%(1/1080))
px=lambda v:mul(K_,'%.4f'%v)
X0=px(40);dol=lambda v:mul(K_,'%.4f'%v)          # y liczone od góry ekranu 1080
kr=[(ev,'then')];col=[0]
def krok(w):
    col[0]+=1;w.x=300+col[0]*420;w.y=0;lacz(kr[0],(w,'execute'));kr[0]=(w,'then');return w
def tex(n,x,y,w_,h_,u=('0.0','0.0','1.0','1.0'),tint='(R=1.000000,G=1.000000,B=1.000000,A=1.000000)',rot='0.0'):
    return krok(fun('HUD','DrawTexture',0,0,False,Texture=(TX,n if isinstance(n,tuple) else T_(n)),ScreenX=('f',x),ScreenY=('f',y),ScreenW=('f',w_),ScreenH=('f',h_),TextureU=('f',u[0]),TextureV=('f',u[1]),TextureUWidth=('f',u[2]),TextureVHeight=('f',u[3]),TintColor=('LC',tint),BlendMode=('bm','BLEND_Translucent'),Scale=('f','1.0'),bScalePosition=('bool','false'),Rotation=('f',rot),RotPivot=('V2','(X=0.500000,Y=0.500000)')))
def rect(c,x,y,w_,h_): return krok(fun('HUD','DrawRect',0,0,False,RectColor=('LC',c),ScreenX=('f',x),ScreenY=('f',y),ScreenW=('f',w_),ScreenH=('f',h_)))
pawn=fun(S,'GetPlayerPawn',-1700,200,True,ob('/Script/Engine.Pawn'),PlayerIndex=('i','0'))
b=jesli(fun('KismetSystemLibrary','IsValid',-1400,100,True,'bool',Object=(ob('/Script/CoreUObject.Object'),pawn)),300,0);lacz(kr[0],(b,'execute'));kr[0]=(b,'then')
loc=fun('Actor','K2_GetActorLocation',-1400,300,True,'V',self_=(ob('/Script/Engine.Actor'),pawn));rot=fun('Actor','K2_GetActorRotation',-1400,450,True,'R',self_=(ob('/Script/Engine.Actor'),pawn))
def rozbij(v,nm='BreakVector',pn='InVec',wy=('X','Y','Z'),ty='V'):
    w=fun(K,nm,-1100,300,True,None,**{pn:(ty,v)});return [w.pin(q,'f' if ty=='R' else 'd',True) for q in wy]
lx,ly,_=rozbij(loc);_,_,yaw=rozbij(rot,'BreakRotator','InRot',('Roll','Pitch','Yaw'),'R')
tex('T_HUD_panel',X0,dol(784),px(300),px(256))
uw,uh=90/MAP,90*196/280/MAP
kam=fun(S,'GetPlayerCameraManager',-1700,600,True,ob('/Script/Engine.PlayerCameraManager'),PlayerIndex=('i','0'))
_,_,ky=rozbij(fun('PlayerCameraManager','GetCameraRotation',-1400,600,True,'R',self_=(ob('/Script/Engine.PlayerCameraManager'),kam)),'BreakRotator','InRot',('Roll','Pitch','Yaw'),'R')
TY['MPC']=ob('/Script/Engine.MaterialParameterCollection');sin_,cos_=mm('DegSin',A=('d',ky)),mm('DegCos',A=('d',ky));LCm=lambda r,g_,b_,a_:fun(K,'MakeColor',-700,-400-200*len(N)%600,True,'LC',R=('f',r),G=('f',g_),B=('f',b_),A=('f',a_))
def param(n,v): return krok(fun('KismetMaterialLibrary','SetVectorParameterValue',0,0,False,Collection=('MPC',T_('MPC_HUD')),ParameterName=('n',n),ParameterValue=('LC',v)))
# góra mapki = kierunek kamery: u = u0 - x*sin*uw - y*cos*uh, v = v0 + x*cos*uw - y*sin*uh
param('Srodek',LCm(dod(mul(lx,'%.10f'%(.01/MAP)),'0.5'),dod(mul(ly,'%.10f'%(.01/MAP)),'0.5'),'0.0','0.0'))
param('Obrot',LCm(mul(sin_,'%.8f'%-uw),mul(cos_,'%.8f'%-uh),mul(cos_,'%.8f'%uw),mul(sin_,'%.8f'%-uh)))
krok(fun('HUD','DrawMaterial',0,0,False,Material=(ob('/Script/Engine.MaterialInterface'),T_('M_HUD_mapa')),ScreenX=('f',px(50)),ScreenY=('f',dol(794)),ScreenW=('f',px(280)),ScreenH=('f',px(196)),MaterialU=('f','0.0'),MaterialV=('f','0.0'),MaterialUWidth=('f','1.0'),MaterialVHeight=('f','1.0'),Scale=('f','1.0'),bScalePosition=('bool','false'),Rotation=('f','0.0'),RotPivot=('V2','(X=0.000000,Y=0.000000)')))
tex('T_HUD_strzalka',px(40+150-20),dol(784+108-20),px(40),px(40),rot=mm('Subtract_DoubleDouble',A=('d',yaw),B=('d',ky)))
def pasek(y,ik,zm,c):
    tex(ik,px(54),dol(784+y-4),px(20),px(20),tint=c);rect('(R=0.045000,G=0.051000,B=0.061000,A=1.000000)',px(82),dol(784+y),px(244),px(12));rect(c,px(82),dol(784+y),mul(px(244),mm('FClamp',Value=('d',get(zm,'d',-900,900)),Min=('d','0.0'),Max=('d','1.0'))),px(12))
pasek(213,'T_HUD_serce','Zdrowie','(R=0.672000,G=0.048000,B=0.042000,A=1.000000)')
b2=jesli(mm('Greater_DoubleDouble','bool',A=('d',get('Promile','d',-900,1050)),B=('d','0.001')),0,0);col[0]+=1;b2.x=300+col[0]*420;lacz(kr[0],(b2,'execute'));kr[0]=(b2,'then')
pasek(234,'T_HUD_kieliszek','Promile','(R=0.840000,G=0.381000,B=0.025000,A=1.000000)');po=[kr[0],(b2,'else')]
# najbliższe miejsce z listy punktów (aktorzy ze znacznikiem); promień = skala X, numer tabliczki = skala Y
al=fun(S,'GetAllActorsWithTag',0,0,False,Tag=('n','SB4Life_Miejsce'));al.pin('OutActors',AR,True);col[0]+=1;al.x=300+col[0]*420;[lacz(q,(al,'execute')) for q in po];kr[0]=(al,'then')
nj=fun(S,'FindNearestActor',al.x,400,True,None,Origin=('V',loc),ActorsToCheck=(AR,(al,'OutActors')));nj.pin('Distance','f',True);nj.pin('ReturnValue',ob('/Script/Engine.Actor'),True);na=(nj,'ReturnValue')
b3=jesli(fun('KismetSystemLibrary','IsValid',al.x+300,300,True,'bool',Object=(ob('/Script/CoreUObject.Object'),na)),0,0);col[0]+=1;b3.x=300+col[0]*420;lacz(kr[0],(b3,'execute'))
sk=fun('Actor','GetActorScale3D',al.x+300,500,True,'V',self_=(ob('/Script/Engine.Actor'),na));pr,nr,_=rozbij(sk)
NM=len(json.load(open('/mnt/user-data/outputs/ue/HUD/hud_miejsca.json'))['n'])
b4=jesli(mm('Less_DoubleDouble','bool',A=('d',(nj,'Distance')),B=('d',mul(pr,'100.0'))),0,0);col[0]+=1;b4.x=300+col[0]*420;lacz((b3,'then'),(b4,'execute'));kr[0]=(b4,'then')
tex('T_HUD_miejsca',X0,dol(726),px(300),px(48),('0.0',mul(mm('Subtract_DoubleDouble',A=('d',nr),B=('d','1.0')),'%.8f'%(1/NM)),'1.0','%.8f'%(1/NM)))
# kasa w prawym górnym rogu
tek=fun('KismetStringLibrary','Concat_StrStr',al.x,900,True,'s',A=('s',fun('KismetStringLibrary','Conv_IntToString',al.x-300,900,True,'s',InInt=('i',get('Kasa','i',al.x-500,900)))),B=('s',' zł'))
FO='@/Engine/EngineFonts/Roboto.Roboto';FT=ob('/Script/Engine.Font');SK=mul(K_,'1.75')
gt=fun('HUD','GetTextSize',0,0,False,Text=('s',tek),Font=(FT,FO),Scale=('f',SK));gt.pin('OutWidth','f',True);gt.pin('OutHeight','f',True);col[0]+=1;gt.x=300+col[0]*420;[lacz(q,(gt,'execute')) for q in (kr[0],(b4,'else'),(b3,'else'))];kr[0]=(gt,'then')
lewo=mm('Subtract_DoubleDouble',A=('d',mm('Subtract_DoubleDouble',A=('d',sx),B=('d',px(62)))),B=('d',(gt,'OutWidth')))
tex('T_HUD_panel',mm('Subtract_DoubleDouble',A=('d',lewo),B=('d',px(22))),px(32),dod((gt,'OutWidth'),px(44)),dod((gt,'OutHeight'),px(16)))
krok(fun('HUD','DrawText',0,0,False,Text=('s',tek),TextColor=('LC','(R=0.920000,G=0.920000,B=0.870000,A=1.000000)'),ScreenX=('f',lewo),ScreenY=('f',px(40)),Font=(FT,FO),Scale=('f',SK),bScalePosition=('bool','false')))
# w aucie: nazwa modelu (znika po 5 s), tarcza, wskazówka i liczba km/h
# celownik na środku ekranu, gdy gracz celuje przedmiotem (prawy przycisk myszy; BP_Rzucanie obraca wtedy postać za kamerą)
chH=fun(S,'GetPlayerCharacter',-1700,1300,True,ob('/Script/Engine.Character'),PlayerIndex=('i','0'))
cy_=W('K2Node_VariableGet',['VariableReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.Pawn\'",MemberName="bUseControllerRotationYaw")','SelfContextInfo=NotSelfContext'],-1400,1350);cy_.pin('self',ob('/Script/Engine.Pawn'));lacz(chH,(cy_,'self'))
bc=jesli(mm('BooleanAND','bool',A=('bool',fun('KismetSystemLibrary','IsValid',-1400,1250,True,'bool',Object=(ob('/Script/CoreUObject.Object'),chH))),B=('bool',cy_.pin('bUseControllerRotationYaw','bool',True))),0,0);col[0]+=1;bc.x=300+col[0]*420;lacz(kr[0],(bc,'execute'));kr[0]=(bc,'then')
cx_,cy2=mul(sx,'0.5'),mul(sy,'0.5')
for c_,o_ in (('(R=0.000000,G=0.000000,B=0.000000,A=0.550000)',1.5),('(R=0.950000,G=0.950000,B=0.920000,A=0.950000)',0)):
    for dx,dy,w_,h_ in ((-15,-1.25,10,2.5),(5,-1.25,10,2.5),(-1.25,-15,2.5,10),(-1.25,5,2.5,10),(-1.5,-1.5,3,3)):
        rect(c_,mm('Add_DoubleDouble',A=('d',cx_),B=('d',px(dx-o_))),mm('Add_DoubleDouble',A=('d',cy2),B=('d',px(dy-o_))),px(w_+2*o_),px(h_+2*o_))
po_c=(bc,'else')
AUTO='"/Script/Engine.BlueprintGeneratedClass\'/Game/SB4Life/Auta/BP_Auto.BP_Auto_C\'"';AU='PinType.PinCategory="object",PinType.PinSubCategoryObject='+AUTO
rz=W('K2Node_DynamicCast',['TargetType='+AUTO],0,0);[rz.pin(a,'exec',b) for a,b in (('execute',False),('then',True),('CastFailed',True))];rz.pin('Object',ob('/Script/CoreUObject.Object'));rz.pin('AsBP Auto',AU,True);lacz(pawn,(rz,'Object'));krok(rz);lacz(po_c,(rz,'execute'))
def zauta(nm,ty): w=W('K2Node_VariableGet',['VariableReference=(MemberParent=%s,MemberName="%s")'%(AUTO,nm),'SelfContextInfo=NotSelfContext'],rz.x+100,300+len(N)%7*120);w.pin('self',AU);lacz((rz,'AsBP Auto'),(w,'self'));return w.pin(nm,ty,True)
km=mm('Abs',A=('d',mul(zauta('V','d'),'0.036')));prawo=lambda v:mm('Subtract_DoubleDouble',A=('d',sx),B=('d',px(v)))
tex('T_HUD_licznik',prawo(296),dol(784),px(256),px(256))
tex('T_HUD_wskazowka',prawo(296),dol(784),px(256),px(256),rot=dod(mul(mm('FMin',A=('d',km),B=('d','200.0')),'1.35'),'-135.0'))
li=fun('KismetStringLibrary','Conv_IntToString',rz.x,900,True,'s',InInt=('i',mm('Round','i',A=('d',km))));SL=mul(K_,'1.9')
gl=krok(fun('HUD','GetTextSize',0,0,False,Text=('s',li),Font=(FT,FO),Scale=('f',SL)));gl.pin('OutWidth','f',True);gl.pin('OutHeight','f',True)
krok(fun('HUD','DrawText',0,0,False,Text=('s',li),TextColor=('LC','(R=0.920000,G=0.920000,B=0.870000,A=1.000000)'),ScreenX=('f',mm('Subtract_DoubleDouble',A=('d',prawo(168)),B=('d',mul((gl,'OutWidth'),'0.5')))),ScreenY=('f',dol(966)),Font=(FT,FO),Scale=('f',SL),bScalePosition=('bool','false')))
od_=zauta('OdWejscia','d');zan=lambda v:mm('FClamp',Value=('d',v),Min=('d','0.0'),Max=('d','1.0'))
wid_=mul(zan(mul(od_,'3.0')),zan(mul(mm('Subtract_DoubleDouble',A=('d','5.0'),B=('d',od_)),'1.4')))
tex(zauta('Obraz',ob('/Script/Engine.Texture2D')),prawo(552),dol(640),px(512),px(128),tint=LCm('1.0','1.0','1.0',wid_))
HUDN=list(N);zapisz('BP_HUD_graf.txt')

# --- wspinanie: Spacja przy płocie (45–235 cm). Tor ruchu jak w wsp/plot.py; HH = połowa wysokości postaci
N.clear();T1,T2=.75,.95
TY['tr']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.ETraceTypeQuery\'"';TY['dd']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.EDrawDebugTrace\'"'
TY['mv']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.EMovementMode\'"';TY['am']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.EAnimationMode\'"';TY['HR']='PinType.PinCategory="struct",PinType.PinSubCategoryObject="/Script/CoreUObject.ScriptStruct\'/Script/Engine.HitResult\'"'
tick=W('K2Node_Event',['EventReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.Actor\'",MemberName="ReceiveTick")','bOverrideFunction=True'],0,0);tick.pin('then','exec',True);tick.pin('DeltaSeconds','f',True)
g_[0]=0
def mm(nm,wy='d',**w_): g_[0]+=1;return m(nm,wy,-400-(g_[0]//9)*220,900+(g_[0]%9)*150,**w_)
mul=lambda a,b:mm('Multiply_DoubleDouble',A=('d',a),B=('d',b));dod=lambda a,b:mm('Add_DoubleDouble',A=('d',a),B=('d',b));ode=lambda a,b:mm('Subtract_DoubleDouble',A=('d',a),B=('d',b));wie=lambda a,b:mm('Greater_DoubleDouble','bool',A=('d',a),B=('d',b));mni=lambda a,b:mm('Less_DoubleDouble','bool',A=('d',a),B=('d',b));oraz=lambda a,b:mm('BooleanAND','bool',A=('bool',a),B=('bool',b));nie=lambda a:mm('Not_PreBool','bool',A=('bool',a))
wek=lambda x,y,z:mm('MakeVector','V',X=('d',x),Y=('d',y),Z=('d',z));vdod=lambda a,b:mm('Add_VectorVector','V',A=('V',a),B=('V',b));vmul=lambda a,k:mm('Multiply_VectorFloat','V',A=('V',a),B=('d',k))
def skl(v): w=mm('BreakVector',None,InVec=('V',v));return [w.pin(q,'d',True) for q in 'XYZ']
rama=lambda v,n='0.0':mm('FClamp',Value=('d',v),Min=('d','0.0'),Max=('d','1.0'))
Sc,CH,CM,SM=[ob('/Script/Engine.'+q) for q in ('SceneComponent','Character','CharacterMovementComponent','SkeletalMeshComponent')];AC=ob('/Script/Engine.Actor');SEQ=ob('/Script/Engine.AnimSequenceBase');n_=[0]
def kr_(w,z,nm='then'): n_[0]+=1;w.x=300+n_[0]*380;w.y=0;lacz((z,nm),(w,'execute'));return w
gg=lambda n,t:get(n,t,-800,-300-60*len(N)%900)
ch=fun(S,'GetPlayerCharacter',-1900,300,True,CH,PlayerIndex=('i','0'));kon=fun(S,'GetPlayerController',-1900,500,True,ob('/Script/Engine.PlayerController'),PlayerIndex=('i','0'))
ru=czlonek('Character','CharacterMovement',-1600,350,CM,ch);sia=czlonek('Character','Mesh',-1600,450,SM,ch);kap=czlonek('Character','CapsuleComponent',-1600,550,ob('/Script/Engine.CapsuleComponent'),ch)
hh=fun('CapsuleComponent','GetScaledCapsuleHalfHeight',-1300,550,True,'f',self_=(ob('/Script/Engine.CapsuleComponent'),kap))
loc=fun('Actor','K2_GetActorLocation',-1600,200,True,'V',self_=(AC,ch));lx,ly,lz=skl(loc);stopy=ode(lz,hh);prz=fun('Actor','GetActorForwardVector',-1600,100,True,'V',self_=(AC,ch))
ok=kr_(jesli(fun('KismetSystemLibrary','IsValid',-1300,100,True,'bool',Object=(ob('/Script/CoreUObject.Object'),ch)),0,0),tick)
tw=kr_(jesli(gg('Trwa','bool'),0,0),ok)
# w trakcie: czas -> miejsce
cz=kr_(ustaw('Czas','d',dod(gg('Czas','d'),(tick,'DeltaSeconds')),0,0),tw)
C=gg('Czas','d');p1=rama(mul(C,'%.8f'%(1/T1)));p2=rama(mul(ode(C,'%.6f'%T1),'%.8f'%(1/T2)))
wzd=dod(dod('-42.0',mul(p1,'12.0')),mul(p2,'135.0'));par=mul(mul(p2,ode('1.0',p2)),'110.0')
_,_,gora=skl(gg('Punkt','V'));zt=ode(dod(dod(dod(gora,'-200.0'),mul(p1,'105.0')),par),mul(p2,'10.0'))
ziem=mm('Lerp',A=('d',gg('StartZ','d')),B=('d',gg('KoniecZ','d')),Alpha=('d',p2));zz=dod(mm('FMax',A=('d',zt),B=('d',ziem)),hh)
P=vdod(gg('Punkt','V'),vmul(gg('Kier','V'),wzd));ax,ay,_=skl(P)
mies=mm('VLerp','V',A=('V',gg('Start','V')),B=('V',wek(ax,ay,zz)),Alpha=('f',rama(mul(ode(C,gg('Czas0','d')),'5.5'))))
us=kr_(fun('Actor','K2_SetActorLocation',0,0,False,self_=(AC,ch),NewLocation=('V',mies),bSweep=('bool','false'),bTeleport=('bool','true')),cz)
kn=kr_(jesli(wie(gg('Czas','d'),'%.6f'%(T1+T2)),0,0),us)
e=kr_(ustaw('Trwa','bool','false',0,0),kn);e=kr_(fun('Actor','SetActorEnableCollision',0,0,False,self_=(AC,ch),bNewActorEnableCollision=('bool','true')),e)
e=kr_(fun('SkeletalMeshComponent','SetAnimationMode',0,0,False,self_=(SM,sia),InAnimationMode=('am','AnimationBlueprint'),bForceInitAnimScriptInstance=('bool','false')),e)
e=kr_(fun('CharacterMovementComponent','SetMovementMode',0,0,False,self_=(CM,ru),NewMovementMode=('mv','MOVE_Falling'),NewCustomMode=('PinType.PinCategory="byte"','0')),e)
e=kr_(fun('Character','LaunchCharacter',0,0,False,self_=(CH,ch),LaunchVelocity=('V',vmul(gg('Kier','V'),'130.0')),bXYOverride=('bool','true'),bZOverride=('bool','false')),e)
# poza wspinaniem: pamiętaj poziom ziemi, czekaj na Spację
zi=kr_(jesli(fun('NavMovementComponent','IsMovingOnGround',0,600,True,'bool',self_=(ob('/Script/Engine.NavMovementComponent'),ru)),0,0),tw,'else')
zs=kr_(ustaw('ZiemiaZ','d',stopy,0,0),zi)
sp=jesli(fun('PlayerController','WasInputKeyJustPressed',0,700,True,'bool',self_=(ob('/Script/Engine.PlayerController'),kon),Key=('key','SpaceBar')),0,0);kr_(sp,zs);lacz((zi,'else'),(sp,'execute'))
def slad(kap_,a,b,r,h=None):
    we=dict(Start=('V',a),End=('V',b),Radius=('f',r));we.update(HalfHeight=('f',h)) if h else None
    w=fun('KismetSystemLibrary','CapsuleTraceSingle' if h else 'SphereTraceSingle',0,0,False,**we,TraceChannel=('tr','TraceTypeQuery1'),bTraceComplex=('bool','false'),DrawDebugType=('dd','None'),bIgnoreSelf=('bool','true'));w.pin('OutHit','HR',True);w.pin('ReturnValue','bool',True);kr_(w,*kap_)
    k=fun(S,'BreakHitResult',w.x,350,True,None,Hit=('HR',(w,'OutHit')));return w,(w,'ReturnValue'),k.pin('bInitialOverlap','bool',True),k.pin('Location','V',True),k.pin('ImpactPoint','V',True)
A_,ah,ai,_,ap=slad((sp,'then'),loc,vdod(loc,vmul(prz,'95.0')),'15.0','55.0');b1=kr_(jesli(oraz(ah,nie(ai)),0,0),A_)
odl=mm('Dot_VectorVector',A=('V',mm('Subtract_VectorVector','V',A=('V',ap),B=('V',loc))),B=('V',prz))
su=kr_(ustaw('Kier','V',prz,0,0),b1);su=kr_(ustaw('Start','V',vdod(loc,vmul(prz,odl)),0,0),su)      # na chwilę: punkt styku z płotem
kx,ky_,_=skl(vdod(gg('Start','V'),vmul(gg('Kier','V'),'6.0')));px_=lambda o:skl(vdod(gg('Start','V'),vmul(gg('Kier','V'),o)))
B_,bh,bi,_,bp=slad((su,'then'),wek(kx,ky_,dod(stopy,'255.0')),wek(kx,ky_,dod(stopy,'40.0')),'14.0');_,_,bz=skl(bp);sx_,sy_,_=skl(gg('Start','V'))
b2=kr_(jesli(oraz(oraz(bh,nie(bi)),oraz(mni(ode(bz,gg('ZiemiaZ','d')),'235.0'),wie(ode(bz,stopy),'45.0'))),0,0),B_)
su=kr_(ustaw('Punkt','V',wek(sx_,sy_,bz),0,0),b2);_,_,G_=skl(gg('Punkt','V'));ex,ey,_=px_('105.0')
C_,cht,_,_,_=slad((su,'then'),wek(lx,ly,dod(G_,'60.0')),wek(ex,ey,dod(G_,'60.0')),'25.0','45.0');b3=kr_(jesli(nie(cht),0,0),C_)
D_,dh,di,dl,_=slad((b3,'then'),wek(ex,ey,dod(G_,'100.0')),wek(ex,ey,ode(gg('ZiemiaZ','d'),'300.0')),'34.0','80.0');_,_,dz=skl(dl);kz=ode(dz,'80.0')
b4=kr_(jesli(oraz(oraz(dh,nie(di)),mni(kz,ode(G_,'35.0'))),0,0),D_)
su=kr_(ustaw('KoniecZ','d',kz,0,0),b4);su=kr_(ustaw('StartZ','d',stopy,0,0),su);su=kr_(ustaw('Start','V',loc,0,0),su)
cz0=mul(rama(mul(ode('200.0',ode(G_,stopy)),'%.8f'%(1/105))),'%.6f'%T1);su=kr_(ustaw('Czas0','d',cz0,0,0),su);su=kr_(ustaw('Czas','d',gg('Czas0','d'),0,0),su);su=kr_(ustaw('Trwa','bool','true',0,0),su)
su=kr_(fun('CharacterMovementComponent','DisableMovement',0,0,False,self_=(CM,ru)),su);su=kr_(fun('Actor','SetActorEnableCollision',0,0,False,self_=(AC,ch),bNewActorEnableCollision=('bool','false')),su)
b5=kr_(jesli(gg('Slot','bool'),0,0),su)
kr_(fun('AnimInstance','PlaySlotAnimationAsDynamicMontage',0,0,False,self_=(ob('/Script/Engine.AnimInstance'),fun('SkeletalMeshComponent','GetAnimInstance',0,500,True,ob('/Script/Engine.AnimInstance'),self_=(SM,sia))),Asset=(SEQ,gg('Anim',SEQ)),SlotNodeName=('n','DefaultSlot'),BlendInTime=('f','0.15'),BlendOutTime=('f','0.2'),InPlayRate=('f','1.0'),LoopCount=('i','1'),BlendOutTriggerTime=('f','-1.0'),InTimeToStartMontageAt=('f',gg('Czas0','d'))),b5)
w=kr_(fun('SkeletalMeshComponent','PlayAnimation',0,400,False,self_=(SM,sia),NewAnimToPlay=(ob('/Script/Engine.AnimationAsset'),gg('Anim',SEQ)),bLooping=('bool','false')),b5,'else')
kr_(fun('SkeletalMeshComponent','SetPosition',0,400,False,self_=(SM,sia),InPos=('f',gg('Czas0','d')),bFireNotifies=('bool','false')),w)
zapisz('BP_Wspinanie_graf.txt')

# --- auto: F wsiada i wysiada, WSAD lub strzałki, Spacja = ręczny, mysz obraca kamerę. Środek bryły H0 nad jezdnią
N.clear();H0=90.;XP,XT,YK=122.,-138.,75.;ROZ=XP-XT
Z_=lambda nm: W('K2Node_Event',['EventReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.Actor\'",MemberName="%s")'%nm,'bOverrideFunction=True'],0,0 if nm=='ReceiveTick' else -900)
bp_=Z_('ReceiveBeginPlay');bp_.pin('then','exec',True);tick=Z_('ReceiveTick');tick.pin('then','exec',True);tick.pin('DeltaSeconds','f',True);g_[0]=0;n_[0]=0
dt=mm('FMin',A=('d',(tick,'DeltaSeconds')),B=('d','0.05'));D=lambda n:gg(n,'d');B_=lambda n:gg(n,'bool')
wyb=lambda c,a,b:mm('SelectFloat',A=('d',a),B=('d',b),bPickA=('bool',c));lub=lambda a,b:mm('BooleanOR','bool',A=('bool',a),B=('bool',b));abso=lambda a:mm('Abs',A=('d',a));dziel=lambda a,b:mm('Divide_DoubleDouble',A=('d',a),B=('d',b))
gon=lambda a,b,sp:mm('FInterpTo',Current=('d',a),Target=('d',b),DeltaTime=('d',dt),InterpSpeed=('d',sp));gonc=lambda a,b,sp:mm('FInterpTo_Constant',Current=('d',a),Target=('d',b),DeltaTime=('d',dt),InterpSpeed=('d',sp))
obr=lambda r,p,y:mm('MakeRotator','R',Roll=('f',r),Pitch=('f',p),Yaw=('f',y));PC=ob('/Script/Engine.PlayerController');CT=ob('/Script/Engine.Controller')
kon=fun(S,'GetPlayerController',-1900,500,True,PC,PlayerIndex=('i','0'));ch=fun(S,'GetPlayerCharacter',-1900,300,True,CH,PlayerIndex=('i','0'));kam=fun(S,'GetPlayerCameraManager',-1900,700,True,ob('/Script/Engine.PlayerCameraManager'),PlayerIndex=('i','0'))
kl_=lambda k,f='IsInputKeyDown':fun('PlayerController',f,-1600,500+len(N)%900,True,'bool',self_=(PC,kon),Key=('key',k));dwa=lambda a,b:wyb(lub(kl_(a),kl_(b)),'1.0','0.0')
T=fun('Actor','GetTransform',-1600,200,True,'T');loc=fun('Actor','K2_GetActorLocation',-1600,0,True,'V');lok=lambda x,y,z:mm('TransformLocation','V',T=('T',T),Location=('V',wek(x,y,z)))
fwd=lambda y:mm('GetForwardVector','V',InRot=('R',obr('0.0','0.0',y)));pra=lambda y:mm('GetRightVector','V',InRot=('R',obr('0.0','0.0',y)))
e=kr_(ustaw('Yaw','d',rozbij(fun('Actor','K2_GetActorRotation',-600,-700,True,'R'),'BreakRotator','InRot',('Roll','Pitch','Yaw'),'R')[2],0,0),bp_);e.y=-900;e=kr_(ustaw('OstPoz','V',loc,0,0),e);e.y=-900;n_[0]=0
# sterowanie
e=kr_(ustaw('Gaz','d',wyb(B_('Jedzie'),ode(dwa('W','Up'),dwa('S','Down')),'0.0'),0,0),tick)
e=kr_(ustaw('Reczny','bool',lub(kl_('SpaceBar'),nie(B_('Jedzie'))),0,0),e)
ham=mni(mul(D('Gaz'),D('V')),'-0.5');cel=wyb(B_('Reczny'),'0.0',wyb(wie(D('Gaz'),'0.5'),'5000.0',wyb(mni(D('Gaz'),'-0.5'),'-900.0','0.0')))
rate=wyb(B_('Reczny'),'700.0',wyb(ham,'950.0',wyb(wie(D('Gaz'),'0.5'),mm('FMax',A=('d',ode('540.0',mul(D('V'),'0.105'))),B=('d','5.0')),wyb(mni(D('Gaz'),'-0.5'),'300.0',dod('90.0',mul(abso(D('V')),'0.04'))))))
e=kr_(ustaw('Vpop','d',D('V'),0,0),e);e=kr_(ustaw('V','d',gonc(D('V'),cel,rate),0,0),e)
smax=mm('FMin',A=('d','34.0'),B=('d',mm('DegAtan',A=('d',dziel('286000.0',mm('FMax',A=('d',mul(D('V'),D('V'))),B=('d','1.0')))))))
e=kr_(ustaw('Skret','d',gonc(D('Skret'),mul(wyb(B_('Jedzie'),ode(dwa('D','Right'),dwa('A','Left')),'0.0'),smax),'110.0'),0,0),e)
e=kr_(ustaw('Wk','d',mul(mul(mul(D('V'),'%.8f'%(57.29578/ROZ)),mm('DegTan',A=('d',D('Skret')))),wyb(oraz(B_('Reczny'),wie(abso(D('V')),'400.0')),'1.6','1.0')),0,0),e)
e=kr_(ustaw('Yaw','d',dod(D('Yaw'),mul(D('Wk'),dt)),0,0),e)
e=kr_(ustaw('Slizg','d',mm('FClamp',Value=('d',gon(dod(D('Slizg'),mul(D('Wk'),dt)),'0.0',wyb(B_('Reczny'),'1.3','14.0'))),Min=('d','-70.0'),Max=('d','70.0')),0,0),e)
vdt=mul(D('V'),dt)
e=kr_(ustaw('Ruch','V',vdod(vdod(vmul(fwd(ode(D('Yaw'),D('Slizg'))),vdt),vmul(pra(D('Yaw')),mul(mul(D('Wk'),dt),'%.8f'%(-XT/57.29578)))),wek('0.0','0.0',mul(vdt,mm('DegSin',A=('d',D('Stok')))))),0,0),e)
# przesunięcie z kolizją: grunt puszcza, ściana zwalnia i pozwala się ześlizgnąć
def przes(v,sweep,e,nm='then',y=0): w=kr_(fun('Actor','K2_AddActorWorldOffset',0,0,False,DeltaLocation=('V',v),bSweep=('bool',sweep),bTeleport=('bool','false')),e,nm);w.y=y;w.pin('SweepHitResult','HR',True);return w
mo=przes(gg('Ruch','V'),'true',e);hb=fun(S,'BreakHitResult',mo.x,350,True,None,Hit=('HR',(mo,'SweepHitResult')));tr_,zac,czas,nor=hb.pin('bBlockingHit','bool',True),hb.pin('bInitialOverlap','bool',True),hb.pin('Time','f',True),hb.pin('Normal','V',True)
b1=kr_(jesli(tr_,0,0),mo);_,_,nz=skl(nor);b2=kr_(jesli(wie(nz,'0.6'),0,0),b1);resz=vmul(gg('Ruch','V'),ode('1.0',czas))
w1=przes(resz,'false',b2,y=-250);n2=mm('Vector_Normal2D','V',A=('V',nor));ude=mm('FClamp',Value=('d',mul(mm('Dot_VectorVector',A=('V',mm('Vector_Normal2D','V',A=('V',gg('Ruch','V')))),B=('V',n2)),'-1.0')),Min=('d','0.0'),Max=('d','1.0'))
w2=kr_(ustaw('V','d',mul(D('V'),mm('FMax',A=('d',ode('1.0',mul(ude,'1.3'))),B=('d','-0.15'))),0,0),b2,'else')
w2=przes(mm('SelectVector','V',A=('V',vmul(n2,'6.0')),B=('V',mm('ProjectVectorOnToPlane','V',V=('V',resz),PlaneNormal=('V',n2))),bPickA=('bool',zac)),'true',w2)
po=[(b1,'else'),(w1,'then'),(w2,'then')]
# cztery koła szukają gruntu
kz=[];kh=[]
for x,y in ((XP,-YK),(XP,YK),(XT,-YK),(XT,YK)):
    p=lok('%.1f'%x,'%.1f'%y,'%.1f'%(50-H0));w=fun('KismetSystemLibrary','LineTraceSingle',0,0,False,Start=('V',p),End=('V',vdod(p,'0, 0, -250')),TraceChannel=('tr','TraceTypeQuery1'),bTraceComplex=('bool','false'),DrawDebugType=('dd','None'),bIgnoreSelf=('bool','true'));w.pin('OutHit','HR',True);w.pin('ReturnValue','bool',True)
    n_[0]+=1;w.x=300+n_[0]*380;[lacz(q,(w,'execute')) for q in po];po=[(w,'then')];k=fun(S,'BreakHitResult',w.x,350,True,None,Hit=('HR',(w,'OutHit')));kh.append((w,'ReturnValue'));_,_,a=skl(k.pin('ImpactPoint','V',True));_,_,b=skl(p);kz.append(wyb(kh[-1],a,ode(b,'50.0')))
pol=lambda a,b:mul(dod(a,b),'0.5');zP,zT,zL,zR=pol(kz[0],kz[1]),pol(kz[2],kz[3]),pol(kz[0],kz[2]),pol(kz[1],kz[3])
gr=kr_(jesli(lub(lub(kh[0],kh[1]),lub(kh[2],kh[3])),0,0),w)
c1=kr_(ustaw('Stok','d',gon(D('Stok'),mm('DegAtan',A=('d',mul(ode(zP,zT),'%.8f'%(1/ROZ)))),'12.0'),0,0),gr);c1=kr_(ustaw('Przechyl','d',gon(D('Przechyl'),mm('DegAtan',A=('d',mul(ode(zL,zR),'%.8f'%(.5/YK)))),'12.0'),0,0),c1)
lx,ly,lz=skl(loc);c1=kr_(ustaw('OstPoz','V',wek(lx,ly,gon(lz,dod(dod(zT,mul(ode(zP,zT),'%.8f'%(-XT/ROZ))),'%.1f'%H0),'18.0')),0,0),c1)
c2=kr_(ustaw('V','d','0.0',0,0),gr,'else');c2.y=300        # koniec mapy: auto wraca na ostatnie miejsce z gruntem
st=fun('Actor','K2_SetActorLocationAndRotation',0,0,False,NewLocation=('V',gg('OstPoz','V')),NewRotation=('R',obr(D('Przechyl'),D('Stok'),D('Yaw'))),bSweep=('bool','false'),bTeleport=('bool','false'));kr_(st,c1);lacz((c2,'then'),(st,'execute'));e=st
# koła i pochylanie nadwozia
def obroc(nm,ty,r,e): return kr_(fun('SceneComponent','K2_SetRelativeRotation',0,0,False,self_=(Sc,gg(nm,ob('/Script/Engine.'+ty))),NewRotation=('R',r),bSweep=('bool','false'),bTeleport=('bool','false')),e)
e=kr_(ustaw('Obrot','d',dod(D('Obrot'),mul(mul(D('V'),dt),'%.8f'%(57.29578/31.5))),0,0),e);mi=mul(D('Obrot'),'-1.0')
for nm,p,y in (('Kolo_PL',mi,D('Skret')),('Kolo_PP',D('Obrot'),dod(D('Skret'),'180.0')),('Kolo_TL',mi,'0.0'),('Kolo_TP',D('Obrot'),'180.0')): e=obroc(nm,'StaticMeshComponent',obr('0.0',p,y),e)
zakr=lambda v,a:mm('FClamp',Value=('d',v),Min=('d','-'+a),Max=('d',a))
e=kr_(ustaw('BujP','d',gon(D('BujP'),zakr(mul(dziel(ode(D('V'),D('Vpop')),mm('FMax',A=('d',dt),B=('d','0.001'))),'0.0016'),'1.6'),'5.0'),0,0),e);e=kr_(ustaw('BujR','d',gon(D('BujR'),zakr(mul(mul(D('V'),D('Wk')),'-0.000045'),'3.0'),'5.0'),0,0),e)
e=obroc('Nadwozie','StaticMeshComponent',obr(D('BujR'),D('BujP'),'0.0'),e)
# kamera i wysiadanie / wsiadanie
jz=kr_(jesli(B_('Jedzie'),0,0),e);my=fun('PlayerController','GetInputMouseDelta',jz.x,500,True,None,self_=(PC,kon));mx,my=my.pin('DeltaX','d',True),my.pin('DeltaY','d',True)
e=kr_(ustaw('OdWejscia','d',dod(D('OdWejscia'),dt),0,0),jz);e=kr_(ustaw('OdMyszy','d',wyb(wie(dod(abso(mx),abso(my)),'0.01'),'0.0',dod(D('OdMyszy'),dt)),0,0),e)
wr=wyb(oraz(wie(D('OdMyszy'),'1.5'),wie(abso(D('V')),'200.0')),'2.5','0.0');wroc=lambda v,c:wyb(oraz(wie(D('OdMyszy'),'1.5'),wie(abso(D('V')),'200.0')),gon(v,c,'2.5'),v)
e=kr_(ustaw('KamYaw','d',mm('NormalizeAxis','f',Angle=('f',wroc(dod(D('KamYaw'),mul(mx,D('Mysz'))),'0.0'))),0,0),e)
e=kr_(ustaw('KamPitch','d',mm('FClamp',Value=('d',wroc(dod(D('KamPitch'),mul(my,D('Mysz'))),'-12.0')),Min=('d','-60.0'),Max=('d','8.0')),0,0),e)
e=obroc('Ramie','SpringArmComponent',obr('0.0',D('KamPitch'),D('KamYaw')),e)
wy=kr_(jesli(oraz(kl_('F','WasInputKeyJustPressed'),mni(abso(D('V')),'200.0')),0,0),e);po=[(wy,'then')];zn=[]
def wpieta(w):
    n_[0]+=1;w.x=300+n_[0]*380;[lacz(q,(w,'execute')) for q in po];return w
def prob(r,a,b,h=None):
    we=dict(Start=('V',a),End=('V',b),Radius=('f',r));we.update(HalfHeight=('f',h)) if h else None
    w=fun('KismetSystemLibrary','CapsuleTraceSingle' if h else 'SphereTraceSingle',0,0,False,**we,TraceChannel=('tr','TraceTypeQuery1'),bTraceComplex=('bool','false'),DrawDebugType=('dd','None'),bIgnoreSelf=('bool','true'));w.pin('OutHit','HR',True);w.pin('ReturnValue','bool',True);wpieta(w);k=fun(S,'BreakHitResult',w.x,350,True,None,Hit=('HR',(w,'OutHit')));return w,(w,'ReturnValue'),k.pin('bInitialOverlap','bool',True),k.pin('Location','V',True)
for s_ in (-1,1):     # najpierw drzwi kierowcy, potem druga strona; nie wysadza za płotem ani w ścianie
    a,h,_,_=prob('25.0',lok('10.0','0.0','-15.0'),lok('10.0','%.1f'%(s_*150),'-15.0'));q=jesli(h,0,0);po=[(a,'then')];wpieta(q);po=[(q,'else')]
    a,h,i,l=prob('34.0',lok('10.0','%.1f'%(s_*150),'75.0'),vdod(lok('10.0','%.1f'%(s_*150),'75.0'),'0, 0, -300'),'90.0');po=[(a,'then')];c=jesli(oraz(h,nie(i)),0,0);wpieta(c);po=[(c,'then')];zn.append(wpieta(ustaw('Miejsce','V',vdod(l,'0, 0, 3'),0,0)));po=[(q,'then'),(c,'else')]
zn.append(wpieta(ustaw('Miejsce','V',lok('-40.0','0.0','155.0'),0,0)));po=[(q,'then') for q in zn]
PS=gg('Postac',CH);e=wpieta(fun('Actor','K2_SetActorLocationAndRotation',0,0,False,self_=(AC,PS),NewLocation=('V',gg('Miejsce','V')),NewRotation=('R',obr('0.0','0.0',D('Yaw'))),bSweep=('bool','false'),bTeleport=('bool','true')))
akt=lambda nm,e,k,v,kto:kr_(fun('Actor',nm,0,0,False,self_=(AC,kto),**{k:('bool',v)}),e)
e=akt('SetActorEnableCollision',e,'bNewActorEnableCollision','true',PS);e=akt('SetActorHiddenInGame',e,'bNewHidden','false',PS);e=kr_(ustaw('Jedzie','bool','false',0,0),e)
e=kr_(fun('Controller','Possess',0,0,False,self_=(CT,kon),InPawn=(ob('/Script/Engine.Pawn'),PS)),e);kr_(fun('Controller','SetControlRotation',0,0,False,self_=(CT,kon),NewRotation=('R',obr('0.0',D('KamPitch'),dod(D('Yaw'),D('KamYaw'))))),e)
jc=kr_(jesli(fun('KismetSystemLibrary','IsValid',0,600,True,'bool',Object=(ob('/Script/CoreUObject.Object'),ch)),0,0),jz,'else');jc.y=900
lp=skl(mm('InverseTransformLocation','V',T=('T',T),Location=('V',fun('Actor','K2_GetActorLocation',0,700,True,'V',self_=(AC,ch)))));bl=oraz(oraz(mni(abso(lp[0]),'290.0'),mni(abso(lp[1]),'210.0')),oraz(mni(abso(lp[2]),'200.0'),fun('NavMovementComponent','IsMovingOnGround',0,800,True,'bool',self_=(ob('/Script/Engine.NavMovementComponent'),czlonek('Character','CharacterMovement',0,850,CM,ch)))))
TR=ob('/Script/Engine.TextRenderComponent');na=gg('Napis',TR);e=kr_(fun('SceneComponent','SetVisibility',0,900,False,self_=(Sc,na),bNewVisibility=('bool',bl)),jc);q=kr_(jesli(bl,0,0),e)
e=kr_(fun('SceneComponent','K2_SetWorldRotation',0,900,False,self_=(Sc,na),NewRotation=('R',mm('FindLookAtRotation','R',Start=('V',fun('SceneComponent','K2_GetComponentLocation',0,950,True,'V',self_=(Sc,na))),Target=('V',fun('PlayerCameraManager','GetCameraLocation',0,1000,True,'V',self_=(ob('/Script/Engine.PlayerCameraManager'),kam)))))),q)
q=kr_(jesli(kl_('F','WasInputKeyJustPressed'),0,0),e);e=kr_(ustaw('Postac',CH,ch,0,0),q);e=akt('SetActorHiddenInGame',e,'bNewHidden','true',PS);e=akt('SetActorEnableCollision',e,'bNewActorEnableCollision','false',PS)
e=kr_(fun('SceneComponent','SetVisibility',0,900,False,self_=(Sc,na),bNewVisibility=('bool','false')),e)
for nm,v in (('OdWejscia','0.0'),('KamYaw','0.0'),('KamPitch','-12.0'),('OdMyszy','9.0')): e=kr_(ustaw(nm,'d',v,0,0),e)
e=kr_(ustaw('Jedzie','bool','true',0,0),e);TY['self']='PinType.PinCategory="object",PinType.PinSubCategory="self"';me=W('K2Node_Self',[],0,1000).pin('self','self',True)
kr_(fun('Controller','Possess',0,900,False,self_=(CT,kon),InPawn=(ob('/Script/Engine.Pawn'),me)),e)
AUTON=list(N);zapisz('BP_Auto_graf.txt')

PUSZCZENIE,KONIEC=0.47,0.80;ODL=8;LEZY=4.5;MOMENT=1100.0;NPC=['Kamyk','Bastula','Sordyl','PCK','Matew','Pepula','Wladys']      # s od początku animacji Rzut: butelka wylatuje, postać znów chodzi
# --- przedmioty: E podnosi najbliższy przedmiot ze znacznikiem SB4Life_Przedmiot, prawy przycisk celuje, lewy rzuca, G odkłada
N.clear();g_[0]=0;n_[0]=0
tick=W('K2Node_Event',['EventReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.Actor\'",MemberName="ReceiveTick")','bOverrideFunction=True'],0,0);tick.pin('then','exec',True);tick.pin('DeltaSeconds','f',True)
dt=mm('FMin',A=('d',(tick,'DeltaSeconds')),B=('d','0.05'));D=lambda n:gg(n,'d');B_=lambda n:gg(n,'bool')
TY['ce']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.ECollisionEnabled\'"';TY['ar']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.EAttachmentRule\'"';TY['dr']='PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/Engine.EDetachmentRule\'"'
TY['cls']='PinType.PinCategory="class",PinType.PinSubCategoryObject="/Script/CoreUObject.Class\'/Script/Engine.ActorComponent\'"'
PR,SA,TR=ob('/Script/Engine.PrimitiveComponent'),ob('/Script/Engine.SpringArmComponent'),ob('/Script/Engine.TextRenderComponent');OBJ=ob('/Script/CoreUObject.Object');CAMM=ob('/Script/Engine.PlayerCameraManager')
kon=fun(S,'GetPlayerController',-1900,500,True,PC,PlayerIndex=('i','0'));ch=fun(S,'GetPlayerCharacter',-1900,300,True,CH,PlayerIndex=('i','0'));kam=fun(S,'GetPlayerCameraManager',-1900,700,True,CAMM,PlayerIndex=('i','0'))
jest=lambda o:fun('KismetSystemLibrary','IsValid',-1300,100+len(N)%9*60,True,'bool',Object=(OBJ,o))
def rzut_na(o,kl,nm):        # czysty cast komponentu
    w=W('K2Node_DynamicCast',['TargetType="/Script/CoreUObject.Class\'/Script/Engine.%s\'"'%kl,'bIsPureCast=True'],-1100,200+len(N)%9*60);w.pin('Object',OBJ);lacz(o,(w,'Object'));return w.pin(nm,ob('/Script/Engine.'+kl),True),w.pin('bSuccess','bool',True)
def czl(kl,nm,typ,zr_): return czlonek(kl,nm,-1300,300+len(N)%9*60,typ,zr_)
def ustc(kl,nm,ty,kto,typk,v):     # ustawia pole cudzego obiektu (np. ramienia kamery)
    w=W('K2Node_VariableSet',['VariableReference=(MemberParent="/Script/CoreUObject.Class\'/Script/Engine.%s\'",MemberName="%s")'%(kl,nm),'SelfContextInfo=NotSelfContext'],0,0);w.pin('execute','exec');w.pin('then','exec',True);w.pin(nm,ty,False,None if isinstance(v,tuple) else v);w.pin('self',typk);lacz(kto,(w,'self'))
    if isinstance(v,tuple): lacz(v,(w,nm))
    return w
def dalej(w):
    global po
    wpieta(w);po=[(w,'then')];return w
ru=czl('Character','CharacterMovement',CM,ch);sia=czl('Character','Mesh',SM,ch);TRZ=gg('Trzymany',AC);NAP=gg('Napis',TR);maTrz=jest(TRZ)
kl_=lambda k,f='IsInputKeyDown':fun('PlayerController',f,-1600,500+len(N)%900,True,'bool',self_=(PC,kon),Key=('key',k))
po=[(tick,'then')]
# --- rzucona butelka w locie: uderzenie w coś (nagła zmiana prędkości albo przecięcie czegoś po drodze) = rozbicie; w postać = postać leci na ziemię
LEC=gg('Leci',AC);SMC=ob('/Script/Engine.StaticMeshComponent')
qL=dalej(jesli(jest(LEC),0,0));po=[(qL,'then')]
e=dalej(ustaw('CzasLotu','d',dod(D('CzasLotu'),dt),0,0))
lpos=fun('Actor','K2_GetActorLocation',-1500,-1400,True,'V',self_=(AC,LEC));lvel=fun('Actor','GetVelocity',-1500,-1300,True,'V',self_=(AC,LEC))
lt2=fun('KismetSystemLibrary','LineTraceSingle',0,0,False,Start=('V',gg('PozPop','V')),End=('V',lpos),TraceChannel=('tr','TraceTypeQuery1'),bTraceComplex=('bool','false'),DrawDebugType=('dd','None'),bIgnoreSelf=('bool','true'));lt2.pin('OutHit','HR',True);lt2.pin('ReturnValue','bool',True);dalej(lt2)
al2=fun(S,'GetAllActorsWithTag',0,0,False,Tag=('n','SB4Life_Postac'));al2.pin('OutActors',AR,True);dalej(al2)
nn=fun(S,'FindNearestActor',al2.x,-1200,True,None,Origin=('V',lpos),ActorsToCheck=(AR,(al2,'OutActors')));nn.pin('Distance','f',True);nn.pin('ReturnValue',AC,True);NN=(nn,'ReturnValue')
sk_,_=rzut_na(fun('Actor','K2_GetRootComponent',-1500,-1000,True,Sc,self_=(AC,NN)),'SkeletalMeshComponent','AsSkeletal Mesh Component')
gb=fun('KismetSystemLibrary','GetComponentBounds',-1300,-1100,True,None,Component=(Sc,sk_));gb.pin('Origin','V',True);gb.pin('BoxExtent','V',True);gb.pin('SphereRadius','f',True)
rx_,ry_,rz_=skl(mm('Subtract_VectorVector','V',A=('V',lpos),B=('V',(gb,'Origin'))));ex_,ey_,ez_=skl((gb,'BoxExtent'))
wbok=lambda r,e_:mni(abso(r),dod(e_,'6.0'))
trafOs=oraz(oraz(jest(NN),wbok(rz_,ez_)),oraz(wbok(rx_,ex_),wbok(ry_,ey_)))
skok=wie(mm('VSize',A=('V',mm('Subtract_VectorVector','V',A=('V',lvel),B=('V',vdod(gg('VPop','V'),wek('0.0','0.0',mul(dt,'-980.0'))))))),'300.0')
e=dalej(ustaw('Traf','bool',trafOs,0,0))
e=dalej(ustaw('Uderza','bool',oraz(wie(D('CzasLotu'),'0.06'),lub(lub(B_('Traf'),(lt2,'ReturnValue')),lub(skok,wie(D('CzasLotu'),'8.0')))),0,0))
e=dalej(ustaw('PozPop','V',lpos,0,0));e=dalej(ustaw('VPop','V',lvel,0,0))
qU=dalej(jesli(B_('Uderza'),0,0));po=[(qU,'then')]
qT=dalej(jesli(B_('Traf'),0,0));po=[(qT,'then')]
e=dalej(fun('PrimitiveComponent','SetCollisionProfileName',0,0,False,self_=(PR,sk_),InCollisionProfileName=('n','Ragdoll'),bUpdateOverlaps=('bool','true')))
e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,sk_),bSimulate=('bool','true')))
e=dalej(fun('SkeletalMeshComponent','SetAllPhysicsLinearVelocity',0,0,False,self_=(SM,sk_),NewVel=('V',vdod(vmul(mm('Vector_Normal2D','V',A=('V',gg('VPop','V'))),'380.0'),'0, 0, 140')),bAddToCurrent=('bool','false')))
for np_ in NPC:       # która to postać: od teraz leży i liczy czas do wstania
    qn=dalej(jesli(mm('EqualEqual_ObjectObject','bool',A=(OBJ,NN),B=(OBJ,gg('N_'+np_,AC))),0,0));po=[(qn,'then')]
    e=dalej(ustaw('Faza_'+np_,'d','1.0',0,0));e=dalej(ustaw('CzasL_'+np_,'d','0.0',0,0));po=[(e,'then'),(qn,'else')]
po=po+[(qT,'else')]
# odłamki: osiem kawałków z BP_Rzucanie wylatuje z miejsca uderzenia, po 5 s znikają
e=dalej(ustaw('CzasOdl','d','0.0',0,0));e=dalej(ustaw('OdlWid','bool','true',0,0))
for i in range(ODL):
    o=gg('Odl_%d'%i,SMC)
    e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,o),bSimulate=('bool','false')))
    e=dalej(fun('SceneComponent','K2_SetWorldLocationAndRotation',0,0,False,self_=(Sc,o),NewLocation=('V',vdod(lpos,vmul(mm('RandomUnitVector','V'),'4.0'))),NewRotation=('R',mm('RandomRotator','R',bRoll=('bool','true'))),bSweep=('bool','false'),bTeleport=('bool','true')));e.pin('SweepHitResult','HR',True)
    e=dalej(fun('SceneComponent','SetVisibility',0,0,False,self_=(Sc,o),bNewVisibility=('bool','true')))
    e=dalej(fun('PrimitiveComponent','SetCollisionEnabled',0,0,False,self_=(PR,o),NewType=('ce','QueryAndPhysics')))
    e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,o),bSimulate=('bool','true')))
    e=dalej(fun('PrimitiveComponent','SetPhysicsLinearVelocity',0,0,False,self_=(PR,o),NewVel=('V',vdod(vdod(vmul(gg('VPop','V'),'0.2'),vmul(mm('RandomUnitVector','V'),'230.0')),'0, 0, 150')),bAddToCurrent=('bool','false'),BoneName=('n','None')))
e=dalej(fun('Actor','K2_DestroyActor',0,0,False,self_=(AC,LEC)));e=dalej(ustaw('Leci',AC,'',0,0))
po=[(e,'then'),(qU,'else'),(qL,'else')]
e=dalej(ustaw('CzasOdl','d',dod(D('CzasOdl'),dt),0,0));qO=dalej(jesli(oraz(B_('OdlWid'),wie(D('CzasOdl'),'5.0')),0,0));po=[(qO,'then')]
for i in range(ODL):
    o=gg('Odl_%d'%i,SMC)
    e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,o),bSimulate=('bool','false')))
    e=dalej(fun('PrimitiveComponent','SetCollisionEnabled',0,0,False,self_=(PR,o),NewType=('ce','NoCollision')))
    e=dalej(fun('SceneComponent','SetVisibility',0,0,False,self_=(Sc,o),bNewVisibility=('bool','false')))
e=dalej(ustaw('OdlWid','bool','false',0,0));po=[(e,'then'),(qO,'else')]
vsub=lambda a,b:mm('Subtract_VectorVector','V',A=('V',a),B=('V',b));nor=lambda a:mm('Normal','V',A=('V',a),Tolerance=('f','0.0001'))
# --- przewrócone postacie: po LEZY s wstają (animacja z pleców albo z brzucha), potem stoją
NAM='PinType.PinCategory="name"'
for np_ in NPC:
    Fz=D('Faza_'+np_);NP=gg('N_'+np_,AC)
    q1=dalej(jesli(wie(Fz,'0.5'),0,0));po=[(q1,'then')]
    e=dalej(ustaw('CzasL_'+np_,'d',dod(D('CzasL_'+np_),dt),0,0))
    skn,_=rzut_na(fun('Actor','K2_GetRootComponent',-1500,-900,True,Sc,self_=(AC,NP)),'SkeletalMeshComponent','AsSkeletal Mesh Component')
    q2=dalej(jesli(mni(Fz,'1.5'),0,0));po=[(q2,'then')]
    q3=dalej(jesli(wie(D('CzasL_'+np_),'%.2f'%LEZY),0,0));po=[(q3,'then')]
    def kosc(k):
        w=fun('SceneComponent','GetSocketLocation',-1300,-900,True,'V',self_=(Sc,skn));w[0].pin('InSocketName','n');lacz(get(k+np_,'n',-1500,-800),(w[0],'InSocketName'));return w
    for v_,k in (('TH','KH_'),('TG','KG_'),('TL','KL_'),('TR','KR_')): e=dalej(ustaw(v_,'V',kosc(k),0,0))       # zapamiętaj pozę leżącą, zanim fizyka zgaśnie
    e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,skn),bSimulate=('bool','false')))
    sp_=fun('PrimitiveComponent','SetCollisionProfileName',0,0,False,self_=(PR,skn),bUpdateOverlaps=('bool','true'));sp_.pin('InCollisionProfileName','n');lacz(get('PR_'+np_,'n',-1500,-700),(sp_,'InCollisionProfileName'));e=dalej(sp_)
    gora=vsub(gg('TG','V'),gg('TH','V'));klat=mm('Cross_VectorVector','V',A=('V',gora),B=('V',vsub(gg('TL','V'),gg('TR','V'))));_,_,kz_=skl(klat)
    e=dalej(ustaw('Plecy_'+np_,'bool',wie(kz_,'0.0'),0,0))
    d2=mm('Vector_Normal2D','V',A=('V',gora));fw=mm('SelectVector','V',A=('V',vmul(d2,'-1.0')),B=('V',d2),bPickA=('bool',B_('Plecy_'+np_)))
    _,_,yw=rozbij(mm('MakeRotFromX','R',X=('V',fw)),'BreakRotator','InRot',('Roll','Pitch','Yaw'),'R');rot_=obr('0.0','0.0',ode(yw,D('YO_'+np_)))
    lt3=fun('KismetSystemLibrary','LineTraceSingle',0,0,False,Start=('V',vdod(gg('TH','V'),'0, 0, -3')),End=('V',vdod(gg('TH','V'),'0, 0, -300')),TraceChannel=('tr','TraceTypeQuery1'),bTraceComplex=('bool','false'),DrawDebugType=('dd','None'),bIgnoreSelf=('bool','true'));lt3.pin('OutHit','HR',True);lt3.pin('ReturnValue','bool',True);dalej(lt3)
    hb3=fun(S,'BreakHitResult',lt3.x,350,True,None,Hit=('HR',(lt3,'OutHit')));_,_,gz=skl(hb3.pin('ImpactPoint','V',True));_,_,hz_=skl(gg('TH','V'))
    biod=mm('GreaterGreater_VectorRotator','V',A=('V',mm('SelectVector','V',A=('V',gg('HP_'+np_,'V')),B=('V',gg('HB_'+np_,'V')),bPickA=('bool',B_('Plecy_'+np_)))),B=('R',rot_))
    mx_,my_,_=skl(vsub(gg('TH','V'),biod))
    e=dalej(fun('Actor','K2_SetActorLocationAndRotation',0,0,False,self_=(AC,NP),NewLocation=('V',wek(mx_,my_,wyb((lt3,'ReturnValue'),gz,ode(hz_,'15.0')))),NewRotation=('R',rot_),bSweep=('bool','false'),bTeleport=('bool','true')));e.pin('SweepHitResult','HR',True)
    qp_=dalej(jesli(B_('Plecy_'+np_),0,0))
    p1=fun('SkeletalMeshComponent','PlayAnimation',0,0,False,self_=(SM,skn),NewAnimToPlay=(ob('/Script/Engine.AnimationAsset'),gg('WP_'+np_,SEQ)),bLooping=('bool','false'));po=[(qp_,'then')];dalej(p1)
    p2=fun('SkeletalMeshComponent','PlayAnimation',0,0,False,self_=(SM,skn),NewAnimToPlay=(ob('/Script/Engine.AnimationAsset'),gg('WB_'+np_,SEQ)),bLooping=('bool','false'));po=[(qp_,'else')];dalej(p2)
    po=[(p1,'then'),(p2,'then')];e=dalej(ustaw('Faza_'+np_,'d','2.0',0,0));e=dalej(ustaw('CzasL_'+np_,'d','0.0',0,0))
    koniec=[(e,'then')]
    # leży na boku: obróć tułów na plecy albo brzuch (bliżej czego jest), żeby finalnie leżał płasko
    po=[(q3,'else')];H_,G_=kosc('KH_'),kosc('KG_');os_=nor(vsub(G_,H_));kn=nor(mm('Cross_VectorVector','V',A=('V',vsub(G_,H_)),B=('V',vsub(kosc('KL_'),kosc('KR_')))));_,_,czn=skl(kn)
    _,_,obz=skl(mm('Cross_VectorVector','V',A=('V',os_),B=('V',kn)));zn=wyb(wie(czn,'0.0'),'1.0','-1.0');kier=wyb(wie(mul(obz,zn),'0.0'),'%.1f'%MOMENT,'-%.1f'%MOMENT)
    qs=dalej(jesli(oraz(wie(D('CzasL_'+np_),'0.7'),mni(abso(czn),'0.85')),0,0));po=[(qs,'then')]
    for kk in ('KH_','KS_'):
        w_=fun('PrimitiveComponent','AddTorqueInDegrees',0,0,False,self_=(PR,skn),Torque=('V',vmul(os_,kier)),bAccelChange=('bool','true'));w_.pin('BoneName','n');lacz(get(kk+np_,'n',-1500,-650),(w_,'BoneName'));dalej(w_)
    koniec+=[(w_,'then'),(qs,'else')]
    # wstaje: po końcu animacji stoi
    dlg=wyb(B_('Plecy_'+np_),fun('AnimSequenceBase','GetPlayLength',-1300,-600,True,'f',self_=(SEQ,gg('WP_'+np_,SEQ))),fun('AnimSequenceBase','GetPlayLength',-1300,-500,True,'f',self_=(SEQ,gg('WB_'+np_,SEQ))))
    po=[(q2,'else')];q4=dalej(jesli(wie(D('CzasL_'+np_),ode(dlg,'0.04')),0,0));po=[(q4,'then')]
    e=dalej(fun('SkeletalMeshComponent','PlayAnimation',0,0,False,self_=(SM,skn),NewAnimToPlay=(ob('/Script/Engine.AnimationAsset'),gg('ST_'+np_,SEQ)),bLooping=('bool','true')))
    e=dalej(ustaw('Faza_'+np_,'d','0.0',0,0))
    po=[(e,'then'),(q4,'else'),(q1,'else')]+koniec
b0=dalej(jesli(jest(ch),0,0))
# w aucie (albo brak postaci): przedmiot w ręce chowa się razem z postacią
po=[(b0,'else')];e=dalej(fun('SceneComponent','SetVisibility',0,0,False,self_=(Sc,NAP),bNewVisibility=('bool','false')));q=dalej(jesli(maTrz,0,0));po=[(q,'then')]
dalej(fun('Actor','SetActorHiddenInGame',0,0,False,self_=(AC,TRZ),bNewHidden=('bool','true')))
# na nogach: celowanie (prawy przycisk) przybliża kamerę nad ramię i obraca postać za kamerą
po=[(b0,'then')]
e=dalej(ustaw('Celuj','bool',oraz(maTrz,kl_('RightMouseButton')),0,0))
e=dalej(ustaw('Cel','d',gon(D('Cel'),wyb(B_('Celuj'),'1.0','0.0'),'10.0'),0,0))
ram,jestRam=rzut_na(fun('Actor','GetComponentByClass',-1500,200,True,ob('/Script/Engine.ActorComponent'),self_=(AC,ch),ComponentClass=('cls','@/Script/Engine.SpringArmComponent')),'SpringArmComponent','AsSpring Arm Component')
q=dalej(jesli(jestRam,0,0));po=[(q,'then')]
q2=dalej(jesli(mni(D('Dl0'),'1.0'),0,0));po=[(q2,'then')]
e=dalej(ustaw('Dl0','d',czl('SpringArmComponent','TargetArmLength','f',ram),0,0));e=dalej(ustaw('Off0','V',czl('SpringArmComponent','SocketOffset','V',ram),0,0));po=[(e,'then'),(q2,'else')]
e=dalej(ustc('SpringArmComponent','TargetArmLength','f',ram,SA,mm('Lerp',A=('d',D('Dl0')),B=('d','150.0'),Alpha=('d',D('Cel')))))
e=dalej(ustc('SpringArmComponent','SocketOffset','V',ram,SA,mm('VLerp','V',A=('V',gg('Off0','V')),B=('V','0, 55, 50'),Alpha=('f',D('Cel')))));po=[(e,'then'),(q,'else')]
e=dalej(ustc('Pawn','bUseControllerRotationYaw','bool',ch,ob('/Script/Engine.Pawn'),B_('Celuj')))
e=dalej(ustc('CharacterMovementComponent','bOrientRotationToMovement','bool',ru,CM,nie(B_('Celuj'))))
# rzut trwa: zegar animacji, po KONIEC postać znów może chodzić
CTL=ob('/Script/Engine.Controller')
bR=dalej(jesli(B_('Rzuca'),0,0));po=[(bR,'then')]
e=dalej(ustaw('CzasR','d',dod(D('CzasR'),dt),0,0));qk=dalej(jesli(wie(D('CzasR'),'%.3f'%KONIEC),0,0));po=[(qk,'then')]
e=dalej(fun('Controller','ResetIgnoreMoveInput',0,0,False,self_=(CTL,kon)));e=dalej(ustaw('Rzuca','bool','false',0,0));po=[(e,'then'),(qk,'else'),(bR,'else')]
b3=dalej(jesli(maTrz,0,0))
# --- w ręce: lewy przycisk zaczyna animację rzutu (butelka wylatuje w chwili PUSZCZENIA), G odkłada od razu
po=[(b3,'then')];e=dalej(fun('Actor','SetActorHiddenInGame',0,0,False,self_=(AC,TRZ),bNewHidden=('bool','false')));e=dalej(fun('SceneComponent','SetVisibility',0,0,False,self_=(Sc,NAP),bNewVisibility=('bool','false')))
bR2=dalej(jesli(B_('Rzuca'),0,0));po=[(bR2,'then')];qp=dalej(jesli(oraz(wie(D('CzasR'),'%.3f'%PUSZCZENIE),oraz(B_('Rzuca'),maTrz)),0,0));po_rzut=[(qp,'then')]
po=[(bR2,'else')];lpm=kl_('LeftMouseButton','WasInputKeyJustPressed');b4=dalej(jesli(lpm,0,0));po=[(b4,'then')]
e=dalej(ustaw('Rzuca','bool','true',0,0));e=dalej(ustaw('CzasR','d','0.0',0,0));e=dalej(ustaw('CelujR','bool',B_('Celuj'),0,0))
e=dalej(fun('Controller','SetIgnoreMoveInput',0,0,False,self_=(CTL,kon),bNewMoveInput=('bool','true')))
e=dalej(fun('MovementComponent','StopMovementImmediately',0,0,False,self_=(ob('/Script/Engine.MovementComponent'),ru)))
an=fun('SkeletalMeshComponent','GetAnimInstance',-1500,2300,True,ob('/Script/Engine.AnimInstance'),self_=(SM,sia))
mo=fun('AnimInstance','PlaySlotAnimationAsDynamicMontage',0,0,False,self_=(ob('/Script/Engine.AnimInstance'),an),Asset=(SEQ,gg('Anim',SEQ)),SlotNodeName=('n','DefaultSlot'),BlendInTime=('f','0.12'),BlendOutTime=('f','0.25'),InPlayRate=('f','1.0'),LoopCount=('i','1'),BlendOutTriggerTime=('f','-1.0'),InTimeToStartMontageAt=('f','0.0'));mo.pin('ReturnValue',ob('/Script/Engine.AnimMontage'),True);dalej(mo)
po=[(b4,'else')];b5=dalej(jesli(kl_('G','WasInputKeyJustPressed'),0,0))
po=po_rzut+[(b5,'then')]
pr_,_=rzut_na(fun('Actor','K2_GetRootComponent',-1500,600,True,Sc,self_=(AC,TRZ)),'PrimitiveComponent','AsPrimitive Component')
krot=fun('PlayerCameraManager','GetCameraRotation',-1500,800,True,'R',self_=(CAMM,kam));kloc=fun('PlayerCameraManager','GetCameraLocation',-1500,900,True,'V',self_=(CAMM,kam));kf=mm('GetForwardVector','V',InRot=('R',krot))
lt=fun('KismetSystemLibrary','LineTraceSingle',0,0,False,Start=('V',vdod(kloc,vmul(kf,'250.0'))),End=('V',vdod(kloc,vmul(kf,'6000.0'))),TraceChannel=('tr','TraceTypeQuery1'),bTraceComplex=('bool','false'),DrawDebugType=('dd','None'),bIgnoreSelf=('bool','true'));lt.pin('OutHit','HR',True);lt.pin('ReturnValue','bool',True);dalej(lt)
hb=fun(S,'BreakHitResult',lt.x,350,True,None,Hit=('HR',(lt,'OutHit')));cel_=mm('SelectVector','V',A=('V',hb.pin('ImpactPoint','V',True)),B=('V',vdod(kloc,vmul(kf,'6000.0'))),bPickA=('bool',(lt,'ReturnValue')))
start=fun('Actor','K2_GetActorLocation',-1500,1000,True,'V',self_=(AC,TRZ))
sp=fun(S,'SuggestProjectileVelocity_CustomArc',0,0,False,StartPos=('V',start),EndPos=('V',cel_),OverrideGravityZ=('f','0.0'),ArcParam=('f','0.78'));sp.pin('OutLaunchVelocity','V',True);sp.pin('ReturnValue','bool',True);po=[(lt,'then')];dalej(sp)
cf=fun('Actor','GetActorForwardVector',-1500,1100,True,'V',self_=(AC,ch));cr=fun('Actor','GetActorRightVector',-1500,1200,True,'V',self_=(AC,ch))
vcel=mm('ClampVectorSize','V',A=('V',(sp,'OutLaunchVelocity')),Min=('d','0.0'),Max=('d','2300.0'))
vrzut=mm('SelectVector','V',A=('V',vcel),B=('V',vdod(vmul(cf,'850.0'),'0, 0, 330')),bPickA=('bool',oraz(B_('CelujR'),(sp,'ReturnValue'))))
v_=vdod(mm('SelectVector','V',A=('V',vrzut),B=('V',vdod(vmul(cf,'120.0'),'0, 0, 60')),bPickA=('bool',B_('Rzuca'))),fun('Actor','GetVelocity',-1500,1300,True,'V',self_=(AC,ch)))
po=[(sp,'then')]
e=dalej(fun('Actor','K2_DetachFromActor',0,0,False,self_=(AC,TRZ),LocationRule=('dr','KeepWorld'),RotationRule=('dr','KeepWorld'),ScaleRule=('dr','KeepWorld')))
e=dalej(fun('PrimitiveComponent','SetCollisionEnabled',0,0,False,self_=(PR,pr_),NewType=('ce','QueryAndPhysics')))
e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,pr_),bSimulate=('bool','true')))
e=dalej(fun('PrimitiveComponent','SetPhysicsLinearVelocity',0,0,False,self_=(PR,pr_),NewVel=('V',v_),bAddToCurrent=('bool','false'),BoneName=('n','None')))
e=dalej(fun('PrimitiveComponent','SetPhysicsAngularVelocityInDegrees',0,0,False,self_=(PR,pr_),NewAngVel=('V',vmul(cr,wyb(B_('Rzuca'),'-720.0','-90.0'))),bAddToCurrent=('bool','false'),BoneName=('n','None')))
qq=dalej(jesli(B_('Rzuca'),0,0));po=[(qq,'then')]       # rzucona (nie odłożona) leci i rozbije się przy uderzeniu
e=dalej(ustaw('Leci',AC,TRZ,0,0));e=dalej(ustaw('PozPop','V',start,0,0));e=dalej(ustaw('VPop','V',v_,0,0));e=dalej(ustaw('CzasLotu','d','0.0',0,0));po=[(e,'then'),(qq,'else')]
e=dalej(ustaw('Trzymany',AC,'',0,0))
# --- ręce wolne: szukaj przedmiotu przy stopach przed postacią
po=[(b3,'else')]
al=fun(S,'GetAllActorsWithTag',0,0,False,Tag=('n','SB4Life_Przedmiot'));al.pin('OutActors',AR,True);dalej(al)
loc=fun('Actor','K2_GetActorLocation',-1600,1400,True,'V',self_=(AC,ch));hh=fun('CapsuleComponent','GetScaledCapsuleHalfHeight',-1600,1500,True,'f',self_=(ob('/Script/Engine.CapsuleComponent'),czl('Character','CapsuleComponent',ob('/Script/Engine.CapsuleComponent'),ch)))
P_=vdod(vdod(loc,vmul(cf,'45.0')),wek('0.0','0.0',mul(hh,'-0.75')))
nj=fun(S,'FindNearestActor',al.x,400,True,None,Origin=('V',P_),ActorsToCheck=(AR,(al,'OutActors')));nj.pin('Distance','f',True);nj.pin('ReturnValue',AC,True);NJ=(nj,'ReturnValue')
bl=oraz(oraz(oraz(jest(NJ),nie(B_('Rzuca'))),mni((nj,'Distance'),'95.0')),fun('NavMovementComponent','IsMovingOnGround',0,800,True,'bool',self_=(ob('/Script/Engine.NavMovementComponent'),ru)))
e=dalej(fun('SceneComponent','SetVisibility',0,0,False,self_=(Sc,NAP),bNewVisibility=('bool',bl)));b6=dalej(jesli(bl,0,0));po=[(b6,'then')]
nloc=vdod(fun('Actor','K2_GetActorLocation',-1500,1600,True,'V',self_=(AC,NJ)),'0, 0, 38')
e=dalej(fun('SceneComponent','K2_SetWorldLocationAndRotation',0,0,False,self_=(Sc,NAP),NewLocation=('V',nloc),NewRotation=('R',mm('FindLookAtRotation','R',Start=('V',nloc),Target=('V',kloc))),bSweep=('bool','false'),bTeleport=('bool','true')));e.pin('SweepHitResult','HR',True)
b7=dalej(jesli(kl_('E','WasInputKeyJustPressed'),0,0));po=[(b7,'then')]
# podniesienie: fizyka stop, przedmiot w dłoni (szyjka do góry, od strony kciuka), przyczepiony do kości ręki
pr2,_=rzut_na(fun('Actor','K2_GetRootComponent',-1500,1700,True,Sc,self_=(AC,NJ)),'PrimitiveComponent','AsPrimitive Component')
e=dalej(fun('PrimitiveComponent','SetSimulatePhysics',0,0,False,self_=(PR,pr2),bSimulate=('bool','false')))
e=dalej(fun('PrimitiveComponent','SetCollisionEnabled',0,0,False,self_=(PR,pr2),NewType=('ce','NoCollision')))
def gniazdo(k):
    w=fun('SceneComponent','GetSocketLocation',-1500,1800+len(N)%5*60,True,'V',self_=(Sc,sia));w[0].pin('InSocketName','n');lacz(get(k,'n',-1700,1800+len(N)%5*60),(w[0],'InSocketName'));return w
dl,pa,kc=gniazdo('Kosc'),gniazdo('KoscPalec'),gniazdo('KoscKciuk')
vsub=lambda a,b:mm('Subtract_VectorVector','V',A=('V',a),B=('V',b));nor=lambda a:mm('Normal','V',A=('V',a),Tolerance=('f','0.0001'))
X_=nor(vsub(pa,dl));kt=nor(vsub(kc,dl));kt=nor(vsub(kt,vmul(X_,mm('Dot_VectorVector',A=('V',kt),B=('V',X_)))))
Z_=nor(vsub(vmul(kt,'0.8'),X_))
e=dalej(fun('Actor','K2_SetActorLocationAndRotation',0,0,False,self_=(AC,NJ),NewLocation=('V',vdod(dl,vmul(vsub(pa,dl),'0.6'))),NewRotation=('R',mm('MakeRotFromZX','R',Z=('V',Z_),X=('V',X_))),bSweep=('bool','false'),bTeleport=('bool','true')));e.pin('SweepHitResult','HR',True)
ka=fun('Actor','K2_AttachToComponent',0,0,False,self_=(AC,NJ),Parent=(Sc,sia),LocationRule=('ar','KeepWorld'),RotationRule=('ar','KeepWorld'),ScaleRule=('ar','KeepWorld'),bWeldSimulatedBodies=('bool','false'));ka.pin('SocketName','n');lacz(get('Kosc','n',-1700,2100),(ka,'SocketName'));ka.pin('ReturnValue','bool',True);e=dalej(ka)
e=dalej(ustaw('Trzymany',AC,NJ,0,0))
zapisz('BP_Rzucanie_graf.txt')
