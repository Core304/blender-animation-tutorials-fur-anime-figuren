// Schauspiel: aus Spuren (Pose, Blick, Mimik, Weg) wird fuer jede Zeit t eine Koerperhaltung. Alles rein aus t berechnet.
import * as T from 'three'; import { posen } from './posen.js';
const kl = T.MathUtils.clamp, D = Math.PI / 180, sm = x => { x = kl(x, 0, 1); return x * x * (3 - 2 * x); };
const feder = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.exp(-6.2 * x) * Math.cos(x * 5.2) * (1 - x) ** .4;       // leichtes Ueberschwingen
export const rausch = (t, s) => (Math.sin(t * 1.0 + s * 7.1) + Math.sin(t * 1.73 + s * 3.3) * .6 + Math.sin(t * .61 + s * 11.7) * .8) / 2.4;
const hash = n => { const x = Math.sin(n * 127.1) * 43758.5453; return x - Math.floor(x); };
const mixA = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k), arr = c => Array.isArray(c) ? c : [c, c, c, c, c * .75];
const VOK = { a: [.95, .05, 0], ä: [.70, .40, 0], e: [.56, .45, 0], i: [.36, .80, 0], y: [.28, .3, .5], o: [.55, 0, .75], ö: [.42, 0, .85], u: [.26, 0, 1], ü: [.24, 0, 1], m: [0, 0, 0], b: [0, 0, 0], p: [0, 0, 0], f: [.08, .15, 0], v: [.08, .15, 0], w: [.10, .10, .1], l: [.32, .15, 0], r: [.30, .1, .1], s: [.12, .45, 0], z: [.12, .45, 0], t: [.18, .25, 0], d: [.20, .2, 0], n: [.22, .15, 0], k: [.30, .15, 0], g: [.30, .15, 0], h: [.35, .1, 0], c: [.2, .2, .2], j: [.25, .5, 0], ß: [.12, .4, 0] };
export function lippen(z, t) { // Zeile, Zeit -> offen, breit, rund
  const u = t - z.t0; if (u < -.1 || u > z.dur + .12) return [0, 0, 0]; let a = [0, 0, 0], w = 1e-3, zu = 0; for (const o of z.worte) { if (u < o.a - .12 || u > o.b + .12) continue; const s = [...o.w.toLowerCase()].filter(c => VOK[c]); const n = s.length; s.forEach((c, i) => { if (c == 'e' && (s[i + 1] == 'i' || s[i + 1] == 'u')) c = 'a'; const m = o.a + (o.b - o.a) * (i + .5) / n, b = Math.max((o.b - o.a) / n * .75, .040), g = Math.exp(-(((u + .03 - m) / b) ** 2)) * ('aeiouäöüy'.includes(c) ? 2.6 : .7); a = a.map((v, j) => v + VOK[c][j] * g); w += g; if ('mbp'.includes(c)) zu = Math.max(zu, Math.exp(-(((u + .03 - m) / .042) ** 2))); }); }
  const h = huelle(z, t + .015), k = Math.min(1, w * 1.6), e = Math.min(1, h * 1.25) ** 1.15; return a.map((v, j) => v / Math.max(w, .3) * k * (j ? .5 + .7 * Math.min(1, h * 2) : (.12 + 1.5 * e) * (1 - .92 * zu))); }
export function huelle(z, t) { if (!z || !z.huelle) return 0; const i = (t - z.t0) * 60; if (i < 0 || i >= z.huelle.length - 1) return 0; const f = i | 0; return z.huelle[f] * (1 - i + f) + z.huelle[f + 1] * (i - f); }

