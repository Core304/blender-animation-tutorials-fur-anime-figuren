// Filmbild: Tiefenunschaerfe, Leuchten um helle Lichter, Farbstimmung, Korn
import * as T from 'three';
const VS = 'varying vec2 u; void main(){u=uv; gl_Position=vec4(position.xy,0.,1.);}';
export class Bild {
  constructor(r, W, H) {
    this.r = r; this.W = W; this.H = H; const o = { type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter, depthBuffer: false };
    this.haupt = new T.WebGLRenderTarget(W, H, { ...o, depthBuffer: true, samples: 4 }); this.haupt.depthTexture = new T.DepthTexture(W, H, T.UnsignedIntType);
    const hw = W >> 1, hh = H >> 1; this.halb = new T.WebGLRenderTarget(hw, hh, o); this.weich = new T.WebGLRenderTarget(hw, hh, o); this.m = []; for (let i = 0, w = hw >> 1, h = hh >> 1; i < 5; i++, w >>= 1, h >>= 1) this.m.push([new T.WebGLRenderTarget(w, h, o), new T.WebGLRenderTarget(w, h, o)]);
    this.cam = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new T.Mesh(new T.PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.s = new T.Scene(); this.s.add(this.q);
    const M = (f, u) => new T.ShaderMaterial({ vertexShader: VS, fragmentShader: f, uniforms: Object.fromEntries(Object.entries(u).map(([k, v]) => [k, { value: v }])), depthTest: false, depthWrite: false });
    const coc = 'uniform sampler2D tD; uniform float nah,fern,fokus,blende,tiefe; float lin(float d){float z=d*2.-1.; return 2.*nah*fern/(fern+nah-z*(fern-nah));} float coc(vec2 p){float z=lin(texture2D(tD,p).x); float a=abs(z-fokus)-tiefe; return clamp(max(a,0.)/z*blende,0.,1.)*sign(z-fokus);}';
    const cu = { tD: null, nah: .1, fern: 60, fokus: 3, blende: 1, tiefe: .15 };
    this.mHalb = M(`varying vec2 u; uniform sampler2D t; ${coc} void main(){ gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(40.)),coc(u)); }`, { t: null, ...cu });
    this.mWeich = M(`varying vec2 u; uniform sampler2D t; uniform vec2 px; void main(){ vec4 c=texture2D(t,u); vec3 s=c.rgb; float w=1.; float mc=abs(c.a); for(int i=1;i<30;i++){ float f=sqrt(float(i)/29.); float a=float(i)*2.39996; vec2 d=vec2(cos(a),sin(a))*f*17.; vec4 q=texture2D(t,u+d*px); float k=abs(q.a)*17.; float ok=smoothstep(f*17.-1.5,f*17.+1.5,q.a>c.a+.05? min(k,mc*17.):k); vec3 h=q.rgb; float g=ok*(1.+min(dot(h,vec3(.33)),6.)*.5); s+=h*g; w+=g; } gl_FragColor=vec4(s/w,max(mc,0.)); }`, { t: null, px: new T.Vector2(1 / hw, 1 / hh) });
    this.mGlatt = M(`varying vec2 u; uniform sampler2D t; uniform vec2 px; void main(){ vec4 c=texture2D(t,u); vec3 s=c.rgb; float w=1.; for(int i=0;i<10;i++){ float a=float(i)*2.39996+.6; vec2 d=vec2(cos(a),sin(a))*(i<4?2.6:5.2)*min(c.a*1.6,1.); vec4 q=texture2D(t,u+d*px); float g=smoothstep(.45,.85,q.a/max(c.a,.02)); s+=q.rgb*g; w+=g; } gl_FragColor=vec4(s/w,c.a); }`, { t: null, px: new T.Vector2(1 / hw, 1 / hh) });
    this.mHell = M(`varying vec2 u; uniform sampler2D t; uniform vec2 px; void main(){ vec3 s=vec3(0.); for(int i=0;i<4;i++){ vec2 d=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.); vec3 c=texture2D(t,u+d*px).rgb; s+=c*smoothstep(.75,2.2,max(c.r,max(c.g,c.b))); } gl_FragColor=vec4(s*.25,1.); }`, { t: null, px: new T.Vector2(1 / hw, 1 / hh) });
    this.mGauss = M(`varying vec2 u; uniform sampler2D t; uniform vec2 d; void main(){ vec3 s=texture2D(t,u).rgb*.227; s+=(texture2D(t,u+d*1.3846).rgb+texture2D(t,u-d*1.3846).rgb)*.3162; s+=(texture2D(t,u+d*3.2308).rgb+texture2D(t,u-d*3.2308).rgb)*.0703; gl_FragColor=vec4(s,1.); }`, { t: null, d: new T.Vector2() });
    this.mEnde = M(`varying vec2 u; uniform sampler2D t,w,b0,b1,b2,b3,b4; uniform float zeit,belicht,glut,blende2; uniform vec3 stich; ${coc}
      float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
      void main(){ vec3 c=texture2D(t,u).rgb; vec4 s=texture2D(w,u); float k=max(abs(coc(u)),s.a*.6); c=mix(c,s.rgb,smoothstep(.04,.20,k));
        vec3 b=texture2D(b0,u).rgb*.30+texture2D(b1,u).rgb*.26+texture2D(b2,u).rgb*.22+texture2D(b3,u).rgb*.16+texture2D(b4,u).rgb*.12; c+=b*glut*vec3(1.05,1.,.98);
        c*=belicht*stich; vec2 q=(u-.5)*vec2(.80,1.); c*=1.-.62*smoothstep(.22,.82,length(q)); c=aces(c*.92); c.r=mix(c.r,min(c.r,c.g*.80),smoothstep(.10,.38,(c.b-c.g)/(c.b+.01))); float l=dot(c,vec3(.25,.65,.1));
        c+= (1.-smoothstep(0.,.45,l))*vec3(-.004,.006,.012); c=mix(vec3(l),c,1.12); c*=mix(vec3(.95,1.01,1.06),vec3(1.04,1.,.95),smoothstep(.1,.7,l)); c=pow(clamp(c,0.,1.),vec3(1./2.2));
        float g=h(floor(u*vec2(${W}.,${H}.)/1.35)+zeit*vec2(17.,31.))-.5; c+=g*.030*(1.-.5*l); c*=blende2; gl_FragColor=vec4(c,1.); }`, { t: null, w: null, b0: null, b1: null, b2: null, b3: null, b4: null, zeit: 0, belicht: 1, glut: 1, blende2: 1, stich: new T.Vector3(1, 1, 1), ...cu });
  }
  lauf(m, ziel) { this.q.material = m; this.r.setRenderTarget(ziel); this.r.render(this.s, this.cam); }
  male(szene, cam, o = {}) {
    const r = this.r, set = (m, v) => { for (const k in v) if (m.uniforms[k]) m.uniforms[k].value = v[k]; }; r.setRenderTarget(this.haupt); r.clear(); r.render(szene, cam); const c = { tD: this.haupt.depthTexture, nah: cam.near, fern: cam.far, fokus: o.fokus ?? 3, blende: o.blende ?? 1.1, tiefe: o.tiefe ?? .18 };
    set(this.mHalb, { t: this.haupt.texture, ...c }); this.lauf(this.mHalb, this.halb); set(this.mWeich, { t: this.halb.texture }); this.lauf(this.mWeich, this.weich); set(this.mGlatt, { t: this.weich.texture }); this.lauf(this.mGlatt, this.halb);
    set(this.mHell, { t: this.weich.texture }); let q = this.weich; this.m.forEach(([a, b], i) => { if (i == 0) this.lauf(this.mHell, a); else { set(this.mGauss, { t: q.texture }); this.mGauss.uniforms.d.value.set(0, 0); this.lauf(this.mGauss, a); } set(this.mGauss, { t: a.texture }); this.mGauss.uniforms.d.value.set(1 / a.width, 0); this.lauf(this.mGauss, b); set(this.mGauss, { t: b.texture }); this.mGauss.uniforms.d.value.set(0, 1 / a.height); this.lauf(this.mGauss, a); q = a; });
    const m = this.m; set(this.mEnde, { t: this.haupt.texture, w: this.halb.texture, b0: m[0][0].texture, b1: m[1][0].texture, b2: m[2][0].texture, b3: m[3][0].texture, b4: m[4][0].texture, zeit: (o.bild ?? 0) % 997, belicht: o.belicht ?? 1, glut: o.glut ?? 1, blende2: o.auf ?? 1, stich: o.stich ?? new T.Vector3(1, 1, 1), ...c }); this.lauf(this.mEnde, null);
  }
}
// Lichtkegel im Dunst und schwebender Staub
export function kegel(farbe, laenge, r0, r1, staerke = .10) {
  const g = new T.CylinderGeometry(r0, r1, laenge, 48, 1, true); g.translate(0, -laenge / 2, 0);
  const m = new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, uniforms: { f: { value: new T.Color(farbe) }, k: { value: staerke }, l: { value: laenge } }, vertexShader: 'varying vec3 n,p; varying float y; void main(){ y=position.y; vec4 q=modelViewMatrix*vec4(position,1.); p=q.xyz; n=normalMatrix*vec3(normal.x,0.,normal.z); gl_Position=projectionMatrix*q; }', fragmentShader: 'varying vec3 n,p; varying float y; uniform vec3 f; uniform float k,l; void main(){ float e=abs(dot(normalize(n),normalize(p))); float a=pow(e,2.4)*pow(1.+y/l,1.4)*k; gl_FragColor=vec4(f*a,1.); }' });
  const q = new T.Mesh(g, m); q.renderOrder = 8; return q;
}
export function staub(n, box, farbe = '#ffdcae', gr = .006) {
  let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; const P = new Float32Array(n * 3), S = new Float32Array(n); for (let i = 0; i < n; i++) { for (let j = 0; j < 3; j++) P[i * 3 + j] = box[0][j] + (box[1][j] - box[0][j]) * r(); S[i] = r(); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('s', new T.BufferAttribute(S, 1));
  const m = new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: { f: { value: new T.Color(farbe) }, z: { value: 0 }, gr: { value: gr * 1900 } }, vertexShader: 'attribute float s; uniform float z,gr; varying float a; void main(){ vec3 p=position; float w=s*40.; p.x+=.10*sin(z*.21+w)+.03*sin(z*.6+w*3.); p.y+=.07*sin(z*.17+w*2.); p.z+=.10*cos(z*.19+w*1.7); vec4 q=modelViewMatrix*vec4(p,1.); a=(.25+.75*s)*(.6+.4*sin(z*.9+w*5.)); gl_Position=projectionMatrix*q; gl_PointSize=clamp(gr*(.4+s)/-q.z,1.,14.); }', fragmentShader: 'uniform vec3 f; varying float a; void main(){ float d=length(gl_PointCoord-.5)*2.; gl_FragColor=vec4(f*a*.32*smoothstep(1.,.0,d),1.); }' });
  const q = new T.Points(g, m); q.frustumCulled = false; q.renderOrder = 9; q.onBeforeRender = () => { }; return q;
}
