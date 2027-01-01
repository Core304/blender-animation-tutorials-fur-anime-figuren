// Uebersetzt den HUD-Baum (JSON aus client.luau) in HTML, das vorschau.mjs ueber das Bild legt.
// node hud.mjs hud.json hud.html [breite] [hoehe]
import fs from 'fs';
const [,, ein, aus, B = 1600, H = 900] = process.argv;
const baum = JSON.parse(fs.readFileSync(ein));
const rgba = (f, t = 0) => `rgba(${f},${1 - t})`;
const verlauf = (v, f, t) => { // Farbe und Deckkraft eines UIGradient zusammenfassen
  if (!v) return null;
  const punkte = [...new Set([...v.f, ...v.t].map(p => p[0]))].sort((a, b) => a - b);
  const bei = (l, x) => { for (let i = 1; i < l.length; i++) if (x <= l[i][0]) { const [a, b] = [l[i - 1], l[i]], k = (x - a[0]) / (b[0] - a[0] || 1); return Array.isArray(a[1]) ? a[1].map((n, j) => n + (b[1][j] - n) * k) : a[1] + (b[1] - a[1]) * k } return l.at(-1)[1] };
  return `linear-gradient(${v.r + 90}deg,${punkte.map(x => `rgba(${bei(v.f, x).map((n, j) => Math.round(n * f[j] / 255))},${(1 - bei(v.t, x)) * (1 - t)}) ${x * 100}%`)})`;
};
const liste = k => Array.isArray(k) ? k : []; // Lune schreibt leere Listen als {}
const S = Math.min(B / 1280, H / 720);
function el(e, b, h) {
  if (!e.g) return liste(e.k).map(k => el(k, b, h)).join('');
  const w = e.g[0] * b + e.g[1], hh = e.g[2] * h + e.g[3], x = e.p[0] * b + e.p[1] - e.a[0] * w, y = e.p[2] * h + e.p[3] - e.a[1] * hh;
  const r = e.r ? e.r[0] * Math.min(w, hh) + e.r[1] : 0;
  let st = `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${hh}px;border-radius:${r}px;z-index:${e.z};transform-origin:${e.a[0] * 100}% ${e.a[1] * 100}%;transform:rotate(${e.d}deg) scale(${e.sk});${e.clip ? 'overflow:hidden;' : ''}`;
  if (e.bt < 1) st += `background:${verlauf(e.v, e.b, e.bt) || rgba(e.b, e.bt)};`;
  let innen = '';
  if (e.s && !e.t) { // Strich als eigene Ebene, damit der Verlauf nur ihn trifft
    const d = e.s.d, g = verlauf(e.s.v, e.s.f, e.s.t) || rgba(e.s.f, e.s.t);
    innen += `<div style="position:absolute;inset:${-d}px;border-radius:${r + d}px;padding:${d}px;background:${typeof g === 'string' && g.startsWith('linear') ? g : `linear-gradient(${g},${g})`};-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);pointer-events:none"></div>`;
  }
  if (e.t) {
    const a = { Left: 'flex-start', Center: 'center', Right: 'flex-end' }[e.t.x];
    const f = e.t.w === 'LuckiestGuy' ? 'Luckiest Guy' : 'Montserrat';
    const s = e.s ? `-webkit-text-stroke:${e.s.d * 2}px ${rgba(e.s.f, e.s.t)};paint-order:stroke fill;` : '';
    const v = e.v ? `<span style="position:absolute;white-space:pre;-webkit-text-stroke:0;background:${verlauf(e.v, e.t.f, 0)};-webkit-background-clip:text;color:transparent">${e.t.s}</span>` : '';
    innen += `<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:${a};white-space:pre;font:${e.t.fett || f !== 'Montserrat' ? 900 : 700} ${e.t.g}px '${f}',sans-serif;color:${rgba(e.t.f)};${s}">${e.t.s}${v}</div>`;
  }
  return `<div style="${st}">${innen}${liste(e.k).map(k => el(k, w, hh)).join('')}</div>`;
}
const flaeche = baum.k[0].k[0]; flaeche.g = [1, 0, 1, 0]; flaeche.sk = 1;
const schrift = (n, f, g) => { const d = `${process.env.VORSCHAU_MODULE}/node_modules/@fontsource/${f}`; return fs.existsSync(d) ? `@font-face{font-family:'${n}';font-weight:${g};src:url(data:font/woff2;base64,${fs.readFileSync(d).toString('base64')})}` : ''; };
const stil = `<style>${schrift('Montserrat', 'montserrat/files/montserrat-latin-700-normal.woff2', 700)}${schrift('Montserrat', 'montserrat/files/montserrat-latin-900-normal.woff2', 900)}${schrift('Luckiest Guy', 'luckiest-guy/files/luckiest-guy-latin-400-normal.woff2', 900)}</style>`;
fs.writeFileSync(aus, `${stil}<div style="position:absolute;left:0;top:0;width:${B / S}px;height:${H / S}px;transform:scale(${S});transform-origin:0 0">${el(flaeche, B / S, H / S)}</div>`);
