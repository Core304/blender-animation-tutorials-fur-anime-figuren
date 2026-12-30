"""Zehn feste Stimmen: einmal entwerfen (Qwen3-TTS VoiceDesign), danach immer dieselbe Vorlage aus ton/stimmen/ benutzen.
   /opt/tts/bin/python ton/stimmen.py <anzahl> [namen...]   -> build/ton/design/<name>_<n>.wav"""
import sys, torch, soundfile as sf
B = ' Native speaker of standard German (Hochdeutsch), no accent, no dialect. Close microphone, dry studio sound, natural conversational acting like in a TV series, clear articulation, relaxed pace, not shouting.'
S = {
 'lars': ('A mature man with a deep, warm, resonant bass-baritone voice. Calm, authoritative, a know-it-all explaining patiently, slightly smug and dry.', 'Also, rein technisch gesehen ist das ganz einfach. Das Ventil öffnet, das Wasser läuft, und der Motor startet. So steht es im Handbuch, und das habe ich gelesen.'),
 'eitel': ('An elderly man with a gravelly, slightly thin and creaky voice. Laid-back, unhurried, dry humour, a bit bored, mumbling charm but still clear.', 'Lasst mich mal in Ruhe spielen, Leute. Ich hab hier ein ganz gutes Blatt auf der Hand. Die Maschine läuft auch morgen noch, glaubt mir.'),
 'gino': ('A young man with a light, slightly husky tenor voice. Cheeky, easy-going, relaxed, charming, always in a good mood.', 'Ach komm, jetzt entspann dich mal. Wir machen kurz Pause, trinken was Kaltes, und danach sieht die Welt doch gleich ganz anders aus.'),
 'finn': ('A very young man with a bright, soft, slightly nasal tenor voice. Friendly, a little absent-minded and hesitant, curious and nerdy.', 'Warte mal, ich hab das gerade gemessen. Da liegt eigentlich gar keine Spannung an. Komisch, oder? Vielleicht halte ich das Gerät auch falsch herum.'),
 'jona': ('A young adult man with a clear, smooth, confident medium-low baritone voice. Quick-witted, sarcastic, deadpan dry comedic timing, even and relaxed, a smile in the voice.', 'Also ich hab ja schon viel gesehen, aber das hier ist wirklich etwas Besonderes. Wir haben genau einen Plan, und der ist leider auch noch kaputt.'),
 'sebastian': ('A young adult man, around thirty, with a calm, warm, slightly husky medium-pitched baritone voice. Youthful but composed, experienced, patient, understated and dry.', 'Ich kenne die Anlage jetzt schon ein paar Jahre. Wenn sie so klingt, dann will sie was. Wir schauen uns das in Ruhe an, und dann läuft sie wieder.'),
 'erhan': ('A middle-aged man with a raspy, gravelly, low-pitched smoky baritone voice. Calm, grumbling under his breath, stubborn and sulky, low volume, slow and never raising his voice.', 'Ich hab das gleich gesagt, aber auf mich hört ja keiner. Das hätte ich alles viel besser gemacht. Am Ende habe ich nämlich immer recht.'),
 'kuezey': None,
 'kuzey': ('A middle-aged man with a bright, energetic, slightly high and round tenor voice. Hurried, lively, bustling and warm, speaks briskly but every word is clear.', 'So, das hier ist sauber, das da ist auch sauber, und jetzt schnell weiter. Ich will heute pünktlich nach Hause. Schnell, schnell, wir haben keine Zeit.'),
 'kuehl': ('A middle-aged man with a very nasal, haughty, sharp, pinched and rather high tenor voice. Arrogant, impatient, condescending, precise clipped diction, a pompous department manager.', 'So geht das nicht, meine Herren. Das ist alles völlig falsch. Wenn man hier nicht alles selbst macht, dann funktioniert in dieser Abteilung überhaupt nichts.'),
}
S['mueser'] = ('A very big, heavy, jolly middle-aged man with a very deep, round, rumbling bass voice from a huge belly. Good-natured, cosy, unhurried, content, a bit short of breath, chuckling warmth, deadpan and dry.', 'Also ich sag mal so. Wenn man Hunger hat, dann muss man was essen. Und wenn man keinen Hunger hat, dann isst man eben, bis er wiederkommt.')
S['wulff'] = ('A very old, tiny, kind-hearted grandpa with a high, thin, wobbly, slightly hoarse and breathy voice. Cheerful, sweet, cosy, unhurried storyteller, twinkling and mischievous, a gentle old wizard.', 'Ach, da seid ihr ja. Ich habe schon ein bisschen gewartet, aber das macht gar nichts. Ich hatte Kekse dabei, und es war immer schön warm.')
S.pop('kuezey')
if __name__ == '__main__':
    from qwen_tts import Qwen3TTSModel
    n = int(sys.argv[1]); namen = sys.argv[2:] or list(S); torch.set_num_threads(4)
    m = Qwen3TTSModel.from_pretrained('/opt/modelle/design', device_map='cpu', dtype=torch.float32)
    import time
    for i in range(int(__import__("os").environ.get("AB", 0)), n):
        for a in range(0, len(namen), 3):
            g = [k for k in namen[a:a + 3] if not __import__('os').path.exists(f'build/ton/design/{k}_{i}.wav')]; t0 = time.time()
            if not g: continue
            torch.manual_seed(100 + i); w, sr = m.generate_voice_design(text=[S[k][1] for k in g], language=['German'] * len(g), instruct=[S[k][0] + B for k in g], max_new_tokens=190)
            for k, x in zip(g, w): sf.write(f'build/ton/design/{k}_{i}.wav', x, sr); print(k, i, round(len(x) / sr, 1), round(time.time() - t0), flush=True)
