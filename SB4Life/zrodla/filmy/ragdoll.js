// prosty ragdoll (cannon.js) z kości postaci: miednica, tułów, głowa, ramiona, przedramiona, uda, łydki
const SW=new CANNON.World();SW.gravity.set(0,-9.81,0);SW.solver.iterations=20;SW.broadphase=new CANNON.NaiveBroadphase();SW.defaultContactMaterial.friction=.6;SW.defaultContactMaterial.restitution=.05;
const GRUNT_Y=-4.22,RAMPA_Y=-3.065,KD=new THREE.Vector3(.936,0,-.351),KN=new THREE.Vector3(.351,0,.936),K0=new THREE.Vector3(213.156,0,-174.505);
let RAMPA_ON=true;
function statyka(gy,rampa){RAMPA_ON=rampa;const g=new CANNON.Body({mass:0});g.addShape(new CANNON.Plane());g.quaternion.setFromAxisAngle(new CANNON.Vec3(1,0,0),-Math.PI/2);g.position.set(0,gy,0);g.collisionFilterGroup=1;g.collisionFilterMask=2;SW.addBody(g);
 if(rampa){const r=new CANNON.Body({mass:0});r.addShape(new CANNON.Box(new CANNON.Vec3(3.6,.6,2.7)));const c=K0.clone().addScaledVector(KD,1.8).addScaledVector(KN,-2.7);r.position.set(c.x,RAMPA_Y-.6,c.z);r.quaternion.setFromAxisAngle(new CANNON.Vec3(0,1,0),Math.asin(.351));r.collisionFilterGroup=1;r.collisionFilterMask=2;SW.addBody(r)}}
function naRampie(x,z){if(!RAMPA_ON)return false;const v=new THREE.Vector3(x,0,z).sub(K0);const a=v.dot(KD),n=v.dot(KN);return a>-1.8&&a<5.4&&n>-5.4&&n<0}
const tv=new THREE.Vector3(),tq=new THREE.Quaternion();
function wpos(b){return b.getWorldPosition(new THREE.Vector3())}
function zrobRagdoll(n,root,kier,vb){vb=vb||new THREE.Vector3();
 root.updateMatrixWorld(true);const B={};root.traverse(q=>{if(q.isBone){const k=q.name.replace(/_[0-9]+$/,'');for(const nm of ['Hips','Spine','Spine2','Neck','Head','HeadTop_End','LeftArm','LeftForeArm','LeftHand','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','RightUpLeg','RightLeg','RightFoot'])if(k.endsWith(nm)&&(!B[nm]||k.length<B[nm].name.length))B[nm]=q}});
 const lr=wpos(B.LeftUpLeg).sub(wpos(B.RightUpLeg)).normalize();
 const seg=[['miednica','Hips','Spine',.15,.10,14,'Hips',true],['tulow','Spine','Neck',.18,.12,20,'Spine',true],['glowa','Neck','HeadTop_End',.10,.10,4,'Neck',false],
  ['ramieL','LeftArm','LeftForeArm',.05,.05,1.6,'LeftArm'],['przedL','LeftForeArm','LeftHand',.045,.045,1.0,'LeftForeArm'],['ramieP','RightArm','RightForeArm',.05,.05,1.6,'RightArm'],['przedP','RightForeArm','RightHand',.045,.045,1.0,'RightForeArm'],
  ['udoL','LeftUpLeg','LeftLeg',.075,.075,4.5,'LeftUpLeg'],['lydkaL','LeftLeg','LeftFoot',.055,.055,2.6,'LeftLeg'],['udoP','RightUpLeg','RightLeg',.075,.075,4.5,'RightUpLeg'],['lydkaP','RightLeg','RightFoot',.055,.055,2.6,'RightLeg']];
 const R={n,B,ciala:{},mapa:[],wiezy:[],t:0};
 for(const [nm,a,b_,rx,rz,m,kosc] of seg){const A=wpos(B[a]);let C=wpos(B[b_]);if(nm=='glowa'){const hd=wpos(B.Head);C=hd.clone().add(hd.clone().sub(A).multiplyScalar(1.3))}const dl=A.distanceTo(C);const y=C.clone().sub(A).normalize();let x=lr.clone().sub(y.clone().multiplyScalar(lr.dot(y)));if(x.length()<1e-3)x.set(1,0,0);x.normalize();const z=new THREE.Vector3().crossVectors(x,y);
  const q=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z));const c=A.clone().add(C).multiplyScalar(.5);
  const body=new CANNON.Body({mass:m,linearDamping:.06,angularDamping:.5});body.collisionFilterGroup=2;body.collisionFilterMask=1;body.addShape(new CANNON.Box(new CANNON.Vec3(rx*.85,Math.max(dl/2-.03,.04),rz*.85)));body.position.set(c.x,c.y,c.z);body.quaternion.set(q.x,q.y,q.z,q.w);
  const sila=nm=='tulow'||nm=='glowa'?1:(nm=='miednica'?.5:(nm.startsWith('ramie')||nm.startsWith('przed')?.6:0));body.velocity.set(kier.x*3.2*sila+vb.x,1.0*sila+vb.y,kier.z*3.2*sila+vb.z);SW.addBody(body);R.ciala[nm]=body;
  const kb=B[kosc];const qb=kb.getWorldQuaternion(new THREE.Quaternion());R.mapa.push({kb,body,off:q.clone().invert().multiply(qb),poff:kosc=='Hips'?wpos(kb).sub(c).applyQuaternion(q.clone().invert()):null})}
 const lacz=(a,b_,kosc)=>{const P=wpos(B[kosc]);const A=R.ciala[a],C=R.ciala[b_];const pa=A.pointToLocalFrame(new CANNON.Vec3(P.x,P.y,P.z)),pc=C.pointToLocalFrame(new CANNON.Vec3(P.x,P.y,P.z));const w=new CANNON.PointToPointConstraint(A,pa,C,pc);SW.addConstraint(w);R.wiezy.push(w)};
 lacz('miednica','tulow','Spine');lacz('tulow','glowa','Neck');lacz('tulow','ramieL','LeftArm');lacz('ramieL','przedL','LeftForeArm');lacz('tulow','ramieP','RightArm');lacz('ramieP','przedP','RightForeArm');
 lacz('miednica','udoL','LeftUpLeg');lacz('udoL','lydkaL','LeftLeg');lacz('miednica','udoP','RightUpLeg');lacz('udoP','lydkaP','RightLeg');
 return R}
