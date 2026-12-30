"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ('ask', 'Islam looks {r:DOWN}\non women?', '', [('People say Islam looks down on women.', 0.3), ('Then explain this.', 0.45)]),
 ('hook', 'He gave his {g:KNEE}\nas a step', 'Bukhari 4211', [('He led a whole nation. Yet he sat down by a camel, and offered his knee as a step, so his wife could climb up.', 0.45), ('That was the Prophet, peace be upon him.', 0.7)]),
 ('before', 'Before {o:ISLAM}...', 'Surah An-Nahl 16:58-59', [('But look at the world he came to. Some fathers were ashamed of a daughter.', 0.35), ('Some buried her alive.', 0.9, 0.93)]),
 ('ayah', 'Then came a {r:QUESTION}', 'Surah At-Takwir 81:8-9', [('Then the Quran warned them of a day,', 0.35), ('READ', '081008', 'when the girl who was buried alive is asked: for what sin was she killed?', 1.1, 0.94)]),
 ('rights', 'The Quran gave her {g:RIGHTS}', 'Surah An-Nisa 4:7, 4:4, 4:19', [('The Quran gave women a share of the inheritance.', 0.3), ('A marriage gift that belongs to her.', 0.3), ('And it told men: live with them in kindness.', 0.8)]),
 ('heard', 'A complaint {o:HEARD}', 'Al-Mujadila 58:1 · Ibn Majah 2063', [('One day, a woman came to complain about her husband.', 0.35), ('Someone in the same house could not hear all her words.', 0.35), ('But every word was heard by Allah.', 0.4), ('And He answered her, in the Quran.', 0.9)]),
 ('fatimah', 'He {g:STOOD UP} for her', 'Abu Dawud 5217', [('When his daughter Fatimah walked in, he stood up for her.', 0.35), ('He took her hand, kissed her, and gave her his own seat.', 0.9)]),
 ('sweep', 'Nobody thought to {r:TELL HIM}', 'Bukhari 458 · Muslim 956', [('There was a woman who used to sweep the mosque. One day, she was gone.', 0.4), ('She had died. And nobody thought to tell him.', 0.4), ('So he asked for her grave. He went there, and he prayed for her.', 1.0)]),
 ('cry', "For a mother's {g:HEART}", 'Bukhari 707', [('Sometimes he stood in prayer, and wanted to make it long.', 0.35), ('Then he heard a baby cry. And he made it short, so it would not be hard on the mother.', 0.9)]),
 ('mother', 'Who comes {o:FIRST}?', 'Bukhari 5971', [('A man asked him: who deserves my best company?', 0.3), ('Your mother. Then who? Your mother. Then who? Your mother.', 0.35), ('Then, your father.', 0.8)]),
 ('best', 'The {g:BEST} of you', 'Tirmidhi 1162', [('And he said: the best of you are those who are best to their women.', 1.0, 0.94)]),
 ('us', 'So look at {o:HOME}', '', [('So do not only ask how you treat your boss, or your friends.', 0.35), ('Ask how you spoke to your mother, your wife, your sister, your daughter, today.', 0.9)]),
 ('send', 'Send this to a woman\nwho is {g:PRECIOUS}', '', [('Send this to a woman who should know how precious she is.', 0.8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