export class Rolle {
  constructor(F) { this.F = F; this.P = posen(F); this.neu({}); this.nr = [...F.name].reduce((a, c) => a + c.charCodeAt(0), 0) % 50; }
  neu(o) { this.o = o; this.sp = { pose: [], blick: [], mimik: [], weg: [], imp: [], rumpf: [], hand: [] }; }
  rein(art, t, v, d) { this.sp[art].push({ t, v, d }); }
  falte(art, t, v0, mix, e = sm) { let v = v0; for (const k of this.sp[art]) if (t >= k.t) v = mix(v, k.v, e((t - k.t) / Math.max(k.d, .001))); return v; }
  setze(t, ZEILEN, kopfVon, G) {
    const F = this.F, B = F.B, J = F.J, o = this.o, nr = this.nr; F.ruhe();
    for (const a of Object.values(this.sp)) if (!a.s) { a.sort((x, y) => x.t - y.t); a.s = 1; }
    const z = ZEILEN.find(q => q.wer == F.name && t >= q.t0 - .12 && t <= q.t0 + q.dur + .12), red = z ? huelle(z, t) : 0, rs = z ? (huelle(z, t - .09) + huelle(z, t - .18) + red) / 3 : 0;
    // Ort und Gang
    let p = [...(o.p || [0, 0])], r = o.r || 0, tempo = 0; for (const k of this.sp.weg) { if (t < k.t) break; const x = kl((t - k.t) / k.d, 0, 1), q = p; p = mixA(q, k.v.p || q, k.v.gleich ? x : sm(x)); let dr = (k.v.r ?? r) - r; r += dr * sm(x); if (x > 0 && x < 1 && k.v.p) tempo = Math.hypot(k.v.p[0] - q[0], k.v.p[1] - q[1]) / k.d * Math.min(1, x * 6, (1 - x) * 6 + (k.v.gleich ? 1 : 0)); }
    F.wurzel.position.set(p[0], o.y || 0, p[1]); F.wurzel.rotation.y = r; const at = Math.sin(t * 1.5 + nr) * .5 + .5, S = o.sitz;
    // Gang und Stand
    const ph = t * 7.2 * (o.eile || 1) + nr, g = kl(tempo / .9, 0, 1); let hx = .012 * rausch(t * .45, nr), hy = -.004 * at;
    if (S) { B.hips.position.y = S + .115 + hy; B.hips.position.z = -.02; for (const q of 'LR') { const s = q == 'L' ? 1 : -1; B['leg' + q].rotation.set(-1.47 + .02 * rausch(t * .4, nr + s), s * .16, 0, 'YXZ'); B['shin' + q].rotation.x = 1.38 + (o.bein == q ? -.25 : 0); B['foot' + q].rotation.x = .08; } B.hips.rotation.x = -.06; }
    else { B.hips.position.x += hx * (1 - g); B.hips.position.y += hy - .012 + g * .018 * Math.abs(Math.sin(ph)); for (const q of 'LR') { const s = q == 'L' ? 1 : -1, w = Math.sin(ph + (s > 0 ? 0 : Math.PI)); B['leg' + q].rotation.set(-g * .42 * w - .03, 0, -hx / .8 * (1 - g) + s * .035); B['shin' + q].rotation.x = .05 + g * (.10 + .55 * Math.max(0, Math.cos(ph + (s > 0 ? 0 : Math.PI)))); B['foot' + q].rotation.x = -.02 + g * .1 * w; } B.hips.rotation.y = g * .07 * Math.sin(ph); }
    // Impulse: nicken, zucken, lachen, schuetteln, stolz
    const I = { nick: 0, schutt: 0, zuck: 0, lach: 0, ruck: 0 }; for (const k of this.sp.imp) { const x = (t - k.t) / k.d; if (x < 0 || x > 1) continue; const e = Math.sin(Math.PI * x); const s = k.v.s ?? 1; if (k.v.a == 'nicken') I.nick += s * .13 * Math.sin(x * Math.PI * 2 * (k.v.n || 2)) * e; if (k.v.a == 'schuetteln') I.schutt += s * .24 * Math.sin(x * Math.PI * 2 * (k.v.n || 2)) * e; if (k.v.a == 'schulter') I.zuck += s * e; if (k.v.a == 'lachen') I.lach += s * e * Math.sin(t * 31) * .5 + s * e * .5; if (k.v.a == 'schreck') I.ruck += s * Math.exp(-x * 5) * Math.min(1, x * 14); }
    const ru = this.falte('rumpf', t, { vor: 0, seite: 0, dreh: 0, ...(o.rumpf || {}) }, (a, b, k) => ({ vor: a.vor + ((b.vor ?? 0) - a.vor) * k, seite: a.seite + ((b.seite ?? 0) - a.seite) * k, dreh: a.dreh + ((b.dreh ?? 0) - a.dreh) * k }));
    const vor = ru.vor + (S ? -.10 : 0) + rs * .05 - I.ruck * .16 + I.lach * .07; B.spine.rotation.set(vor * .5 + .008 * at, ru.dreh * .4 + .015 * rausch(t * .5, nr + 3), ru.seite * .5 + .6 * hx, 'YXZ'); B.chest.rotation.set(vor * .5 - .018 * at + .02 * I.lach, ru.dreh * .6, ru.seite * .5 - .6 * hx + .012 * rausch(t * .7, nr + 5), 'YXZ');
    for (const q of 'LR') { const s = q == 'L' ? 1 : -1; B['clav' + q].rotation.z = s * (I.zuck * .30 + I.ruck * .22 + .02 * at + .03 * rs + I.lach * .06); }
    F.wurzel.updateMatrixWorld(true);
    // Blick: Augen zuerst, Kopf folgt
    const wo = v => { if (Array.isArray(v)) return new T.Vector3(...v); const q = kopfVon(v); return q ? q.clone() : new T.Vector3(p[0] + Math.sin(r) * 3, J.head.y, p[1] + Math.cos(r) * 3); };
    const auto = () => { const s = ZEILEN.findLast(q => t > q.t0 + .22 + .25 * hash(nr)); return s && s.wer != F.name && !o.starr ? s.wer : (s && s.wer == F.name && s.an) || (s && ZEILEN[ZEILEN.indexOf(s) - 1]?.wer != F.name && ZEILEN[ZEILEN.indexOf(s) - 1]?.wer) || o.blick; };
    // Richtung statt Punkt ueberblenden, immer vorne herum: gleichmaessige Drehung, auch wenn das Ziel nah am Kopf liegt
    const schwenk = (v, w, x) => { if (x <= 0) return v; if (x >= 1) return w; const P = q => { const c = q.clone().sub(kp), y = Math.atan2(c.x, c.z) - r; return [Math.atan2(Math.sin(y), Math.cos(y)), Math.atan2(c.y, Math.hypot(c.x, c.z)), c.length()]; }, a = P(v), b = P(w), [y, n, l] = a.map((q, i) => q + (b[i] - q) * x); return new T.Vector3(Math.sin(y + r) * Math.cos(n), Math.sin(n), Math.cos(y + r) * Math.cos(n)).multiplyScalar(l).add(kp); };
    const bl = (vz, d) => { let v = null; for (const k of this.sp.blick) if (t - vz >= k.t) { const w = wo(k.v); v = v ? schwenk(v, w, sm((t - vz - k.t) / d)) : w; } return v || wo(o.blick || auto()); };
    const Ck = new T.Quaternion(); B.chest.getWorldQuaternion(Ck).invert(); const kp = B.head.getWorldPosition(new T.Vector3()); kp.y += .12; const wink = (v) => { const d = v.sub(kp).applyQuaternion(Ck); return [Math.atan2(d.x, d.z), Math.atan2(d.y, Math.hypot(d.x, d.z))]; };
    const [ky, kx] = wink(bl(.10, .42)), [ay, ax] = wink(bl(0, .10)); const by = kl(ky, -1.15, 1.15) * (o.kopfanteil ?? .78), bx = kl(kx, -.6, .5) * .72; const ho = o.kinn ?? (F.name == 'kuehl' ? .17 : 0);
    const nod = I.nick - rs * .07 + .05 * red * Math.sin(t * 5.1 + nr), yaw = by + I.schutt + .035 * rausch(t * .8, nr + 9) * (z ? 1.6 : 1), pit = -(bx + ho) + nod + I.ruck * -.10 - I.lach * .10, rol = .03 * rausch(t * .55, nr + 21) + (z ? .05 * rausch(t * 1.6, nr + 2) : 0) + (o.neig || 0);
    B.neck.rotation.set(pit * .35, yaw * .35, rol * .4, 'YXZ'); B.head.rotation.set(pit * .65, yaw * .65, rol * .6, 'YXZ');
    const sak = Math.floor(t * 1.4 + nr * .37), sx = (hash(sak + nr) - .5) * 3.2, sy = (hash(sak * 3 + nr) - .5) * 2; const M = this.falte('mimik', t, { ...(o.mimik || {}) }, (a, b, k) => { const c = {}; for (const n of new Set([...Object.keys(a), ...Object.keys(b)])) { const g0 = n == 'lid' ? 1 : 0; c[n] = (a[n] ?? g0) + ((b[n] ?? g0) - (a[n] ?? g0)) * k; } return c; });
    const m = { ...M }; m.bx = kl((ay - yaw) / D, -30, 30) + sx + (M.bx || 0); m.by = kl((ax + ho * 0 + pit) / D, -22, 20) + sy + (M.by || 0);
    // Blinzeln: unregelmaessig, auch beim Blickwechsel
    let bk = 0; const per = 2.7 + 1.6 * hash(nr); const n = Math.floor((t + nr) / per); for (const q of [n - 1, n]) { const tb = q * per - nr + hash(q + nr * 3) * per * .7; bk = Math.max(bk, 1 - Math.abs((t - tb - .07) / .075)); if (hash(q * 7 + nr) > .75) bk = Math.max(bk, 1 - Math.abs((t - tb - .30) / .07)); } for (const k of this.sp.blick) bk = Math.max(bk, .85 - Math.abs((t - k.t - .06) / .08)); m.blink = kl(bk, 0, 1); m.lid = (m.lid ?? 1) + I.ruck * .45; m.hoch = (m.hoch ?? 0) + I.ruck * .6 + rs * .28 * (.5 + .5 * rausch(t * 2.2, nr + 40)) + I.lach * .2;
    if (z) { const [a, b, c] = lippen(z, t); m.lach = (m.lach || 0) * .55; m.offen = Math.min(1, (m.offen ?? 0) * .2 + a); m.breit = (m.breit ?? 0) * .6 + b * .7; m.rund = (m.rund ?? 0) * .3 + c * .8; m.ernst = (m.ernst ?? 0) * .55; } if (I.lach) { m.lach = Math.max(m.lach || 0, .9 * Math.min(1, I.lach * 1.6)); m.offen = Math.max(m.offen || 0, .28 + .25 * I.lach); m.unterlid = Math.max(m.unterlid || 0, .7); m.lid = Math.min(m.lid, .75); } F.setzeMimik(m);
    // Haende
    const bas = this.P[o.pose || (S ? 'sitzen' : 'haengen')]; for (const q of 'LR') {
      const s = q == 'L' ? 1 : -1, hd = this.falte('pose', t, { ...bas[q], c: arr(bas[q].c) }, (a, n, k) => { const b = (typeof n == 'string' ? this.P[n] : n)[q]; if (!b) return a; const h = Math.sin(Math.PI * kl(k, 0, 1)); return { z: mixA(a.z, b.z, k).map((v, i) => v + (i == 2 ? h * .035 : 0)), f: mixA(a.f, b.f, kl(k, 0, 1)), h: mixA(a.h, b.h, kl(k, 0, 1)), c: mixA(arr(a.c), arr(b.c), kl(k, 0, 1)), p: mixA(a.p, b.p, kl(k, 0, 1)) }; }, feder);
      const frei = hd.z[1] > J.hips.y + .06 ? 1 : .25, gs = z ? 1 : 0; const Z = [hd.z[0] + .006 * rausch(t * .9, nr + s * 4) + gs * .020 * rausch(t * 2.3, nr + s) * frei, hd.z[1] + .006 * at + rs * .035 * frei * (q == 'R' ? 1 : .6) + gs * .015 * rausch(t * 2.9, nr + 7 * s) * frei - I.zuck * .0, hd.z[2] + rs * .025 * frei + (g ? g * .16 * Math.sin(ph + (s > 0 ? Math.PI : 0)) * (frei < 1 ? 1 : .12) : 0)];
      const wl = this.falte('hand', t, null, (a, b, k) => b[q] ? { v: a ? { z: mixA(a.v.z, b[q].z, k), f: mixA(a.v.f, b[q].f, k), h: mixA(a.v.h, b[q].h, k), c: b[q].c } : b[q], k: a ? a.k + (1 - a.k) * k : k } : a && !b.L && !b.R ? { v: a.v, k: a.k * (1 - k) } : a); let ziel = Z, f = hd.f, h = hd.h; if (wl) { const c = B.chest.matrixWorld, loc = new T.Vector3(...wl.v.z).applyMatrix4(c.clone().invert()).add(J.chest); ziel = mixA(Z, [loc.x * s, loc.y, loc.z], wl.k); f = mixA(f, wl.v.f, wl.k); h = mixA(h, wl.v.h, wl.k); }
      F.arm(q, ziel, f, h, { pol: hd.p }); F.faust(q, wl && wl.v.c ? mixA(hd.c, arr(wl.v.c), kl(wl.k, 0, 1)) : hd.c); }
    F.wurzel.updateMatrixWorld(true);
  }
  // Handmitte und Achsen in der Welt (fuer Requisiten)
  hand(q) { const F = this.F, s = q == 'L' ? 1 : -1, A = F.I.A, Q = F.B['hand' + q].getWorldQuaternion(new T.Quaternion()), f = new T.Vector3(Math.sin(A) * s, -Math.cos(A), 0).applyQuaternion(Q), h = new T.Vector3(-Math.cos(A) * s, -Math.sin(A), 0).applyQuaternion(Q); const p = F.B['hand' + q].getWorldPosition(new T.Vector3()).addScaledVector(f, .088).addScaledVector(h, .034); return { p, f, h }; }
  kopf() { const p = this.F.B.head.getWorldPosition(new T.Vector3()); const q = this.F.B.head.getWorldQuaternion(new T.Quaternion()); return p.add(new T.Vector3(0, .13 * this.F.k, .06).applyQuaternion(q)); }
}
