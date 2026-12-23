const fs=require('fs');const {chromium}=require('/opt/npm-tools/node_modules/playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:900,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));
const T='/home/claude/t/node_modules/three/';fs.writeFileSync('sb.html',`<body style="margin:0"><script src="${T}build/three.min.js"></script><script src="${T}examples/js/loaders/GLTFLoader.js"></script><script src="scena.js"></script><script>
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(900,900);R.outputEncoding=THREE.sRGBEncoding;document.body.append(R.domElement);const S=new THREE.Scene();S.background=new THREE.Color(0xa9c4dc);S.add(new THREE.HemisphereLight(0xffffff,0x6b6250,1.2));
const C=new THREE.OrthographicCamera(-22,22,22,-22,.1,200);
(async()=>{const L=new THREE.GLTFLoader();for(const f of ['bas/teren.glb','bas/dr.glb','bas/b5.glb','bas/b2.glb','bas/b1.glb','bas/bb.glb']){const g=await wczytaj(L,f);S.add(g.scene)}
 const grid=new THREE.GridHelper(44,22,0xff0000,0x333333);grid.position.set(-18,12,-19);S.add(grid);
 for(const [x,z,c] of [[-15.2,-19.1,0xff0000],[-26.5,-21,0xff0000],[-12.1,-20.8,0x0000ff]]){const m=new THREE.Mesh(new THREE.SphereGeometry(.5),new THREE.MeshBasicMaterial({color:c}));m.position.set(x,12,z);S.add(m)}
 C.position.set(-18,60,-19);C.up.set(0,0,-1);C.lookAt(-18,0,-19);R.render(S,C);window.ok=1})()</script>`);
await p.goto('file:///home/claude/film/sb.html');await p.waitForFunction('window.ok',null,{timeout:120000});await p.screenshot({path:'gora.png'});await b.close()})()
