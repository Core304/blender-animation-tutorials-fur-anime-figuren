// Folge 6: Leergut – Regie (Text: folge6_text.js, Schauspiel: folge6_spiel.js)
import { zeilen, lachen } from './folge6_text.js'; export { zeilen, lachen };
export const titel = 'FOLGE 6: LEERGUT', naechste = 'FOLGE 7: MURUCK';
const W1 = { fuell: 1.0, rim: 1.0 }, TL = { fuell: .8, rim: 1.0 }, NL = { fuell: 1.5, rim: 1.3 }, VL = { fuell: 2.3, rim: 1.4 }, alle = ['lars', 'eitel', 'gino', 'finn', 'jona', 'sebastian', 'erhan', 'kuzey', 'mueser'];
const N = (n, wer, o = {}) => ({ n, block: o.block, z: [o.id || n], vor: .14, nach: .16, fig: [wer], licht: W1, ...o, k: { auf: wer, ab: 1.08, win: .16, hoch: -.03, fov: 33, vers: [0, -.03, 0], ...(o.k || {}) }, k2: { ab: (o.k?.ab ?? 1.08) - .08, ...(o.k2 || {}) } });
const M = (n, o = {}) => N(n, 'mueser', { ...o, k: { ab: 1.2, hoch: -.06, fov: 36, vers: [0, -.04, 0], ...(o.k || {}) } });
const X = (n, pos, ziel, fov, o = {}) => ({ n, licht: TL, blende: .3, tiefe: 1.2, ...o, k: { pos, ziel, fov }, k2: o.k2 });
const bl = (block, L) => L.map(e => ({ ...e, block: e.block || block }));

