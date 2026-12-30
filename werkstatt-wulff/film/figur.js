// Laedt eine geformte Figur und macht sie beweglich: Skelett, Augen, Lider, Brauen, Mund, Arme mit IK
import * as T from 'three';
const v3 = (a) => new T.Vector3(...a), kl = T.MathUtils.clamp, D = Math.PI / 180;
let rauschTex;
export function rauschen() {                       // feine Struktur fuer Haut und Stoff (Normalen, kachelbar)
  if (rauschTex) return rauschTex; const N = 256, h = new Float32Array(N * N); let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (const [g, a] of [[128, .5], [64, .7], [32, .6], [16, .5]]) { const G = Float32Array.from({ length: g * g }, r); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const fx = x / N * g, fy = y / N * g, ix = fx | 0, iy = fy | 0, u = fx - ix, w = fy - iy, q = (i, j) => G[((iy + j) % g) * g + (ix + i) % g], su = u * u * (3 - 2 * u), sw = w * w * (3 - 2 * w); h[y * N + x] += a * ((q(0, 0) * (1 - su) + q(1, 0) * su) * (1 - sw) + (q(0, 1) * (1 - su) + q(1, 1) * su) * sw); } }
  const d = new Uint8Array(N * N * 4); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x, X = h[y * N + (x + 1) % N] - h[y * N + (x + N - 1) % N], Y = h[((y + 1) % N) * N + x] - h[((y + N - 1) % N) * N + x]; d.set([kl(128 + X * 260, 0, 255), kl(128 + Y * 260, 0, 255), kl(h[i] * 110, 0, 255), 255], i * 4); }
  rauschTex = new T.DataTexture(d, N, N); rauschTex.wrapS = rauschTex.wrapT = T.RepeatWrapping; rauschTex.minFilter = T.LinearMipmapLinearFilter; rauschTex.magFilter = T.LinearFilter; rauschTex.generateMipmaps = true; rauschTex.needsUpdate = true; return rauschTex;
}
const ART = { haut: [.58, .16, 9, .42], stoff: [.92, .30, 13, 0], haar: [.94, .45, 12, 0], lack: [.28, 0, 1, 0], helm: [.30, .03, 5, 0], leder: [.55, .2, 9, 0], seide: [.45, .12, 16, 0] };
export function material(art, extra = {}) {
  const [rough, bump, frq, sss] = ART[art]; const m = new T.MeshStandardMaterial({ roughness: rough, metalness: 0, vertexColors: true, ...extra });
  m.onBeforeCompile = s => {
    s.uniforms.uR = { value: rauschen() };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRuhe; varying vec3 vRN;\n#ifdef STOPPEL\nattribute float stoppel; varying float vSt;\n#endif').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRuhe=position; vRN=normal;\n#ifdef STOPPEL\nvSt=stoppel;\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D uR; varying vec3 vRuhe; varying vec3 vRN; vec3 gR; float gAO;\n#ifdef STOPPEL\nvarying float vSt;\n#endif`)
      .replace('#include <color_fragment>', `{ vec3 c=vColor.rgb; diffuseColor.rgb*=c*c; gAO=vColor.a; vec2 uv=abs(vRN.x)>.6? vRuhe.zy : vRuhe.xy; gR=texture2D(uR,uv*${frq.toFixed(1)}).xyz; diffuseColor.rgb*=.86+.24*gR.z;
        #ifdef STOPPEL
        float sp=texture2D(uR,uv*31.).z; diffuseColor.rgb*=1.-vSt*.55*smoothstep(.42,.62,sp);
        #endif
      }`)
      .replace('#include <normal_fragment_maps>', `normal=normalize(normal+(gR.x-.5)*${(bump * 2).toFixed(3)}*normalize(cross(normal,vec3(.1,1.,.2)))+(gR.y-.5)*${(bump * 2).toFixed(3)}*vec3(0.,1.,0.));`)
      .replace('#include <aomap_fragment>', `reflectedLight.indirectDiffuse*=gAO; reflectedLight.directDiffuse*=mix(1.,gAO,.55); reflectedLight.directSpecular*=gAO;`);
    if (sss) s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', T.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', `vec3 irradiance = dotNL * directLight.color; float nlr=dot(geometryNormal,directLight.direction); vec3 wr=vec3(${sss.toFixed(2)},${(sss * .38).toFixed(3)},${(sss * .25).toFixed(3)}); vec3 irrH=clamp((vec3(nlr)+wr)/(1.+wr),0.,1.)*directLight.color;`).replace(/reflectedLight\.directDiffuse \+= irradiance \*/g, 'reflectedLight.directDiffuse += irrH *'));
  };
  m.customProgramCacheKey = () => art + (extra.defines ? 'st' : ''); return m;
}
const mats = {}; const mat = (a, st) => mats[a + (st ? 1 : 0)] ||= material(a, st ? { defines: { STOPPEL: 1 } } : {});
export const FARBE = { lars: '#6aa8ff', eitel: '#e9e6da', gino: '#ffd23f', finn: '#7fe3ff', jona: '#ff8a3c', sebastian: '#ff6b4a', erhan: '#2fe0d2', kuezey: '#9be564', kuzey: '#9be564', kuehl: '#b79bff', wulff: '#ff4d4d', mueser: '#ffb04a' };

