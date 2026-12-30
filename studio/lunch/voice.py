"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ('ask', '{o:100} years old...\nand still FRESH?', '', [('This lunch stayed fresh for one hundred years.', 0.3), ('And it is in the Quran.', 0.5)]),
 ('town', 'A town of {r:RUINS}', 'Surah Al-Baqarah 2:259', [('A man once passed a ruined town. Empty. Silent.', 0.35), ('He wondered how it could ever be brought back to life by Allah.', 0.7)]),
 ('sleep', 'The {o:ANSWER}', 'Surah Al-Baqarah 2:259', [('So he was shown.', 0.3), ('He died, right there. And stayed that way, for a hundred years.', 0.4), ('Then he was brought back.', 0.8)]),
 ('howlong', 'How {o:LONG}?', 'Surah Al-Baqarah 2:259', [('How long did you stay? he was asked.', 0.3), ('A day, he said. Or part of a day.', 0.4), ('No. You stayed a hundred years.', 0.9)]),
 ('food', 'Look at your {g:FOOD}', 'Surah Al-Baqarah 2:259', [('Look at your food, and your drink.', 0.35), ('They had not changed at all.', 0.8)]),
 ('donkey', 'Now look at your {r:DONKEY}', 'Surah Al-Baqarah 2:259', [('Now look at your donkey.', 0.45), ('Only bones were left.', 0.9)]),
 ('ayah', 'Then... it {g:MOVED}', 'Surah Al-Baqarah 2:259', [('And then, in front of his eyes:', 0.4), ('READ', '002259', 'look at the bones, how We raise them, and then cover them with flesh.', 1.6, 0.94)]),
 ('same', '{o:ONE} place. {r:TWO} clocks.', '', [('Think about that. Same place. Same hundred years.', 0.35), ('The food did not age a day. The donkey turned to bones.', 0.4), ('Even time obeys Him.', 0.9)]),
 ('know', '"Now I {g:KNOW}"', 'Surah Al-Baqarah 2:259', [('And the man said: I know that there is nothing too hard for Allah.', 0.9)]),
 ('us', 'What looks {r:DEAD} to you?', '', [('So what looks dead in your life? A hope? A dream? A heart?', 0.45), ('He brings back bones. He can bring that back too.', 0.9)]),
 ('send', 'Send this to someone\nwho lost {g:HOPE}', '', [('Send this to someone who has lost hope.', 0.8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