export const einst = [
  ...bl('a', [ // ---- Maschine 7 ist offen ----
    X('a0', [.30, 1.74, .9], [-.12, 1.45, -5], 48, { dauer: 2.7, zeit: ['07:00', 'MASCHINE 7 IST OFFEN.', -95], fig: alle, k2: { pos: [.22, 1.70, .5] }, scharf: 4, blende: .25, tiefe: 2, ton: [[0, 'halle'], [.2, 'dampf', .5]] }),
    N('a1', 'jona', { vor: .1, fig: ['jona', 'sebastian', 'kuzey'], k: { ab: 1.12, win: .12 } }), N('a2', 'finn', { vor: .25, nach: .3, fig: ['finn', 'erhan', 'eitel'], k: { ab: 1.1, win: -.12 } }),
    X('aw', [.10, 1.55, -4.15], [-.05, 1.30, -1.8], 56, { dauer: 1.5, fig: alle, scharf: 2.4, ton: [[.45, 'wusch', 1.6], [.5, 'dampf', 1.4], [.5, 'zisch', 1]] }),
  ]),
  ...bl('z', [ // ---- Alle haben Zaehne ----
    X('z0', [.05, 1.62, 1.9], [.0, 1.28, -2.2], 50, { dauer: 2.5, fig: alle, k2: { pos: [.05, 1.60, 1.4] }, fokus: 'mueser', ton: [[0, 'dampf', .8], [.55, 'husten', 1], [1.0, 'husten2', 1], [1.75, 'pling', .7]] }),
    N('a3', 'sebastian', { vor: .15, fig: ['sebastian', 'jona'], k: { win: .10, ab: 1.05 } }), N('a4', 'jona', { vor: .2, fig: ['jona', 'lars'], k: { win: -.08, ab: 1.0 } }),
    N('a5', 'finn', { vor: .1, nach: .2, k: { ab: 1.12, win: .06 }, k2: { ab: .92 } }), N('a6', 'lars', { vor: .15, nach: .4, k: { win: -.12 }, wer: ['LARS', 'Weiß auch das.', 'lars'] }),
    N('a7', 'kuzey', { vor: .1, nach: 1.35, fig: ['kuzey', 'sebastian'], k: { ab: 1.05, win: .06 }, k2: { ab: .92 }, ton: [[-1.30, 'pfeif', 1]] }),
    N('a8', 'gino', { vor: 1.05, nach: .15, fig: ['gino', 'lars'], k: { ab: 1.18, win: -.08, fov: 35 }, ton: [[.28, 'glas', 1.3], [.62, 'schluck', .8]] }),
    N('a9', 'jona', { fig: ['jona', 'sebastian'], k: { win: .12 } }),
    M('az', { z: undefined, dauer: 2.3, fig: ['mueser', 'gino'], k: { ab: 1.05, win: .06, vers: [0, -.06, 0] }, k2: { ab: .62, vers: [0, -.075, 0] }, ton: [[.95, 'pling', 1.1]] }),
    N('a11', 'jona', { vor: .2, fig: ['jona', 'sebastian'], k: { ab: 1.0, win: -.05 } }), M('a12', { vor: .3, nach: .3, fig: ['mueser', 'gino'], k: { ab: 1.12, win: -.08 } }),
    N('a13', 'finn', { fig: ['finn', 'erhan'], k: { win: -.10 } }), M('a14', { vor: .2, nach: .3, fig: ['mueser', 'gino'], k: { ab: 1.15, win: .10 }, k2: { ab: 1.0 }, wer: ['MÜSER', 'Hat Biss.', 'mueser'] }),
    N('l1', 'jona', { vor: .05, nach: -.5, fig: ['jona', 'sebastian', 'mueser'], k: { ab: 1.12, win: .05, vers: [0, -.05, 0] }, k2: { ab: .98 } }),
    X('ti', [.10, 1.55, 1.25], [.0, 1.28, -2.2], 52, { dauer: 3.3, titel: true, fig: alle, k2: { pos: [-.10, 1.52, .95] }, fokus: 'mueser', ton: [[0, 'gruppe', 1.1], [.1, 'lach:gino', .5], [.7, 'lach:mueser', .5], [.62, 'schwirr', .5]] }),
    X('ar', [2.15, .42, -.55], [.55, .22, -2.0], 46, { dauer: 2.1, fig: alle, k2: { pos: [2.05, .38, -.60], ziel: [.85, .16, -1.6] }, scharf: 1.5, tiefe: .8, ton: [[0, 'flrollen', 1.2], [1.52, 'glas', 1]] }),
    N('a15', 'gino', { vor: .4, fig: ['gino', 'lars'], k: { win: .10 } }), N('a16', 'jona', { fig: ['jona', 'sebastian'], k: { win: .10 } }), N('a17', 'gino', { vor: .3, nach: .25, fig: ['gino', 'lars'], k: { ab: 1.0, win: -.05 }, k2: { ab: .85 } }),
  ]),
  ...bl('b', [ // ---- Der Tatort ----
    X('b1', [.95, 1.62, 3.35], [.28, 1.18, -.2], 48, { z: ['b1'], vor: 1.0, nach: .2, zeit: ['07:04', 'GINOS LEERGUT. WAR HIER.', -95], fig: ['gino', 'sebastian', 'erhan'], k2: { pos: [.75, 1.58, 2.75] }, fokus: 'gino', ton: [[0, 'raum'], [.35, 'klirren', .3]] }),
    N('b2', 'finn', { fig: ['finn', 'eitel'], k: { win: .14 } }), N('b3', 'gino', { vor: .35, nach: .35, fig: ['gino'], k: { ab: 1.12, win: .08 }, wer: ['GINO', 'Sammelt sehr gründlich.', 'gino'] }), N('b4', 'finn', { fig: ['finn', 'eitel'], k: { ab: 1.0, win: -.08 } }), N('b5', 'gino', { vor: .4, nach: .1, fig: ['gino'], k: { ab: 1.0, win: -.08 } }),
    X('br', [.30, 1.58, -.05], [-.10, 1.42, 2.2], 54, { dauer: 1.5, fig: ['finn', 'jona', 'sebastian', 'mueser', 'eitel'], k2: { pos: [.30, 1.57, .05] }, fokus: 'jona', ton: [[.3, 'uhr', 1.1], [.85, 'uhr', 1.1]] }),
    N('b6', 'jona', { fig: ['jona', 'eitel'], k: { win: .12 } }), N('b7', 'gino', { vor: .3, nach: .35, k: { ab: 1.15, win: .06, fov: 35, vers: [0, -.05, 0] } }), N('b8', 'gino', { vor: .3, nach: 1.2, k: { ab: 1.02, win: -.08 }, k2: { ab: .92 }, ton: [[-1.0, 'schluck', 1.2]] }),
    N('b9', 'lars', { vor: .25, nach: .4, fig: ['lars', 'erhan', 'sebastian'], k: { ab: 1.25, win: .12, fov: 36, vers: [0, -.06, 0] }, k2: { ab: 1.05 }, wer: ['LARS', 'Detektiv. Seit gerade eben.', 'lars'] }), N('b10', 'jona', { fig: ['jona', 'eitel'], k: { win: -.10, ab: 1.0 } }), N('b11', 'lars', { vor: .3, nach: .35, fig: ['lars', 'erhan'], k: { win: -.12, ab: 1.0 } }),
    X('b12', [.55, 1.60, 1.35], [-.05, 1.36, 3.8], 44, { z: ['b12'], vor: .45, nach: .1, fig: ['kuzey', 'finn'], k2: { pos: [.50, 1.58, 1.55] }, fokus: 'kuzey', ton: [[0, 'schritte', .9]] }),
    M('b13', { vor: .3, nach: .4, fig: ['mueser'], k: { ab: 1.35, win: .05 }, k2: { ab: .85 } }), M('b14', { vor: .3, nach: .2, k: { ab: 1.15, win: -.10 }, fig: ['mueser'] }), N('b15', 'lars', { fig: ['lars', 'erhan'], k: { win: .10 } }), M('b16', { vor: .3, nach: .45, k: { ab: 1.05, win: .08 }, fig: ['mueser'] }),
  ]),
  { ...X('hr', [.35, 1.02, 0], [0, 1.2, -2], 56, { dauer: 3.3, fig: alle, scharf: 2.0, blende: .25, tiefe: 2, ton: [[0, 'halle'], [0, 'stampf', 1.2], [.1, 'schritte', .8], [1.3, 'schritte', .8]] }), block: 'h' },
  ...bl('k0', [X('k0', [1.05, 1.78, 4.6], [-.25, 1.32, -5], 56, { dauer: 3.2, zeit: ['07:20', 'KANTINE. ENDLICH.', -95], k2: { pos: [.75, 1.74, 3.9] }, scharf: 5.5, blende: .2, tiefe: 3, ton: [[.1, 'schritte', .8], [1.2, 'schritte', .7]] })]),
  ...bl('k', [ // ---- Die Speisekarte ----
    X('k1', [2.75, 1.60, -1.80], [4.96, 1.62, -1.95], 46, { z: ['k1'], vor: .8, nach: .4, fig: [], k2: { pos: [2.95, 1.62, -1.82] }, scharf: 2.1, ton: [[.25, 'grummeln', 1]] }),
    N('k2', 'jona', { fig: ['jona', 'gino', 'sebastian'], k: { win: .12 } }), M('k3', { vor: .4, nach: .25, fig: ['mueser', 'lars', 'gino'], k: { ab: 1.42, win: -.05, fov: 38, vers: [0, -.07, 0] }, k2: { ab: 1.2 }, wer: ['MÜSER', 'Chef. Mit Hunger.', 'mueser'] }), N('k4', 'kuzey', { fig: ['kuzey', 'gino'], k: { win: -.10 } }), M('k5', { vor: .25, nach: .5, fig: ['mueser', 'gino', 'lars'], k: { ab: 1.12, win: .10 } }),
  ]),
  ...bl('s', [ // ---- Die Bank ----
    X('sb', [.20, 1.42, -.45], [0, 1.05, -5], 62, { dauer: 3.1, fig: ['mueser', 'eitel', 'sebastian', 'kuzey', 'gino'], k2: { pos: [.12, 1.40, -.65] }, fokus: 'mueser', blende: .2, tiefe: 2, ton: [[.95, 'wumm', 1.3], [.97, 'boing', 1.2], [1.0, 'schreck', .8], [1.6, 'klirren', .9], [1.62, 'schlag', .5]] }),
    M('k6', { vor: .35, nach: .35, fig: ['mueser', 'eitel', 'kuzey'], k: { ab: 1.35, win: .04, vers: [0, -.06, 0] } }), N('k7', 'sebastian', { vor: .15, fig: ['sebastian', 'eitel'], k: { win: .10 } }),
    N('s1', 'lars', { vor: .15, fig: ['lars', 'finn', 'jona'], k: { win: .10 } }), M('s2', { vor: .7, nach: 1.0, fig: ['mueser', 'eitel', 'kuzey'], k: { ab: 1.30, win: .06, vers: [0, -.05, 0] }, k2: { ab: 1.1 }, ton: [[-.75, 'puste', .8]], wer: ['MÜSER', 'Hält sich an Regeln. An seine.', 'mueser'] }),
    N('s3', 'jona', { vor: .5, nach: .2, fig: ['jona', 'erhan', 'lars'], k: { win: -.10 }, ton: [[.05, 'kau', 1], [-.5, 'kau', .8]] }), M('s4', { vor: .7, nach: .35, fig: ['mueser', 'eitel', 'kuzey'], k: { ab: 1.30, win: -.06, vers: [0, -.06, 0] }, k2: { ab: 1.12 }, ton: [[0, 'kau', 1.2]] }), N('s5', 'jona', { vor: .2, fig: ['jona', 'erhan', 'lars'], k: { win: .10, ab: 1.0 } }), M('s6', { vor: .75, nach: .3, fig: ['mueser', 'eitel', 'kuzey'], k: { ab: 1.08, win: .05 } }),
    N('l2', 'kuzey', { vor: .05, nach: -.7, fig: ['kuzey', 'gino', 'mueser'], k: { ab: 1.15, win: .05, vers: [0, -.05, 0] } }), X('lb', [.05, 1.42, -1.45], [0, 1.12, -5], 58, { mit: ['l2'], dauer: 1.9, fig: ['mueser', 'eitel', 'sebastian', 'kuzey', 'gino'], k2: { pos: [.05, 1.40, -1.75] }, fokus: 'mueser', blende: .2, tiefe: 2, ton: [[0, 'gruppe', .9], [.2, 'lach:gino', .5]] }),
  ]),
  ...bl('v', [ // ---- Das Verhoer ----
    X('v0', [2.15, 1.62, -2.05], [1.0, 1.18, -4.6], 48, { dauer: 2.6, zeit: ['07:31', 'DAS VERHÖR', -95], fig: ['lars', 'eitel'], k2: { pos: [2.05, 1.60, -2.25] }, fokus: 'eitel', ton: [[.2, 'rollo', 1], [1.35, 'klack', .8]] }),
    N('v1', 'lars', { licht: VL, vor: .1, fig: ['lars'], k: { ab: 1.15, win: .12, hoch: -.12 } }), N('v2', 'eitel', { vor: .35, nach: .1, k: { ab: 1.2, win: .10 } }), N('v3', 'lars', { licht: VL, vor: .25, k: { ab: 1.0, win: -.10, hoch: -.12 } }), N('v4', 'eitel', { vor: .55, nach: .55, k: { ab: 1.12, win: -.08 }, k2: { ab: 1.0 } }),
    N('v5', 'lars', { licht: VL, vor: .05, nach: .05, k: { ab: 1.0, win: .10, hoch: -.14 } }), N('v6', 'kuzey', { vor: .3, nach: .2, k: { ab: 1.15, win: .06, vers: [0, -.05, 0] }, k2: { ab: .98 }, wer: ['KUZEY', 'Hält dem Druck stand.', 'kuzey'] }), N('v7', 'lars', { licht: VL, vor: .35, k: { ab: 1.05, win: -.10, hoch: -.08 } }), N('v8', 'kuzey', { vor: .3, nach: .25, k: { ab: 1.08, win: -.08 } }),
    N('v9', 'lars', { licht: VL, k: { ab: 1.0, win: .10, hoch: -.12 } }), M('m1', { vor: .5, nach: .25, k: { ab: 1.15, win: .05 }, k2: { ab: 1.0 } }), N('v10', 'eitel', { vor: .1, nach: .1, fig: ['eitel', 'mueser'], k: { win: .10, ab: 1.2 } }), M('v11', { vor: .3, nach: .25, fig: ['mueser', 'eitel'], k: { ab: 1.08, win: -.06 } }),
    N('v12', 'lars', { licht: VL, vor: .1, nach: .05, k: { ab: 1.05, win: -.08, hoch: -.12 } }), X('v13', [1.62, 1.70, -2.95], [1.1, 1.60, -4.6], 46, { z: ['v13'], vor: 1.15, nach: .55, fig: ['finn'], k2: { pos: [1.55, 1.70, -3.05] }, fokus: 'finn', ton: [[.50, 'dong', 1.3]], wer: ['FINN', 'Zu groß für diese Lampe.', 'finn'] }),
    N('v14', 'lars', { licht: VL, k: { ab: 1.05, win: .12, hoch: -.05 } }), N('v15', 'erhan', { licht: VL, vor: .15, k: { ab: 1.1, win: -.12 } }), N('v16', 'lars', { licht: VL, vor: .05, k: { ab: 1.0, win: -.08, hoch: -.05 } }), N('v17', 'erhan', { licht: VL, vor: .45, nach: .5, k: { ab: 1.02, win: .10 }, k2: { ab: .92 }, wer: ['ERHAN', 'Hat ab jetzt recht.', 'erhan'] }),
  ]),
  ...bl('p', [ // ---- Der Pfandautomat ----
    X('p1', [2.35, 1.60, 1.35], [4.25, 1.16, -.05], 52, { z: ['p1'], vor: .8, nach: .2, zeit: ['07:44', 'AUTOMAT. DEFEKT.', -95], fig: ['finn'], k2: { pos: [2.65, 1.56, 1.15] }, fokus: 'finn', ton: [[.3, 'klack', .7], [.6, 'klack', .6]] }),
    N('p2', 'jona', { fig: ['jona', 'eitel', 'sebastian'], k: { win: .12 } }), N('p3', 'finn', { vor: .1, nach: .25, fig: ['finn'], k: { win: .10, ab: 1.0 } }),
    X('pb', [4.30, 1.58, .06], [2.2, 1.34, .06], 62, { dauer: 2.6, fig: ['gino', 'jona', 'mueser', 'sebastian', 'kuzey', 'lars', 'eitel', 'erhan'], k2: { pos: [4.05, 1.56, .06] }, fokus: 'mueser', blende: .2, tiefe: 1.8, ton: [[.45, 'uhr', 1.1], [1.0, 'uhr', 1.1], [1.55, 'uhr', 1.1]] }),
    M('p4', { vor: .3, nach: .2, fig: ['mueser', 'eitel'], k: { ab: 1.0, win: .05 } }), N('p5', 'gino', { vor: .15, fig: ['gino'], k: { ab: 1.08, win: -.10 } }), M('p6', { vor: .3, nach: .2, fig: ['mueser', 'eitel'], k: { ab: 1.08, win: -.08 } }), N('p7', 'sebastian', { vor: .55, nach: .35, fig: ['sebastian', 'lars'], k: { ab: 1.2, win: .10, fov: 36 }, ton: [[.12, 'klack', .9], [.34, 'klack', .9]], wer: ['SEBASTIAN', 'Zahnarzt. Fast.', 'sebastian'] }),
  ]),
  ...bl('y', [ // ---- Alle ziehen ----
    X('p8', [1.15, 1.42, 3.05], [.85, 1.12, .3], 64, { z: ['p8'], vor: .25, nach: .15, k2: { pos: [1.15, 1.42, 2.95] }, scharf: 2.75, blende: .2, tiefe: 1.2, ton: [[.1, 'ruettel', .4]] }), X('yz', [2.02, 1.55, 2.45], [2.02, 1.32, .3], 56, { dauer: 2.5, k2: { pos: [2.05, 1.54, 2.2] }, scharf: 2.0, blende: .25, tiefe: .8, ton: [[.05, 'quietsch', .8], [.67, 'quietsch', .8], [1.3, 'quietsch', .9], [2.18, 'plopp', 2.4], [2.22, 'schreck', .7]] }),
    X('yf', [2, 1.5, 1], [2, 1.5, 0], 42, { dauer: 2.9, fig: [], scharf: .95, blende: .1, tiefe: 1.5, ton: [[0, 'saus', .9], [1.22, 'dong', 1], [2.3, 'saus', .8]] }), X('yk', [3.98, 1.14, .42], [4.47, .95, -.08], 34, { dauer: 1.9, fig: [], k2: { pos: [4.02, 1.10, .36] }, scharf: .74, blende: .3, tiefe: .4, ton: [[.45, 'pling', .9], [.95, 'klack', 1.2], [1.2, 'automatan', 1]] }),
    M('p9', { vor: .45, nach: .5, fig: ['mueser'], k: { ab: 1.12, win: .05 }, k2: { ab: .85 }, ton: [[.05, 'wind', 1]] }),
  ]),
  ...bl('m', [ // ---- Hallo Gino ----
    X('pa', [3.10, 1.52, .22], [4.5, 1.50, .20], 46, { dauer: 2.0, fig: [], k2: { pos: [3.35, 1.55, .21] }, scharf: 1.2, tiefe: .8, ton: [[.9, 'piep', 1.4], [1.05, 'piep', 1.4]] }), N('p10', 'jona', { fig: ['jona', 'kuzey'], k: { win: -.10 } }), N('p11', 'gino', { vor: .1, fig: ['gino', 'mueser', 'finn'], k: { win: .10 } }),
    X('p12', [2.98, 1.66, -1.45], [3.98, 1.34, .25], 52, { z: ['p12'], vor: .35, nach: .75, fig: ['gino', 'erhan'], k2: { pos: [3.08, 1.64, -1.30] }, fokus: 'gino', ton: [[1.35, 'glas', .8], [1.75, 'schluck', 1.4], [2.2, 'piep', 1.4]] }),
    N('p13', 'finn', { vor: .45, fig: ['finn', 'lars', 'sebastian'], k: { win: .10 }, ton: [[0, 'rumpel|', .5]] }), N('p14', 'erhan', { vor: .1, k: { win: -.10 }, ton: [[0, 'rumpel|', .6]] }), N('p15', 'jona', { vor: .05, fig: ['jona', 'kuzey', 'mueser'], k: { win: .08, ab: 1.0 }, ton: [[0, 'rumpel|', .7]] }),
    X('pe', [3.10, 1.42, .20], [4.5, 1.45, .20], 46, { dauer: 1.25, fig: [], k2: { pos: [3.45, 1.42, .20] }, scharf: 1.2, tiefe: .8, ton: [[0, 'rumpel|', 1.1], [.55, 'schluckauf', 1.3], [1.03, 'schuss', 1.3]] }),
  ]),
  ...bl('q', [ // ---- Die Flaschenschlacht ----
    X('q0', [-1.35, 1.80, -.75], [4.4, 1.08, .25], 52, { z: ['q1'], vor: .9, nach: .5, k2: { pos: [-1.15, 1.76, -.65] }, scharf: 3.0, blende: .2, tiefe: 2.5, licht: NL, ton: [[0, 'rumpel|', .7], [.25, 'schuss', 1], [.49, 'schuss', .9], [.73, 'schuss', 1], [.97, 'schuss', .9], [1.21, 'schuss', 1], [1.45, 'schuss', .9], [.8, 'klirren', .7], [1.6, 'flrollen', .7]] }),
    { ...N('q1', 'kuzey', { fig: ['kuzey', 'erhan'], k: { auf: 'kuzey', ab: 1.7, win: -.55, hoch: .05, fov: 42, vers: [.12, -.14, 0] }, ton: [[0, 'rumpel|', .5], [.1, 'schuss', .8], [.445, 'pfanne', 1.1], [.65, 'schuss', .8], [.995, 'pfanne', 1.1], [1.2, 'schuss', .8], [1.545, 'pfanne', 1.1], [1.75, 'schuss', .8], [2.09, 'pfanne', 1]] }), z: undefined, dauer: 2.5 },
    X('qe', [3.45, 1.62, -2.75], [1.78, 1.24, -1.38], 56, { dauer: 1.75, fig: ['erhan'], k2: { pos: [3.35, 1.58, -2.68] }, scharf: 2.0, tiefe: 1.5, ton: [[0, 'rumpel|', .4], [.38, 'schuss', .9], [.62, 'wusch', .8], [.72, 'pfanne', 1.3], [1.35, 'glas', 1], [1.45, 'schlag', .6]] }),
    N('q2', 'eitel', { vor: .7, nach: .45, k: { ab: 1.35, win: -.35, fov: 38 }, k2: { ab: 1.2 }, ton: [[0, 'rumpel|', .3], [.15, 'schuss', .6], [.4, 'saus', .8], [.65, 'schuss', .6], [.9, 'saus', .8], [1.15, 'schuss', .6], [1.4, 'saus', .7]] }),
    X('qs', [2.95, 1.30, .75], [4.4, 1.34, .18], 48, { dauer: 1.5, fig: [], scharf: 1.4, tiefe: 1.2, ton: [[0, 'rumpel|', 1], ...[0, 1, 2, 3, 4, 5, 6].map(i => [.15 + i * .13, 'schuss', .9])] }),
    N('q3', 'eitel', { vor: .55, nach: .3, k: { ab: 1.15, win: -.25 }, ton: [[.1, 'schuss', .6], [.35, 'saus', .8], [.5, 'schuss', .6], [.75, 'saus', .8]] }),
    X('q4', [3.45, 1.45, .45], [1.35, 1.22, .32], 50, { z: ['q4'], vor: .75, nach: 1.0, fig: ['finn', 'lars', 'gino', 'sebastian', 'jona'], k2: { pos: [3.25, 1.45, .45] }, fokus: 'finn', blende: .25, tiefe: 1.5, ton: [[-.92, 'dong', 1.2], [-.4, 'schlag', .4]] }),
    X('q5', [3.95, 1.52, 1.55], [3.05, 1.22, .20], 52, { z: ['q5'], vor: 1.5, nach: .3, fig: ['mueser'], k2: { pos: [3.88, 1.50, 1.45] }, fokus: 'mueser', ton: [[0, 'rumpel|', .5], ...[0, 1, 2, 3, 4].flatMap(i => [[.15 + i * .42, 'schuss', .7], [.305 + i * .42, 'boing', 1]])] }),
    X('qb', [3.15, 1.50, 2.15], [4.0, 1.18, .20], 50, { dauer: 1.7, fig: ['mueser'], k2: { pos: [3.22, 1.48, 2.0] }, fokus: 'mueser', ton: [[0, 'rumpel|', .9], [.2, 'schritte', .7], [.95, 'plopp', 1.6], [1.1, 'gummi', 1]] }),
    X('m2', [3.42, 1.48, 1.95], [4.02, 1.28, .20], 50, { z: ['m2'], vor: .5, nach: .5, fig: ['mueser'], k2: { pos: [3.52, 1.48, 1.55] }, fokus: 'mueser', ton: [[0, 'rumpel', 1.3], [2.6, 'klirren', 1], [3.6, 'klirren', 1], [4.9, 'dampf', 1], [5.1, 'pling', .8]] }),
    M('q6', { vor: .5, nach: .35, fig: ['mueser'], k: { ab: 1.12, win: -.08 }, wer: ['MÜSER', 'Automatenflüsterer.', 'mueser'] }), N('l3', 'lars', { vor: .05, nach: .1, fig: ['lars', 'gino', 'jona', 'finn', 'sebastian'], k: { ab: 1.3, win: .05, vers: [0, -.05, 0], fov: 38 }, k2: { ab: 1.12 }, ton: [[.3, 'gruppe', .7]] }),
  ]),
  ...bl('r', [ // ---- Zwoelf ----
    X('r1', [2.35, 1.72, 1.85], [2.0, 1.12, -.5], 48, { z: ['r1'], vor: .5, nach: .3, zeit: ['07:58', 'LEERGUT. GEFUNDEN.', -95], fig: ['gino', 'jona', 'eitel', 'erhan'], k2: { pos: [2.25, 1.68, 1.55] }, fokus: 'gino', blende: .25, ton: [[.3, 'glas', .6], [1.0, 'glas', .5]] }),
    X('r2', [2.35, 1.25, .95], [3.55, 1.95, -.1], 58, { z: ['r2'], vor: .2, nach: .1, fig: ['finn'], k2: { ziel: [3.75, 2.15, .1] }, scharf: 1.9, blende: .2, tiefe: 2 }),
    N('r3', 'finn', { vor: .1, nach: -2.4, fig: ['finn', 'mueser'], k: { ab: 1.1, win: .10 } }), { ...X('rm', [.05, 1.62, -3.55], [-.12, 1.60, -5.3], 46, { mit: ['r3'], dauer: 2.5, k2: { pos: [0, 1.62, -3.75] }, scharf: 1.6, blende: .25, ton: [[0, 'rollen', .7], [.2, 'glas', .8], [.9, 'glas', .8], [1.6, 'glas', .8]] }), block: 'rm' },
    N('r4', 'jona', { vor: .2, nach: .1, fig: ['jona', 'eitel'], k: { ab: 1.2, win: .08, fov: 35 }, k2: { ab: 1.0 } }), N('rp', 'gino', { z: undefined, dauer: 1.7, fig: ['gino', 'erhan'], k: { ab: 1.15, win: .05 }, k2: { ab: 1.0 }, ton: [[.35, 'uhr', 1.1], [.9, 'uhr', 1.1]] }), N('r5', 'gino', { vor: .05, nach: .15, fig: ['gino', 'erhan'], k: { ab: 1.05, win: -.06 } }),
    M('l4', { vor: .05, nach: -2.7, fig: ['mueser', 'kuzey'], k: { ab: 1.4, win: .04, fov: 38, vers: [0, -.06, 0] }, k2: { ab: 1.15 } }), X('lg', [2.1, 1.66, 2.75], [2.05, 1.16, -.4], 58, { mit: ['l4'], dauer: 2.9, fig: alle, k2: { pos: [1.9, 1.62, 2.35] }, fokus: 'gino', blende: .2, tiefe: 2, ton: [[0, 'gruppe', 1.2], [.3, 'lach:jona', .7], [1.2, 'lach:kuzey', .6]] }), N('l5', 'gino', { vor: 0, nach: .15, fig: ['gino', 'erhan', 'jona'], k: { ab: 1.1, win: .06 }, ton: [[0, 'gruppe', .5]] }),
    N('r6', 'sebastian', { fig: ['sebastian', 'lars'], k: { win: .12 } }), X('rb', [2.98, 1.60, .24], [4.5, 1.62, .20], 44, { dauer: 1.5, fig: [], k2: { pos: [3.18, 1.62, .22] }, scharf: 1.35, tiefe: .5, ton: [[.2, 'druck', 1], [1.0, 'pling', .7]] }), N('r7', 'kuzey', { vor: .1, nach: .3, fig: ['kuzey'], k: { win: .9, ab: 1.15 } }), N('r8', 'gino', { vor: .4, nach: 1.35, fig: ['gino', 'erhan', 'jona'], k: { ab: 1.18, win: -.06, fov: 35, vers: [0, -.04, 0] }, ton: [[-1.0, 'schluck', 1.2]] }),
  ]),
  ...bl('t', [ // ---- Leergut abholen ----
    { n: 'tr', dauer: 1.3, fig: ['jona'], k: { ding: 'handy', von: [.015, .02, .255], vers: [0, 0, 0], fov: 40 }, k2: { von: [.005, .01, .225] }, tiefe: .06, licht: TL, zeit: ['08:00', 'ES KLINGELT', -95], ton: [[.1, 'piep', 1.1], [.45, 'piep', 1.1], [.8, 'piep', 1.1]] },
    { n: 't1', z: ['t1'], vor: .15, nach: .1, fig: ['jona'], k: { ding: 'handy', von: [.01, .01, .27], vers: [0, -.035, 0], fov: 46 }, k2: { von: [0, 0, .24] }, tiefe: .06, licht: TL }, N('t2', 'jona', { vor: .2, fig: ['jona', 'gino', 'kuzey'], k: { win: .12 } }), { n: 't3', z: ['t3'], vor: .25, nach: .3, fig: ['jona'], k: { ding: 'handy', von: [0, .01, .26], vers: [0, -.035, 0], fov: 46 }, k2: { von: [0, 0, .22] }, tiefe: .06, licht: TL },
    X('tq', [4.10, 1.56, .35], [2.0, 1.34, .15], 60, { dauer: 2.0, fig: alle, k2: { pos: [3.95, 1.55, .35] }, fokus: 'jona', blende: .2, tiefe: 2, ton: [[.45, 'uhr', 1.1], [1.0, 'uhr', 1.1], [1.55, 'uhr', 1.1]] }),
    N('t4', 'erhan', { vor: .25, nach: .2, k: { win: .12, ab: 1.08 } }), N('t5', 'jona', { vor: .1, nach: .15, fig: ['jona', 'gino', 'kuzey', 'finn'], k: { win: -.10 } }),
    X('td', [4.05, 1.60, .55], [2.0, 1.32, .15], 60, { dauer: 1.6, fig: alle, k2: { pos: [3.95, 1.58, .55] }, fokus: 'jona', blende: .2, tiefe: 2, licht: NL, ton: [[.42, 'ausfall', 1], [.45, 'rollo', .9]] }),
    N('t6', 'jona', { vor: .35, nach: .3, fig: ['jona', 'gino', 'kuzey', 'finn'], licht: NL, k: { win: .08, ab: 1.0 } }), N('t7', 'erhan', { vor: .15, nach: .35, licht: NL, k: { win: -.10, ab: 1.0 }, k2: { ab: .9 } }),
    X('tk', [2.75, 1.30, .85], [4.5, 1.12, .20], 48, { dauer: 2.3, fig: [], k2: { pos: [3.05, 1.28, .70] }, scharf: 1.7, tiefe: 1, licht: NL, ton: [[.5, 'klopf', 1.2], [.87, 'klopf', 1.2], [1.24, 'klopf', 1.3]] }),
    M('t8', { vor: .3, nach: .25, fig: ['mueser'], licht: NL, k: { ab: 1.1, win: .10 } }), N('t9', 'gino', { vor: .25, nach: .35, fig: ['gino', 'eitel'], licht: NL, k: { ab: 1.05, win: -.05 } }),
    X('ende', [3.05, .78, .78], [4.42, .66, .18], 50, { dauer: 4.5, fig: [], k2: { pos: [2.90, 1.05, .70], ziel: [4.45, 1.02, .18] }, scharf: 1.7, tiefe: 1.2, licht: { fuell: 3.4, rim: 1.4 }, ton: [[.5, 'quietsch', 1], [1.3, 'schleif', 1], [2.05, 'glas', 1.2], [2.33, 'piep', 1.8], [2.5, 'wumm', 1.3], [4.1, 'ausfall', 1]] }),
  ]),
  { n: 'ab', schwarz: true, abspann: true, dauer: 3.2 },
];
export { bloecke } from './folge6_spiel.js';
