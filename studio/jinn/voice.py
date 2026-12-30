"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ('ask', 'The {o:JINN} answered it\nbetter than US', '', [('One question. Asked thirty one times.', 0.25), ('And the jinn answered it better than us.', 0.5)]),
 ('surah', 'The surah that keeps {r:ASKING}', 'Surah Ar-Rahman 55', [('It is in Surah Ar-Rahman.', 0.3), ('From verse thirteen, the same question keeps coming back, again and again.', 0.8)]),
 ('ayah', 'The {r:QUESTION}', 'Surah Ar-Rahman 55:13', [('The question is:', 0.4), ('READ', '055013', 'which of the favours of your Lord will you both deny?', 1.2, 0.94)]),
 ('both', 'Wait... {o:BOTH}?', 'Surah Ar-Rahman 55:14-15, 33', [('Did you notice? It says both. Who are the two?', 0.4), ('Humans. And jinn.', 0.8)]),
 ('list', 'Look what He {g:LISTS}', 'Surah Ar-Rahman 55:5-24', [('And look at what He lists.', 0.3), ('The sun. The moon. Fruit, and grain. Two seas that meet. Pearls. Ships like mountains.', 0.9)]),
 ('story', 'They stayed {r:SILENT}', 'Tirmidhi 3291', [('One day, the Prophet, peace be upon him, recited it to his companions.', 0.35), ('They stayed silent.', 0.6), ('He told them: the jinn gave a better answer than you.', 0.8)]),
 ('answer', 'What the jinn {g:SAID}', 'Tirmidhi 3291', [('Every time they heard the question, they replied:', 0.45), ('Our Lord, we deny none of Your favours. All praise is Yours.', 1.2, 0.93)]),
 ('us', 'Now count {o:YOURS}', '', [('Now count yours. The breath you just took.', 0.35), ('The eyes watching this. The people waiting for you at home.', 0.8)]),
 ('why', 'Why {r:31} times?', '', [('Maybe He asks again and again, because we forget again and again.', 0.9)]),
 ('send', 'Send this, and ask them\nto name {g:ONE} blessing', '', [('Send this to someone, and ask them to name one blessing.', 0.8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
