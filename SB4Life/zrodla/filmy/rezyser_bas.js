// Bastula rzuca butelką w idącego Władysa (podwórko Bastuli)
const R3=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R3.setSize(1280,720);R3.outputEncoding=THREE.sRGBEncoding;R3.shadowMap.enabled=true;R3.toneMapping=THREE.ACESFilmicToneMapping;R3.toneMappingExposure=1.05;document.body.append(R3.domElement);
const S=new THREE.Scene();S.background=new THREE.Color(0xa9c4dc);S.fog=new THREE.Fog(0xa9c4dc,60,220);S.add(new THREE.HemisphereLight(0xffffff,0x6b6250,.95));const Lg=new THREE.DirectionalLight(0xfff1dd,1.7);Lg.position.set(2,30,-40);Lg.target.position.set(-16,1,-20);S.add(Lg,Lg.target);Lg.castShadow=true;Object.assign(Lg.shadow.camera,{left:-18,right:18,top:18,bottom:-18,near:1,far:90});Lg.shadow.mapSize.set(2048,2048);Lg.shadow.bias=-.0005;
const C=new THREE.PerspectiveCamera(40,1280/720,.1,500);const L=new THREE.GLTFLoader();let P={},BUT,ODL=[],MS=[];const g=9.81;
const TW0=4.0,TS=2.5,REL=.47,LOT=.6,LEZY=4.5;let B0,GY;const ease=u=>u<0?0:u>1?1:u*u*(3-2*u);let lot=null,odlT=-9,traf=null;const RAG=[];const ST={faza:0};
const ray=new THREE.Raycaster();function grunt(x,z){ray.set(new THREE.Vector3(x,30,z),new THREE.Vector3(0,-1,0));const r=ray.intersectObjects(MS,false);return r.length?r[0].point.y:1}
function kosc(n,k){let o;P[n].root.traverse(q=>{if(q.isBone){const s=q.name.replace(/_[0-9]+$/,'');if(s.endsWith(k)&&(!o||s.length<o.name.length))o=q}});return o}
function waga(n,akcje){for(const [k,a] of Object.entries(P[n].A)){const w=akcje[k]||0;if(w>0){if(!a.isRunning())a.play();a.setEffectiveWeight(w)}else a.setEffectiveWeight(0)}}
const wp=b=>b.getWorldPosition(new THREE.Vector3());
(async()=>{
 for(const f of ['bas/teren.glb','bas/dr.glb','bas/b5.glb','bas/b2.glb','bas/b1.glb','bas/bb.glb']){const q=await wczytaj(L,f);q.scene.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true;if(!f.includes('b5')&&!f.includes('b2')&&!f.includes('b1'))MS.push(o)}});S.add(q.scene);q.scene.updateMatrixWorld(true)}
 for(const n of ['Wladys','Bastula']){const q=await wczytaj(L,'SB4Life_'+n+'.glb');const G=new THREE.Group();G.add(q.scene);q.scene.traverse(o=>{o.frustumCulled=false;if(o.isMesh)o.castShadow=true});S.add(G);const X=new THREE.AnimationMixer(q.scene);const A={};for(const c of q.animations)A[c.name]=X.clipAction(c);P[n]={G,X,A,root:q.scene}}
 P.Wladys.G.position.copy(UE(-1520,-1910,102.1));
 B0=new THREE.Vector3(-24.2,0,-20.6);B0.y=grunt(B0.x,B0.z);P.Bastula.G.position.copy(B0);
 // Bastillo przed bramą
 const au=await wczytaj(L,'bas/SB4Life_Bastillo.glb');const ag=new THREE.Group();const ms=[];au.scene.traverse(o=>{if(o.isMesh){o.castShadow=true;ms.push(o)}});
 for(const m of ms){if(m.name.includes('kolo')||m.parent.name.includes('kolo')){for(const [x,y,s] of [[1.22,.75,0],[1.22,-.75,1],[-1.38,.75,0],[-1.38,-.75,1]]){const k=m.clone();k.position.set(x,.315,y);if(s)k.rotation.y=Math.PI;ag.add(k)}}else ag.add(m.clone())}
 const ap=UE(-1210.1,-2082.1,0);ap.y=grunt(ap.x,ap.z);ag.position.copy(ap);ag.rotation.y=-66.92*Math.PI/180;S.add(ag);
 BUT=(await wczytaj(L,'SB4Life_Butelka.glb')).scene;BUT.traverse(o=>{if(o.isMesh)o.castShadow=true});S.add(BUT);const od=(await wczytaj(L,'SB4Life_Odlamki.glb')).scene;const om=[];od.traverse(o=>{if(o.isMesh)om.push(o)});
 for(let i=0;i<8;i++){const m=om[i%om.length].clone();m.castShadow=true;m.visible=false;S.add(m);ODL.push({m,v:new THREE.Vector3(),w:new THREE.Vector3()})}
 window.H={};for(const n of ['Wladys','Bastula'])H[n]={reka:kosc(n,'RightHand'),palec:kosc(n,'RightHandMiddle1'),kciuk:kosc(n,'RightHandThumb1'),biodra:kosc(n,'Hips'),klatka:kosc(n,'Spine2')};
 // gdzie będzie Władys w chwili trafienia
 const A=P.Wladys.A.Spacer;waga('Wladys',{Spacer:1});A.time=TW0+TS+REL+LOT;P.Wladys.X.update(0);P.Wladys.G.updateMatrixWorld(true);window.CEL=wp(H.Wladys.klatka);
 GY=grunt(CEL.x,CEL.z);statyka(GY,false);window.ok=1})();
