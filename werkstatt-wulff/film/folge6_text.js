// Folge 6: Leergut – Drehbuch
const z = (id, wer, text, o = {}) => ({ id, wer, text, ...o }), rp = (id, text, laut = 1) => ({ id, wer: 'mueser', text, laut }), ha = (id, wer, text, laut = 1) => ({ id, wer, text, laut, lacht: 1 }); // rp: Ruelpser, ha: echtes Lachen (ton/lachen.py)
export const zeilen = [
  // Maschine 7 ist offen. Und dann haben alle Zaehne.
  z('a1', 'jona', 'Und? Was ist da drin?'), z('a2', 'finn', 'Nichts. Nur Dampf.'),
  z('a3', 'sebastian', 'Jona. Du hast ja Zähne!'), z('a4', 'jona', 'Was? Du doch auch!'), z('a5', 'finn', 'Leute! Wir haben alle Zähne! Richtige! Einzelne!'), z('a6', 'lars', 'Unsinn. Das ist Kalk.'),
  z('a7', 'kuzey', 'Guckt mal! Ich kann pfeifen!'), z('a8', 'gino', 'Na toll. Jetzt klirrt die Flasche.'), z('a9', 'jona', 'Müser! Zeig mal deine.'), z('a11', 'jona', 'Da fehlt aber einer.'), z('a12', 'mueser', 'Der steckt noch in der Wurst.'),
  z('a13', 'finn', 'Und der goldene?'), z('a14', 'mueser', 'Das ist eine Sicherung. Sechzehn Ampere.'), ha('l1', 'jona', 'HAHA-HAHA', 1.5),
  z('a15', 'gino', 'Moment. Das ist ja meine.'), z('a16', 'jona', 'Was macht deine Flasche in der Waschmaschine?'), z('a17', 'gino', 'Oh nein. Mein Leergut!'),
  // Ginos Schrank ist leer
  z('b1', 'gino', 'Weg! Alles weg! Mein ganzes Leergut!'), z('b2', 'finn', 'Wie viele Flaschen waren das denn?'), z('b3', 'gino', 'Achthundert.'), z('b4', 'finn', 'Und seit wann sammelst du die?'), z('b5', 'gino', 'Seit Montag.'),
  z('b6', 'jona', 'Gino. Du hast ein Problem mit Alkohol.'), z('b7', 'gino', 'Ja. Er ist alle.'), z('b8', 'gino', 'Das war kein Pfand. Das war mein Sommerurlaub.'),
  z('b9', 'lars', 'Keiner fasst was an. Das ist jetzt ein Tatort. Ich übernehme den Fall.'), z('b10', 'jona', 'Du hast noch nie einen Fall gelöst.'), z('b11', 'lars', 'Aber auch noch nie einen verloren.'),
  z('b12', 'kuzey', 'Leute! Die Kantine macht auf!'), z('b13', 'mueser', 'Kantine?'), z('b14', 'mueser', 'Der Täter ist in der Kantine.'), z('b15', 'lars', 'Und woher weißt du das?'), z('b16', 'mueser', 'Da gibt es Schnitzel.'),
  // Kantine
  z('k1', 'mueser', 'Da steht Gemüse.'), z('k2', 'jona', 'Gemüse ist gesund.'), z('k3', 'mueser', 'Zweite Amtshandlung. Gemüse ist ab heute verboten.'), z('k4', 'kuzey', 'Darfst du das überhaupt?'), z('k5', 'mueser', 'Ich bin Chef. Ich darf alles. Außer Treppen.'),
  z('k6', 'mueser', 'Achtung.'), z('k7', 'sebastian', 'Das sagt man vorher!'),
  z('s1', 'lars', 'Müser! Hier ist Rauchen auch verboten!'), z('s2', 'mueser', 'Ich rauche nicht. Ich räuchere.'),
  z('s3', 'jona', 'Müser? Was kaust du da?'), z('s4', 'mueser', 'Das Gemüse.'), z('s5', 'jona', 'Das war der Weihnachtsbaum.'), z('s6', 'mueser', 'Deshalb die Nadeln.'), ha('l2', 'kuzey', 'HAHA-HAHA', 1.4),
  // Das Verhoer
  z('v1', 'lars', 'Eitel! Wo waren Sie letzte Nacht?'), z('v2', 'eitel', 'Neben dir.'), z('v3', 'lars', 'Kann das jemand bezeugen?'), z('v4', 'eitel', 'Du.'),
  z('v5', 'lars', 'Kuzey! Geben Sie es zu!'), z('v6', 'kuzey', 'Ja! Ich war es! Die Kekse, der Locher und die Fußmatte!'), z('v7', 'lars', 'Wir suchen Flaschen.'), z('v8', 'kuzey', 'Ach so. Nee. Dann nicht.'),
  z('v9', 'lars', 'Müser! Was haben Sie dazu zu sagen?'), rp('m1', 'BÖÖÖRP', 1.3), z('v10', 'eitel', 'Er sagt: Er will seinen Anwalt.'), z('v11', 'mueser', 'Und Pommes.'),
  z('v12', 'lars', 'Finn! Stehen Sie auf!'), z('v13', 'finn', 'Au.'), z('v14', 'lars', 'Und du, Erhan?'), z('v15', 'erhan', 'Die sind im Pfandautomaten.'), z('v16', 'lars', 'Die Fragen stelle ich!'), z('v17', 'erhan', 'Muruck.'),
  // Der Pfandautomat
  z('p1', 'finn', 'Der geht nicht. Da ist die Sicherung durch.'), z('p2', 'jona', 'Was für eine denn?'), z('p3', 'finn', 'Sechzehn Ampere.'), z('p4', 'mueser', 'Nein.'), z('p5', 'gino', 'Müser. Bitte. Es ist für die Gruppe.'), z('p6', 'mueser', 'Der ist angewachsen.'),
  z('p7', 'sebastian', 'Das haben wir gleich.'), z('p8', 'kuzey', 'Und alle zusammen! Zieht!'), z('p9', 'mueser', 'Jetzt zieht es.'),
  z('p10', 'jona', 'Gino. Der kennt deinen Namen.'), z('p11', 'gino', 'Wir sind per Du.'), z('p12', 'gino', 'So. Eine Flasche. Fünfundzwanzig Cent.'), z('p13', 'finn', 'Warum wackelt der so?'), z('p14', 'erhan', 'Gleich spuckt der.'), z('p15', 'jona', 'Jetzt nicht, Erhan.'),
  // Flaschenschlacht
  z('q1', 'kuzey', 'Alle in Deckung! Zack, zack!'), z('q2', 'eitel', 'Kontra.'), z('q3', 'eitel', 'Re.'), z('q4', 'finn', 'Ist es vorbei?'), z('q5', 'mueser', 'Lass mich mal.'), rp('m2', 'BÖÖÖÖÖRP', 1.7), z('q6', 'mueser', 'Der hatte nur Blähungen.'), ha('l3', 'lars', 'HAHA-HAHA', 1.4),
  // Zwoelf
  z('r1', 'gino', 'Zehn. Elf. Zwölf. Das sind ja nur zwölf!'), z('r2', 'finn', 'Leute? Da oben ist ein Rohr. Das geht direkt zu Maschine sieben.'), z('r3', 'finn', 'Die wäscht die Flaschen. Und dann kommen sie zurück in deinen Schrank.'),
  z('r4', 'jona', 'Gino. Du hast achthundertmal dieselben zwölf Flaschen abgegeben.'), z('r5', 'gino', 'Dann hab ich ja fast nichts getrunken!'), ha('l4', 'mueser', 'HAHA-HAHA-HAHA', 1.8), ha('l5', 'gino', 'HAHA-HAHA', 1.3),
  z('r6', 'sebastian', 'Und wer hat das ganze Pfand bezahlt?'), z('r7', 'kuzey', 'Da steht: Herr Kühl.'), z('r8', 'gino', 'Guter Mann.'),
  // Leergut abholen
  z('t1', 'kuehl', 'Hier Kühl! Mein Kursleiter ist verschwunden!', { tel: 1 }), z('t2', 'jona', 'Der Herr Wulff? Wo ist er denn hin?'), z('t3', 'kuehl', 'Er sagt, er muss noch Leergut abholen.', { tel: 1 }),
  z('t4', 'erhan', 'Gleich geht das Licht aus.'), z('t5', 'jona', 'Erhan. So ein Quatsch.'), z('t6', 'jona', 'Zufall.'), z('t7', 'erhan', 'Und gleich klopft es.'), z('t8', 'mueser', 'Hoffentlich hat der Schnitzel dabei.'), z('t9', 'gino', 'Herein?'),
];
// Ausschnitte der echten Lacher: [von, bis, Tempo]
export const lachen = { l1: [0, 2.2], l2: [0, 2.2], l3: [0, 2.4], l4: [0, 3.4, .77], l5: [0, 1.7] };
