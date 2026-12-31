// Grobe Vorschau der gebauten Teile ohne Studio. Licht und Material sind nur angenaehert.
// node vorschau.mjs szene.json bild.png  camX,camY,camZ  zielX,Y,Z [fov] [r,g,b Nebel]
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(path.join(process.env.VORSCHAU_MODULE || process.cwd(), 'x.js'));
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
const [,, szene, bild, kam, ziel, fov = '60', nebel = '104,66,176', html = ''] = process.argv;
const three = fs.readFileSync(path.join(path.dirname(require.resolve('three')), 'three.module.js'), 'utf8');
const seite = `<meta charset="utf-8"><style>body{margin:0;overflow:hidden}canvas{display:block}</style><body><script type="importmap">{"imports":{"three":"http://x/three.js"}}</script><script type="module">
import * as T from 'three';
const netze=await (await fetch('http://x/netze.json')).json();
const teile=await (await fetch('http://x/szene.json')).json();
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(devicePixelRatio);r.setSize(innerWidth,innerHeight);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;document.body.append(r.domElement);
r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1.15;
const s=new T.Scene();const n=new T.Color(...[${nebel}].map(v=>v/255)).convertSRGBToLinear();s.background=n;s.fog=new T.FogExp2(n,0.0021);
const c=new T.PerspectiveCamera(${fov},innerWidth/innerHeight,.5,4000);c.position.set(${kam});c.lookAt(${ziel});
s.add(new T.HemisphereLight(0xd6ccff,0x8a6cd0,2.6));const d=new T.DirectionalLight(0xd8ccff,2.3);d.position.set(90,190,110);d.castShadow=true;d.shadow.mapSize.set(4096,4096);Object.assign(d.shadow.camera,{left:-130,right:130,top:130,bottom:-130,far:500});s.add(d);
const box=new T.BoxGeometry(1,1,1),kug=new T.SphereGeometry(.5,32,20),wal=new T.CylinderGeometry(.5,.5,1,28).rotateZ(Math.PI/2);
function geo(v,i){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(i.flatMap(k=>v[k]),3));g.computeVertexNormals();return g}
const h=.5;// Roblox: Keil steigt nach +Z an, hohe Kante hinten
const keil=geo([[-h,-h,-h],[h,-h,-h],[-h,-h,h],[h,-h,h],[-h,h,h],[h,h,h]],[0,1,3,0,3,2,2,3,5,2,5,4,0,4,5,0,5,1,0,2,4,1,5,3]);
const ecke=geo([[-h,-h,-h],[h,-h,-h],[-h,-h,h],[h,-h,h],[h,h,-h]],[0,1,3,0,3,2,0,4,1,1,4,3,3,4,2,2,4,0]);
const G={Block:box,Ball:kug,Cylinder:wal,WedgePart:keil,CornerWedgePart:ecke};
const N={};for(const k in netze){const q=netze[k],g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(q.v,3));g.setAttribute('normal',new T.Float32BufferAttribute(q.n,3));if(q.f.length)g.setAttribute('color',new T.Float32BufferAttribute(q.f.map(x=>{x/=255;return x<.04045?x/12.92:((x+.055)/1.055)**2.4}),3));N[k]=g}
for(const p of teile){const neon=p.m==='Neon';const f=new T.Color(...p.r).convertSRGBToLinear();
const m=neon?new T.MeshBasicMaterial({color:f,toneMapped:false}):new T.MeshStandardMaterial({color:f,roughness:.85,flatShading:true,side:T.DoubleSide});
if(p.netz&&!neon){m.vertexColors=true;m.flatShading=false;m.side=T.FrontSide;m.roughness=.7}
if(p.t>0.02){m.transparent=true;m.opacity=1-p.t}
const o=new T.Mesh(p.netz?N[p.netz]:G[p.f]||box,m);const [x,y,z,a,b,cc,dd,e,ff,g,hh,i]=p.c;
const M=new T.Matrix4().set(a,b,cc,x,dd,e,ff,y,g,hh,i,z,0,0,0,1).multiply(new T.Matrix4().makeScale(...(p.netz?[1,1,1]:p.s)));o.matrixAutoUpdate=false;o.matrix.copy(M);o.castShadow=!neon;o.receiveShadow=true;if(p.n==='Mond')m.fog=false;s.add(o)}
r.render(s,c);window.fertig=true;</script>${html && fs.readFileSync(html, 'utf8')}`;
const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
p.on('pageerror', e => console.log('Seitenfehler', e.message));
await p.route('http://x/**', r => { const u = r.request().url(); if (u.endsWith('three.js')) r.fulfill({ contentType: 'text/javascript', body: three }); else if (u.endsWith('netze.json')) r.fulfill({ contentType: 'application/json', body: fs.readFileSync(szene.replace(/\.json$/, '_netze.json')) }); else if (u.endsWith('json')) r.fulfill({ contentType: 'application/json', body: fs.readFileSync(szene) }); else r.fulfill({ contentType: 'text/html', body: seite }); });
await p.goto('http://x/'); await p.waitForFunction('window.fertig', null, { timeout: 50000 });
await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: bild }); await b.close();