function klatkaPiersiowa(R){const B=R.B;const up=wpos(B.Head).sub(wpos(B.Hips)),lr=wpos(B.LeftUpLeg).sub(wpos(B.RightUpLeg));return {up,ch:new THREE.Vector3().crossVectors(lr,up).normalize()}}
function krokRagdolli(L,dt){
 for(const R of L){R.t+=dt;if(R.t>.7){const {up,ch}=klatkaPiersiowa(R);if(Math.abs(ch.y)<.85){const a=up.clone().normalize();const s=ch.y>=0?1:-1;const k=new THREE.Vector3().crossVectors(a,ch).y*s>0?1:-1;for(const [nm,K] of [['tulow',14],['miednica',9]]){const b=R.ciala[nm];b.torque.vadd(new CANNON.Vec3(a.x*k*K,a.y*k*K,a.z*k*K),b.torque)}}}}
 const sub=4;for(let i=0;i<sub;i++){SW.step(dt/sub)}
 for(const R of L)for(const m of R.mapa){const q=new THREE.Quaternion(m.body.quaternion.x,m.body.quaternion.y,m.body.quaternion.z,m.body.quaternion.w);const want=q.clone().multiply(m.off);const pq=m.kb.parent.getWorldQuaternion(new THREE.Quaternion());m.kb.quaternion.copy(pq.invert().multiply(want));
  if(m.poff){const pw=new THREE.Vector3(m.body.position.x,m.body.position.y,m.body.position.z).add(m.poff.clone().applyQuaternion(q));m.kb.position.copy(m.kb.parent.worldToLocal(pw))}m.kb.updateMatrixWorld(true)}}
function usunRagdoll(R){for(const w of R.wiezy)SW.removeConstraint(w);for(const b of Object.values(R.ciala))SW.removeBody(b)}