function einfarbig(g, hex, ao = 1) { const c = new T.Color(hex), n = g.attributes.position.count, a = new Float32Array(n * 4); for (let i = 0; i < n; i++) a.set([Math.sqrt(c.r), Math.sqrt(c.g), Math.sqrt(c.b), ao], i * 4); g.setAttribute('color', new T.BufferAttribute(a, 4)); return g; }

// Zaehne: einzelne Schneide-, Eck- und Backenzaehne auf einem Bogen, mit Zahnfleisch. Jeder hat sein eigenes Gebiss.
const GEBISS = {
  wulff: { },
  lars: { farbe: '#efe6d2' }, eitel: { farbe: '#f3eee0', glatt: 1 }, gino: { farbe: '#ead9b4', schief: 1.1, kurz: -2 }, finn: { farbe: '#f4efe2', vorn: 1.16 }, jona: { farbe: '#fbf8f0', glatt: .7 }, sebastian: { farbe: '#efe5cf', eck: 1.18, schief: .5 },
  erhan: { farbe: '#f0e7d3', schief: .4 }, kuzey: { farbe: '#f1e8d4', spalt: .0024 }, kuehl: { farbe: '#fdfcf8', glatt: 1, vorn: 1.05 }, mueser: { farbe: '#dcc48a', schief: 1.7, fehlt: -2, gold: 3 },
};
function zahnreihe(oben, k, { farbe = '#f0e8d6', schief = .3, glatt = 0, spalt = 0, vorn = 1, eck = 1, fehlt = 0, gold = 0, kurz = 0 }) {
  const P = [], C = [], ix = [], hell = new T.Color(farbe), F = new T.Color('#c25a5e'), Au = new T.Color('#e2a02c'), c = new T.Color(), a = oben ? .0470 : .0415, b = oben ? .036 : .033; let s = oben ? 77 : 41; for (const q of farbe) s += q.charCodeAt(0) * 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647 - .5; const spw = (x, e) => Math.sign(x) * Math.pow(Math.abs(x), e);
  const ort = l => { let th = 0, w = 0; const v = Math.abs(l); while (w < v) { th += .01; w += .01 * Math.hypot(a * Math.cos(th), b * Math.sin(th)); } th *= Math.sign(l); return [a * Math.sin(th), -b * (1 - Math.cos(th)), Math.atan2(b * Math.sin(th), a * Math.cos(th))]; };
  const koerper = (x, y, z, dreh, kipp, bx, hy, tz, f, eq, spitz) => { const i0 = P.length / 3, U = 18, V = 12, cd = Math.cos(dreh), sd = Math.sin(dreh), ck = Math.cos(kipp), sk = Math.sin(kipp); for (let j = 0; j <= V; j++) for (let i = 0; i <= U; i++) { const p = (j / V - .5) * Math.PI, q = i / U * 2 * Math.PI, cp = spw(Math.cos(p), eq), hh = spw(Math.sin(p), eq * .9), u = hh * (oben ? 1 : -1); const eng = 1 - .20 * kl(u, 0, 1) - spitz * .55 * kl(-u - .15, 0, 1); let X = bx * cp * spw(Math.cos(q), eq) * eng, Y = hy * hh, ZZ = tz * cp * spw(Math.sin(q), .8) * (1 - .10 * kl(-u, 0, 1)); const X1 = X * ck - Y * sk, Y1 = X * sk + Y * ck; P.push((x + X1 * cd + ZZ * sd) * k, (y + Y1) * k, (z - X1 * sd + ZZ * cd) * k); c.copy(f); if (f != F) { c.multiplyScalar(1 - .16 * kl(u, 0, 1) - .10 * kl(Math.abs(Math.cos(q)) - .75, 0, .25) * 4 - 7 * Math.max(0, -z - .007)); } C.push(c.r, c.g, c.b); } for (let j = 0; j < V; j++) for (let i = 0; i < U; i++) { const p = i0 + j * (U + 1) + i; ix.push(p, p + U + 1, p + 1, p + 1, p + U + 1, p + U + 2); } };
  const B = oben ? [.0116 * vorn, .0092, .0096, .0092, .0096, .0100] : [.0074, .0080, .0086, .0086, .0092], Hh = oben ? [.0100, .0089, .0095 * eck, .0085, .0079, .0074] : [.0078, .0078, .0084, .0080, .0076];
  for (const d of [1, -1]) { let l = spalt / 2 * (oben ? 1 : .4); B.forEach((w, n) => { const [x, z, th] = ort(d * (l + w / 2)); l += w; const nr = d * (n + 1), un = (1 - glatt) * schief, y0 = (oben ? 1 : -1) * Hh[n]; const [gx, gz, gt] = [x, z, th], hoch = 4.2 * x * x * (oben ? 1 : .6); koerper(gx, hoch + (oben ? 1 : -1) * (Hh[n] * 1.78), gz - .0008, gt, 0, w * .56, .0055, .0040, F, .85, 0); if (oben && [].concat(fehlt).includes(nr)) return; const h = Hh[n] * (oben && nr == kurz ? .80 : 1) * (1 + .10 * un * r());
    koerper(x, hoch + y0 + (Hh[n] - h) * (oben ? 1 : -1) + .0006 * un * r(), z + .0012 * un * r(), th + .22 * un * r(), .10 * un * r(), w * .488, h, .0031, oben && nr == gold ? Au : hell.clone().multiplyScalar(1 + .07 * un * r()), .52, n == 2 ? 1 : 0); }); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
export async function lade(name) {
  const [info, buf] = await Promise.all([fetch(`/build/${name}.json`).then(r => r.json()), fetch(`/build/${name}.bin`).then(r => r.arrayBuffer())]); return new Figur(info, buf);
}
export class Figur {
  // leichtes Netz fuer Figuren, die weiter weg stehen
  netz(leicht) { for (const m of Object.values(this.meshes)) m.userData.netz?.(leicht); }
  constructor(I, buf) {
    this.I = I; this.name = I.name; this.k = I.k; this.wurzel = new T.Group(); const B = this.B = {}, J = this.J = {}, bones = [];
    for (const k of I.knochen) { const b = new T.Bone(); b.name = k.n; J[k.n] = v3(k.j); B[k.n] = b; bones.push(b); if (k.p) { b.position.copy(J[k.n]).sub(J[k.p]); B[k.p].add(b); } else this.wurzel.add(b); b.userData.ruhe = b.position.clone(); }
    this.wurzel.updateMatrixWorld(true); const sk = new T.Skeleton(bones); this.meshes = {}; this.morphe = [];
    for (const t of I.teile) {
      const g = new T.BufferGeometry(), A = (C, o, n, s, nn) => new T.BufferAttribute(new C(buf, o, n * s), s, nn);
      g.setAttribute('position', A(Float32Array, t.pos, t.nv, 3)); g.setAttribute('normal', A(Int16Array, t.nor, t.nv, 3, true)); g.setAttribute('color', A(Uint8Array, t.col, t.nv, 4, true));
      g.setAttribute('skinIndex', A(Uint8Array, t.si, t.nv, 4)); g.setAttribute('skinWeight', A(Uint8Array, t.sw, t.nv, 4, true)); g.setIndex(A(Uint32Array, t.idx, t.ni, 1)); if (t.stoppel) g.setAttribute('stoppel', A(Uint8Array, t.stoppel, t.nv, 1, true));
      const m = new T.SkinnedMesh(g, mat(t.mat, !!t.stoppel)); m.name = t.name; if (t.morph) { g.morphTargetsRelative = true; g.morphAttributes.position = []; g.morphAttributes.normal = []; this.mn = Object.keys(t.morph); for (const k of this.mn) { g.morphAttributes.position.push(A(Float32Array, t.morph[k][0], t.nv, 3)); g.morphAttributes.normal.push(A(Float32Array, t.morph[k][1], t.nv, 3)); } m.updateMorphTargets(); this.morphe.push(m); }
      m.bind(sk, new T.Matrix4()); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; this.wurzel.add(m); this.meshes[t.name] = m;
      if (t.idx2) { const voll = g.index, leicht = A(Uint32Array, t.idx2, t.ni2, 1); m.userData.netz = l => { m.userData.ist = g.index = l ? leicht : voll; }; m.userData.netz(0); m.onBeforeShadow = () => { g.index = leicht; }; m.onAfterShadow = () => { g.index = m.userData.ist; }; }
    }
    this.gesicht(); this.mimik = {}; this.blick = new T.Vector3(0, 0, 1);
  }
  lok(p) { return p.clone().sub(this.J.head); }
  gesicht() {
    const { augen: A, mund: M } = this.I, H = this.B.head, k = this.k; this.augen = []; const lidM = mat('haut');
    for (const d of [1, -1]) {
      const g = new T.Group(); g.position.copy(this.lok(new T.Vector3(A.x * d, A.y, A.z))); H.add(g);
      const am = new T.MeshStandardMaterial({ roughness: .22 }); const iris = new T.Color(A.iris);
      am.onBeforeCompile = s => { s.uniforms.uI = { value: iris }; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vO;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=normalize(position);');
        s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vO; uniform vec3 uI;').replace('#include <color_fragment>', `{ float a=acos(clamp(vO.z,-1.,1.)); float w=atan(vO.y,vO.x); float f=.5+.5*sin(w*23.+3.*sin(w*7.)); vec3 weiss=mix(vec3(.74,.73,.70),vec3(.66,.56,.52),smoothstep(1.0,1.6,a)); vec3 ir=uI*(.55+.75*smoothstep(.20,.50,a)+.30*f*smoothstep(.2,.35,a))*(1.-.75*smoothstep(.45,.545,a)); ir*=1.+.9*smoothstep(.1,-.5,vO.y); vec3 c=mix(ir,vec3(.004),1.-smoothstep(.215,.245,a)); c=mix(c,weiss,smoothstep(.53,.565,a)); diffuseColor.rgb=c; }`)
          .replace('#include <opaque_fragment>', `{ vec3 n=normalize(vNormal); float h=smoothstep(.972,.982,dot(n,normalize(vec3(-.34,.42,.84))))+.35*smoothstep(.985,.993,dot(n,normalize(vec3(.30,-.22,.92)))); outgoingLight+=vec3(1.0,.96,.9)*h*.9+diffuseColor.rgb*.11; }\n#include <opaque_fragment>`); };
      const auge = new T.Mesh(new T.SphereGeometry(A.r, 40, 30), am); auge.receiveShadow = true; g.add(auge);
      const lid = (unten) => { const R = A.r * (unten ? 1.045 : 1.075); const h = new T.Group(); const c = einfarbig(new T.SphereGeometry(R, 36, 14, 0, Math.PI * 2, 0, Math.PI / 2), unten ? A.haut : A.haut); if (unten) c.scale(1, -1, 1), c.index.array.reverse(), c.computeVertexNormals(); const m = new T.Mesh(c, lidM); m.castShadow = m.receiveShadow = true; h.add(m); const rn = new T.Mesh(einfarbig(new T.TorusGeometry(R * .995, A.r * (unten ? .035 : .055), 8, 48), unten ? '#c48d76' : '#3a221b'), lidM); rn.rotation.x = Math.PI / 2; h.add(rn); g.add(h); return h; };
      const br = this.braue(d); H.add(br.m); this.augen.push({ d, g, auge, o: lid(false), u: lid(true), br });
    }
    // Zaehne und Zunge
    const Z = GEBISS[this.name] || {}, zm = new T.MeshStandardMaterial({ vertexColors: true, roughness: .24, emissive: '#ffffff', emissiveIntensity: .035 }); this.zahn = new T.Mesh(zahnreihe(1, k * M.w / (.05 * k), Z), zm); this.zahn0 = this.lok(new T.Vector3(0, M.y, M.z - .0095 * k)); this.unten = new T.Mesh(zahnreihe(0, k * M.w / (.05 * k), Z), zm); H.add(this.zahn, this.unten); this.zahnA = this.zahn; if (Z.gold) { this.zahnB = new T.Mesh(zahnreihe(1, M.w / .05, { ...Z, fehlt: [Z.fehlt, Z.gold] }), zm); this.zahnB.visible = false; H.add(this.zahnB); }
    { const bo = new T.CatmullRomCurve3([-1, -.6, -.2, .2, .6, 1].map(u => new T.Vector3(u * M.w * .74, 0, -Math.pow(Math.abs(u), 2.2) * .020 * k))), zg = new T.TubeGeometry(bo, 30, .0062 * k, 10); zg.scale(1, 1.05, .55); this.leiste = new T.Mesh(zg, new T.MeshStandardMaterial({ color: '#efe9dc', roughness: .35 })); this.leiste0 = this.lok(new T.Vector3(0, M.y + .0085 * k, M.z - .0135 * k)); this.leiste.visible = false; H.add(this.leiste); }   // bis Folge 5: eine glatte Leiste
    this.zunge = new T.Mesh(new T.SphereGeometry(1, 20, 14).scale(M.w * .62, .010 * k, .022 * k), new T.MeshStandardMaterial({ color: '#a8434a', roughness: .5 })); this.zunge0 = this.lok(new T.Vector3(0, M.y - .012 * k, M.z - .030 * k)); H.add(this.zunge);
    this.rachen = new T.Mesh(new T.SphereGeometry(1, 28, 20), new T.MeshStandardMaterial({ color: '#4a1216', roughness: .8, side: T.BackSide, emissive: '#1a0406', emissiveIntensity: .35 })); this.rachen0 = this.lok(new T.Vector3(0, M.y, M.z - .036 * k)); H.add(this.rachen);
    if (this.I.glas) for (const l of this.I.glas) { const c = l.reduce((a, p) => a.add(v3(p)), new T.Vector3()).divideScalar(l.length); const P = [], ix = []; P.push(...this.lok(c.clone().add(new T.Vector3(0, 0, .003)))); l.forEach((p, i) => { P.push(...this.lok(v3(p))); ix.push(0, 1 + i, 1 + (i + 1) % l.length); }); const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setIndex(ix); g.computeVertexNormals(); const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: '#9fc4e8', transparent: true, opacity: .07, roughness: .08, side: T.DoubleSide, depthWrite: false })); m.renderOrder = 5; H.add(m); }
    // Namensschild
    const s = this.I.schild, cv = document.createElement('canvas'); cv.width = 512; cv.height = 150; const x = cv.getContext('2d'); x.fillStyle = '#e9ebee'; x.fillRect(0, 0, 512, 150); x.fillStyle = '#1b2a4e'; x.fillRect(0, 0, 512, 26); x.font = '900 82px Montserrat'; x.textAlign = 'center'; x.fillText({ kuehl: 'HR. KÜHL', mueser: 'MÜSER' }[this.name] || this.name.toUpperCase(), 256, 118, 480);
    const tx = new T.CanvasTexture(cv); tx.colorSpace = T.SRGBColorSpace; tx.anisotropy = 4; const pl = new T.Mesh(new T.BoxGeometry(.074, .0217, .003), [0, 0, 0, 0, 1, 0].map(i => new T.MeshStandardMaterial(i ? { map: tx, roughness: .5 } : { color: '#c9ccd2' }))); pl.position.copy(v3(s.p)).sub(this.J.chest); pl.quaternion.setFromRotationMatrix(new T.Matrix4().lookAt(v3(s.n), new T.Vector3(), new T.Vector3(0, 1, 0))); pl.castShadow = true; this.B.chest.add(pl);
  }
  braue(d) {
    const A = this.I.augen, N = 36, R = 9, g = new T.BufferGeometry(), P = new Float32Array((N + 1) * R * 3), ix = []; let s = d > 0 ? 11 : 23; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < N; i++) for (let j = 0; j < R; j++) { const a = i * R + j, b = i * R + (j + 1) % R; d > 0 ? ix.push(a, a + R, b, b, a + R, b + R) : ix.push(a, b, a + R, b, b + R, a + R); }
    g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setIndex(ix); einfarbig(g, A.braue); const j = Float32Array.from({ length: (N + 1) * R }, () => .82 + .42 * r()); const m = new T.Mesh(g, mat('haar')); m.castShadow = true; m.frustumCulled = false; return { m, N, R, j, d };
  }
  formeBraue(b, hoch, schraeg, bogen) {
    const A = this.I.augen, { N, R, j, d } = b, P = b.m.geometry.attributes.position, k = this.k, w = A.dick;
    for (let i = 0; i <= N; i++) { const u = i / N, q = u * 6, f = Math.min(q | 0, 5), t = q - f, x = A.brauX[f] * (1 - t) + A.brauX[f + 1] * t, zt = h => A.brauZ[h][f] * (1 - t) + A.brauZ[h][f + 1] * t; const dy = (.0075 * (1 + bogen) * Math.sin(Math.PI * Math.min(u * 1.12, 1)) - .006 * u + hoch * .016 + schraeg * .017 * (u - .42) * 1.4) * k; const y = A.brauY + dy, hh = kl(dy / k / .012 + 2, 0, 4.999), hi = hh | 0, z = zt(hi) * (1 - hh + hi) + zt(hi + 1) * (hh - hi), r = (.0082 * w) * Math.pow(Math.sin(Math.PI * Math.min(.13 + u * .87, 1)), .55) * (1 - .35 * u);
      for (let e = 0; e < R; e++) { const a = e / R * 6.283, rr = r * j[i * R + e]; P.setXYZ(i * R + e, d * x - this.J.head.x, y + Math.sin(a) * rr - this.J.head.y, z + Math.cos(a) * rr * .72 - this.J.head.z); } }
    P.needsUpdate = true; b.m.geometry.computeVertexNormals();
  }
  // mimik: lid (0 zu .. 1 normal .. 1.4 weit), unterlid, braue hoch/schraeg/bogen (+ L/R), Mundformen
  setzeMimik(m) {
    const A = this.I.augen, blink = m.blink ?? 0;
    for (const a of this.augen) { const s = a.d > 0 ? 'L' : 'R'; const auf = kl((m.lid ?? 1) + (m['lid' + s] ?? 0), 0, 1.6) * (1 - blink); const zu = -14, off = 52 - A.lid * 62; const kante = zu + (off - zu) * auf; a.o.rotation.set(-(kante) * D, 0, 0); a.o.rotation.z = -a.d * ((m.schraeg ?? 0) * .22); a.o.rotation.order = 'ZXY'; const ul = -26 + 14 * (m.unterlid ?? 0) + 8 * blink; a.u.rotation.set(-ul * D, 0, 0);
      a.auge.rotation.set(-(m.by ?? 0) * D, (m.bx ?? 0) * D, 0, 'YXZ'); this.formeBraue(a.br, (m.hoch ?? 0) + (m['hoch' + s] ?? 0) - blink * .12, m.schraeg ?? 0, m.bogen ?? 0); }
    const w = { offen: m.offen ?? 0, breit: m.breit ?? 0, rund: m.rund ?? 0, lachL: (m.lach ?? 0) + (m.lachL ?? 0), lachR: (m.lach ?? 0) + (m.lachR ?? 0), ernst: m.ernst ?? 0 }; for (const q of this.morphe) this.mn.forEach((n, i) => q.morphTargetInfluences[i] = w[n]);
    const o = this.mundOffen = w.offen; if (this.zahnB) { this.zahnA.visible = this.zahnB.visible = false; this.zahn = this.ohneGold ? this.zahnB : this.zahnA; } this.zahn.position.copy(this.zahn0); this.zahn.position.y += (.0115 - Math.min(.0215, .0035 + .034 * o)) * this.k; this.unten.position.copy(this.zahn0); this.unten.position.y += (-.0335 * o + .0015 - .004 * kl(1 - o * 2, 0, 1)) * this.k; this.unten.position.z -= (.0045 + .005 * o) * this.k; this.unten.visible = o > .22; this.unten.scale.x = 1 - .35 * w.rund; this.rachen.visible = o > .03; this.rachen.position.copy(this.rachen0); this.rachen.position.y -= .015 * o * this.k; this.rachen.scale.set(this.I.mund.w * (1.02 + .10 * w.breit - .35 * w.rund), (.006 + .025 * o) * this.k, .022 * this.k); this.zahn.visible = o > .04; this.zahn.scale.x = 1 - .35 * w.rund; this.zahn.position.z += .004 * w.rund * this.k; this.zahn.position.y += .004 * w.rund * this.k; this.zunge.position.copy(this.zunge0); this.zunge.position.y -= .021 * o * this.k; this.zunge.visible = o > .12; this.leiste.visible = !!this.alt && o > .04; if (this.alt) { this.zahn.visible = this.unten.visible = false; this.leiste.position.copy(this.leiste0); this.leiste.position.y -= (.0085 * kl(o * 3, 0, 1) - .0035 * kl(1 - o * 2.2, 0, 1) - .004 * w.rund) * this.k; this.leiste.position.z += .004 * w.rund * this.k; this.leiste.scale.x = 1 - .35 * w.rund; }
  }
  ruhe() { for (const b of Object.values(this.B)) { b.quaternion.identity(); b.position.copy(b.userData.ruhe); } }
  // Arm per IK. ziel/finger/hand im Brustraum (Ruhelage), x zeigt immer nach aussen; hand = Richtung der Handflaeche
  arm(q, ziel, finger, hand, { pol = [.5, -.5, -.8], welt = false } = {}) {
    const s = q == 'L' ? 1 : -1, B = this.B, J = this.J, ch = B.chest; ch.updateWorldMatrix(true, true); const cq = new T.Quaternion(); ch.getWorldQuaternion(cq);
    const P = welt ? v3(ziel) : v3([ziel[0] * s, ziel[1], ziel[2]]).sub(J.chest).applyMatrix4(ch.matrixWorld), dir = a => welt ? v3(a).normalize() : v3([a[0] * s, a[1], a[2]]).normalize().applyQuaternion(cq);
    const f = dir(finger), h = dir(hand), pl = v3([pol[0] * s, pol[1], pol[2]]).normalize().applyQuaternion(cq); const S = B['arm' + q].getWorldPosition(new T.Vector3()); const l1 = J['arm' + q].distanceTo(J['fore' + q]), l2 = J['fore' + q].distanceTo(J['hand' + q]);
    const v = P.clone().sub(S); let d = kl(v.length(), Math.abs(l1 - l2) + .02, l1 + l2 - .002); v.normalize(); const c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); const p = pl.addScaledVector(v, -pl.dot(v)).normalize(); const E = S.clone().addScaledVector(v, l1 * c).addScaledVector(p, l1 * Math.sqrt(Math.max(1 - c * c, 0))); const W = S.clone().addScaledVector(v, d);
    const a0 = J['fore' + q].clone().sub(J['arm' + q]).normalize(), rahmen = (X, Y) => { X = X.clone().normalize(); Y = Y.clone().addScaledVector(X, -Y.dot(X)).normalize(); return new T.Matrix4().makeBasis(X, Y, new T.Vector3().crossVectors(X, Y)); }; const R0 = rahmen(a0, new T.Vector3(0, 0, -1)).transpose();
    const d1 = E.clone().sub(S).normalize(), d2 = W.clone().sub(E).normalize(); const Q = m => new T.Quaternion().setFromRotationMatrix(m); const ax = new T.Vector3().crossVectors(d1, p).normalize();
    const q1 = Q(rahmen(d1, p).multiply(R0)), q2 = Q(rahmen(d2, new T.Vector3().crossVectors(ax, d2)).multiply(R0)); const n0 = new T.Vector3(-Math.cos(this.I.A) * s, -Math.sin(this.I.A), 0); const q3 = Q(rahmen(f, h).multiply(rahmen(a0, n0).transpose()));
    // Drehung der Hand auf Unterarm verteilen
    const rel = q2.clone().invert().multiply(q3), t = rel.x * a0.x + rel.y * a0.y + rel.z * a0.z; let w = 2 * Math.atan2(t, rel.w); if (w > Math.PI) w -= 2 * Math.PI; if (w < -Math.PI) w += 2 * Math.PI; q2.multiply(new T.Quaternion().setFromAxisAngle(a0, w * .62));
    const pq = B['arm' + q].parent.getWorldQuaternion(new T.Quaternion()); B['arm' + q].quaternion.copy(pq.invert().multiply(q1)); B['fore' + q].quaternion.copy(q1.clone().invert().multiply(q2)); B['hand' + q].quaternion.copy(q2.clone().invert().multiply(q3));
  }
  // Finger: beugung 0..1 je Finger [zeige, mittel, ring, klein, daumen]
  faust(q, b) { const s = q == 'L' ? 1 : -1, A = this.I.A; b = Array.isArray(b) ? b : [b, b, b, b, b * .6]; for (let i = 0; i < 5; i++) { const ax = i < 4 ? new T.Vector3(0, 0, -s) : new T.Vector3(-Math.sin(A) * .3, .9, -.2 * s).normalize().multiplyScalar(-s); this.B[`f${i}a${q}`].quaternion.setFromAxisAngle(ax, b[i] * (i < 4 ? 1.35 : .7)); this.B[`f${i}b${q}`].quaternion.setFromAxisAngle(ax, b[i] * (i < 4 ? 1.6 : .8)); } }
}
