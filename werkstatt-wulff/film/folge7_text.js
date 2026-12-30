// Folge 7: Muruck – Drehbuch
const z = (id, wer, text, o = {}) => ({ id, wer, text, ...o }), rp = (id, text, laut = 1, o = {}) => ({ id, wer: 'mueser', text, laut, ...o }), ha = (id, wer, text, laut = 1) => ({ id, wer, text, laut, lacht: 1 }); // rp: Ruelpser, ha: echtes Lachen
export const zeilen = [
  // Die Hand im Automaten
  z('a1', 'finn', 'Da ist eine Hand.'), z('a2', 'jona', 'Danke, Finn.'), z('a3', 'gino', 'Er hat eine Flasche dabei. Also ist er nett.'), z('a4', 'gino', 'Angenehm. Gino.'),
  z('a5', 'erhan', 'Das ist Wulff. Der wohnt da.'), z('a6', 'lars', 'Erhan. Kein Mensch wohnt in einem Pfandautomaten.'), z('a7', 'kuzey', 'Alle anpacken! Zack, zack, zieht!'),
  z('a8', 'jona', 'Das ist kein Arm mehr. Das ist ein Bart.'), z('a9', 'finn', 'Und wo hört der auf?'), z('a10', 'sebastian', 'Acht Meter. Und noch kein Gesicht.'),
  z('a11', 'mueser', 'Sind das Spaghetti?'), z('a12', 'jona', 'Nein, Müser.'), z('a13', 'mueser', 'Schade. Die sind genau richtig.'), ha('l1', 'jona', 'HAHA-HAHA', 1.5),
  // Erhan hat recht
  z('e1', 'erhan', 'Gleich kommt die Lampe runter.'), z('e2', 'lars', 'Unsinn. Die habe ich selbst angeschraubt.'), z('e3', 'lars', 'Das war die Luftfeuchtigkeit.'), z('e4', 'erhan', 'Und gleich rutscht Lars aus.'), z('e5', 'lars', 'Ich rutsche niemals aus.'),
  z('e6', 'finn', 'Erhan! Du hast ja immer recht!'), z('e7', 'erhan', 'Das sage ich seit Jahren.'), z('e8', 'gino', 'Erhan! Schnell! Die Lottozahlen!'), z('e9', 'erhan', 'Du hast gar keinen Schein.'), z('e10', 'gino', 'Stimmt. Der Mann ist mir unheimlich.'),
  z('e11', 'mueser', 'Und was gibt es heute zu essen?'), z('e12', 'erhan', 'Nichts.'), z('e13', 'mueser', 'Jetzt bekomme ich Angst.'), z('e14', 'kuzey', 'Und wann haben wir Feierabend?'), z('e15', 'erhan', 'Heute nicht.'),
  z('e16', 'erhan', 'Und gleich nimmt der Bart den Jona mit.'), z('e17', 'jona', 'Also das ist jetzt wirklich der größte Quatsch.'),
  // Die Bart-Jagd
  z('j1', 'jona', 'Erhan hatte recht!'), z('j2', 'kuzey', 'Hinterher! Alle in die Wagen!'),
  z('w1', 'lars', 'Schneller, Sebastian! Rein technisch gesehen verlieren wir!'), z('w2', 'sebastian', 'Rein technisch gesehen sitzt du.'), z('w3', 'finn', 'Warum schieben wir eigentlich den Müser?'), z('w4', 'mueser', 'Bergab rolle ich von alleine.'), z('w5', 'finn', 'Hier ist aber kein Berg!'), z('w6', 'mueser', 'Doch. Ich.'),
  z('w7', 'gino', 'Kein Tropfen! Kein einziger Tropfen!'), z('w8', 'eitel', 'Ich passe.'), z('w9', 'kuzey', 'Achtung! Da vorne habe ich gerade gewischt!'),
  z('w11', 'erhan', 'Ihr seid spät.'), z('w12', 'jona', 'Erhan? Wie bist du so schnell hier?'), z('w13', 'erhan', 'Ich wusste ja, wo es hingeht.'),
  // Mueser steckt fest
  z('m1', 'finn', 'Er ist da drin. Hört ihr das?'), z('m2', 'jona', 'Einer muss da rein.'), z('m3', 'mueser', 'Gibt es da drin was zu essen?'), z('m4', 'gino', 'Bestimmt.'), z('m5', 'mueser', 'Dann mache ich das.'),
  z('m6', 'jona', 'Müser? Steckst du fest?'), z('m7', 'mueser', 'Nein. Ich wohne jetzt hier.', { fern: 1 }), z('m8', 'erhan', 'Gleich muss er rülpsen.'), z('m9', 'sebastian', 'Bitte nicht da drin.'), rp('bo', 'BÖÖÖÖÖRP', 1.7, { fern: 1 }),
  z('m10', 'finn', 'Oh nein! Der Druck kann nirgendwo hin!'), z('m11', 'erhan', 'Keiner drückt den roten Knopf.'), z('m12', 'kuzey', 'Welchen denn? Den hier?'), z('m13', 'erhan', 'Ja. Genau den.'), z('m14', 'mueser', 'Ich bin ein Vogel!'),
  // Das Bart-Karussell
  z('c1', 'wulff', 'Hui! Das ist ja wie auf der Kirmes!'), z('c2', 'lars', 'Wulff.'), z('c3', 'kuzey', 'Festhalten! Alle am Bart festhalten!'), z('c4', 'gino', 'Immer noch kein Tropfen!'), z('c5', 'eitel', 'Kontra.'), z('c6', 'finn', 'Mir ist schlecht!'), z('c7', 'mueser', 'Einmal gebrannte Mandeln, bitte.'),
  z('c8', 'erhan', 'Gleich kommt der Schaum.'), z('c9', 'sebastian', 'Welcher Schaum?'),
  // Die Schaumflut
  z('f1', 'finn', 'Sind alle da?'), z('f2', 'jona', 'Wo ist Gino?'), z('f3', 'gino', 'Hier! Und kein Tropfen Schaum drin!'), z('f4', 'mueser', 'Achtung! Hier kommt die Fähre!'), z('f5', 'kuzey', 'Das mache ich nicht sauber.'), z('f6', 'lars', 'Rein technisch gesehen ist es jetzt sauber.'),
  // Opa Wulff
  z('o1', 'kuzey', 'Zack, zack, flauschig!'), z('o2', 'wulff', 'Guten Morgen. Ist das hier die Frühschicht?'), z('o3', 'jona', 'Sind Sie Wulff?'), z('o4', 'wulff', 'Ja. Aber sagt ruhig Opa Wulff zu mir.'), z('o5', 'wulff', 'Moment. Da ist noch was im Bart.'),
  z('o6', 'wulff', 'Ein Flaschenöffner.'), z('o7', 'gino', 'Den suche ich seit Jahren!'), z('o8', 'wulff', 'Ein Locher.'), z('o9', 'kuzey', 'Dann war ich das ja gar nicht!'), z('o10', 'wulff', 'Das Herz Ass.'), z('o11', 'eitel', 'Darum habe ich immer verloren.'),
  z('o12', 'wulff', 'Eine Zimmerpflanze.'), z('o13', 'jona', 'Die gehört Herrn Kühl.'), z('o14', 'wulff', 'Und ein Schnitzel.'), z('o15', 'mueser', 'Opa!'),
  z('o16', 'jona', 'Und wie sind Sie in die Maschine gekommen?'), z('o17', 'wulff', 'Da fragt ihr am besten den Lars.'), z('o18', 'lars', 'Es war siebenundneunzig. Er sollte nur kurz die Dichtung festhalten.'), z('o19', 'sebastian', 'Und dann?'),
  z('o20', 'lars', 'Dann habe ich gesagt: Warte kurz. Ich bin gleich wieder da.'), z('o21', 'finn', 'Und dann?'), z('o22', 'lars', 'Dann war Feierabend.'), z('o23', 'jona', 'Und Sie haben die ganze Zeit gewartet?'), z('o24', 'wulff', 'Na ja. Er hat ja gesagt: kurz.'),
  z('o25', 'lars', 'Es tut mir leid, Wulff.'), z('o26', 'wulff', 'Ach was. Guck mal. Die Dichtung hält.'), z('o27', 'finn', 'Aber Sie waren doch der Kursleiter von Herrn Kühl!'), z('o28', 'wulff', 'Ja. Per Telefon. In der Trommel ist der Empfang super.'),
  // Maschine 7 wird repariert
  z('g1', 'finn', 'Dann reparieren wir die Maschine jetzt!'), z('g2', 'lars', 'Halt. Erst lesen wir die Anleitung.'), z('g3', 'eitel', 'Die liegt unter dem Tisch. Der hat gewackelt.'), z('g4', 'wulff', 'Das ist ein Ring. Der kommt da rein. Fertig.'), z('g5', 'kuzey', 'Zack, zack, dicht!'), z('g6', 'finn', 'Und einschalten!'),
  z('g7', 'lars', 'Rein technisch gesehen müsste sie jetzt laufen.'), z('g8', 'sebastian', 'Tut sie aber nicht.'), z('g9', 'erhan', 'Stecker.'), z('g10', 'lars', 'Nein, Erhan. Das wäre ja viel zu einfach.'), z('g11', 'erhan', 'Stecker.'),
  z('g12', 'jona', 'Der liegt da seit siebenundneunzig?'), z('g13', 'wulff', 'Ich dachte, das gehört so.'), z('g14', 'finn', 'Moment. Und womit lief die dann vorhin?'), z('g15', 'mueser', 'Mit mir.'), rp('br', 'BÖÖÖ', 1.0),
  z('g16', 'gino', 'Sie läuft! Darauf trinke ich!'), z('g17', 'jona', 'Du trinkst doch auf alles.'), z('g18', 'gino', 'Stimmt. Darauf auch.'), z('g19', 'wulff', 'Schön leise. Da könnte ich glatt wieder einziehen.'), z('g20', 'finn', 'Nein!'),
  z('o29', 'erhan', 'Ich habe es jeden Tag gesagt. Da klopft einer.'), z('o30', 'jona', 'Erhan. Es tut uns leid. Du hattest die ganze Zeit recht.'), z('o31', 'erhan', 'Das habe ich auch gesagt.'), ha('l2', 'wulff', 'HIHI-HIHI', 1.3),
  // Was heisst Muruck?
  z('n1', 'gino', 'Auf Opa Wulff!'), ha('l3', 'gino', 'HAHA-HAHA', 1.3),
  z('h1', 'wulff', 'Und? Was habe ich alles verpasst?'), z('h2', 'lars', 'Telefone haben jetzt kein Kabel mehr.'), z('h3', 'wulff', 'Und wie findet man die dann wieder?'), z('h4', 'finn', 'Gar nicht.'), z('h5', 'eitel', 'Man kann darauf Skat spielen.'), z('h6', 'wulff', 'Ganz allein? Das setzt sich nicht durch.'),
  z('h7', 'kuzey', 'Und die Mark ist weg!'), z('h8', 'wulff', 'Wer hat sie genommen?'), z('h9', 'gino', 'Ich war das nicht!'), z('h10', 'wulff', 'Und was kostet jetzt ein Eis?'), z('h11', 'sebastian', 'Zwei Euro. Pro Kugel.'), z('h12', 'wulff', 'Ich gehe wieder rein.'),
  z('h13', 'gino', 'Hier, Opa. Trink erst mal einen.'), z('h14', 'wulff', 'Ist der auch von siebenundneunzig?'), z('h15', 'gino', 'Nein. Der ist von heute früh.'),
  z('n2', 'mueser', 'Das Essen ist fertig!'), z('n3', 'finn', 'Der Teller ist aber leer.'), z('n4', 'mueser', 'Ich habe schon mal probiert.'), z('n5', 'erhan', 'Es gibt nichts. Habe ich gesagt.'), ha('l4', 'mueser', 'HAHA-HAHA-HAHA', 1.8),
  z('n6', 'wulff', 'Sag mal, Erhan. Was heißt eigentlich Muruck?'), z('n7', 'gino', 'Ein Tropfen.'), z('n8', 'jona', 'Das hat ihn noch nie jemand gefragt.'), z('n9', 'erhan', 'Endlich. Endlich fragt mal einer.'), z('n10', 'erhan', 'Also. Muruck, das heißt'),
  z('n11', 'kuehl', 'Ich bin wieder da! Und ich habe ein Zertifikat!'), z('n12', 'finn', 'Und was heißt das jetzt?'), z('n13', 'erhan', 'Muruck.'),
];
// Ausschnitte der echten Lacher: [von, bis, Tempo]
export const lachen = { l1: [0, 2.2], l2: [0, 2.3], l3: [0, 1.8], l4: [0, 3.2, .77] };