function wstan(){const R=ST.rag;const {up,ch}=klatkaPiersiowa(R);const plecy=ch.y>0;const d2=new THREE.Vector3(up.x,0,up.z).normalize();const fw=plecy?d2.clone().negate():d2;console.log('wstaje',plecy?'z plecow':'z brzucha');
 const hip=wp(H.Wladys.biodra);usunRagdoll(R);RAG.length=0;const G=P.Wladys.G;G.rotation.y=Math.atan2(fw.x,fw.z);G.position.set(hip.x,grunt(hip.x,hip.z),hip.z);ST.anim=plecy?'Wstaje_plecy':'Wstaje_brzuch';ST.dl=plecy?2.6:2.8;
 waga('Wladys',{[ST.anim]:1});P.Wladys.A[ST.anim].time=0;P.Wladys.X.update(0);G.updateMatrixWorld(true);const hh=wp(H.Wladys.biodra);G.position.x+=hip.x-hh.x;G.position.z+=hip.z-hh.z;ST.faza=2;ST.tw=0}
let hpop=null,kamCel=null;
function klatka(t,dt,zap){
 const W=P.Wladys,A=W.A;
 if(ST.faza==0){waga('Wladys',{Spacer:1});A.Spacer.time=TW0+t;W.X.update(0);W.G.updateMatrixWorld(true);const h=wp(H.Wladys.biodra);ST.v=hpop?h.clone().sub(hpop).divideScalar(dt):new THREE.Vector3();hpop=h}
 else if(ST.faza==1){if(t-ST.th>LEZY)wstan()}
 if(ST.faza==2){ST.tw+=dt;if(ST.tw<ST.dl){waga('Wladys',{[ST.anim]:1});A[ST.anim].time=ST.tw}else{const u=ease((ST.tw-ST.dl)/.3);waga('Wladys',{[ST.anim]:1-u,Stoi:u});A[ST.anim].time=ST.dl;A.Stoi.time=ST.tw}W.X.update(0)}
 krokRagdolli(RAG,dt);
 // Bastula: obraca się do Władysa, rzuca w TS
 const Bs=P.Bastula,G=Bs.G;const ce=ST.faza==0&&t<TS+REL?CEL:wp(H.Wladys.biodra);const yaw=Math.atan2(ce.x-B0.x,ce.z-B0.z);let dy=yaw-G.rotation.y;while(dy>Math.PI)dy-=2*Math.PI;while(dy<-Math.PI)dy+=2*Math.PI;G.rotation.y+=dy*Math.min(1,dt*6);
 const tr=t-TS;if(tr>=0&&tr<1.0){const u=ease(tr/.12)*(1-ease((tr-.85)/.15));waga('Bastula',{Rzut:u,Stoi:1-u});Bs.A.Rzut.time=tr}else waga('Bastula',{Stoi:1});Bs.A.Stoi.time=t;Bs.X.update(0);Bs.root.updateMatrixWorld(true);
 const wR=H.Bastula;
 if(tr<REL){const r=wp(wR.reka),pa=wp(wR.palec),kc=wp(wR.kciuk);const X=pa.clone().sub(r).normalize();let k=kc.clone().sub(r).normalize();k.sub(X.clone().multiplyScalar(k.dot(X))).normalize();const Z=k.multiplyScalar(.8).sub(X).normalize();const Y=new THREE.Vector3().crossVectors(Z,X);
   BUT.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,Z,Y.negate()));BUT.position.copy(r).add(pa.sub(r).multiplyScalar(.6));BUT.visible=true;lot={p0:BUT.position.clone(),t0:TS+REL}}
 else if(lot&&t<lot.t0+LOT){const u=t-lot.t0;const v=CEL.clone().sub(lot.p0).divideScalar(LOT);v.y+=.5*g*LOT;BUT.position.set(lot.p0.x+v.x*u,lot.p0.y+v.y*u-.5*g*u*u,lot.p0.z+v.z*u);BUT.rotateOnWorldAxis(new THREE.Vector3(v.z,0,-v.x).normalize(),-dt*13);BUT.visible=true;lot.v=v.clone().setY(v.y-g*u)}
 else{if(lot&&t>=lot.t0+LOT){odlT=t;const pc=BUT.position.clone();traf=pc.clone();ODL.forEach(o=>{o.m.position.copy(pc).add(new THREE.Vector3(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(.06));o.v.set(Math.random()-.5,Math.random()*.7+.3,Math.random()-.5).multiplyScalar(2.6).add(lot.v.clone().multiplyScalar(.15));o.w.set(Math.random(),Math.random(),Math.random()).multiplyScalar(14);o.m.visible=true;o.fy=grunt(o.m.position.x,o.m.position.z)});
   const kier=new THREE.Vector3(lot.v.x,0,lot.v.z).normalize();ST.rag=zrobRagdoll('Wladys',W.root,kier,ST.v.clone().setY(0));RAG.push(ST.rag);ST.faza=1;ST.th=t;lot=null}BUT.visible=false}
 ODL.forEach(o=>{if(!o.m.visible)return;if(t-odlT>5){o.m.visible=false;return}o.v.y-=g*dt;o.m.position.addScaledVector(o.v,dt);if(o.m.position.y<o.fy+.005){o.m.position.y=o.fy+.005;o.v.multiplyScalar(.3);o.v.y=Math.abs(o.v.y)*.3;o.w.multiplyScalar(.5)}o.m.rotation.x+=o.w.x*dt;o.m.rotation.y+=o.w.y*dt;o.m.rotation.z+=o.w.z*dt});
 // kamera: zza Bastuli, po trafieniu podjazd do Władysa
 const dir=CEL.clone().sub(B0).setY(0).normalize(),prz=new THREE.Vector3(-dir.z,0,dir.x);
 const kA=B0.clone().add(new THREE.Vector3(-2.7,2.0,1.5)),cA=B0.clone().lerp(CEL,.6).setY(GY+.8);
 const hip=wp(H.Wladys.biodra);kamCel=kamCel?kamCel.lerp(hip,Math.min(1,dt*3)):hip.clone();const kB=CEL.clone().add(new THREE.Vector3(-1.2,0,-3.9)).setY(GY+1.5),cB=kamCel.clone().setY(Math.max(kamCel.y,GY+.35));
 const u=t>TS+REL+LOT+1.1?1:0;const fv=u?40:33;if(C.fov!=fv){C.fov=fv;C.updateProjectionMatrix()}C.position.copy(kA.clone().lerp(kB,u));C.lookAt(cA.clone().lerp(cB,u));
 if(!zap)return null;R3.render(S,C);return R3.domElement.toDataURL('image/jpeg',.9)}
