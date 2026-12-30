"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ('hook', '300 years... {r:+ 9}?', 'Surah Al-Kahf 18:25', [('They slept for three hundred years. Then the Quran adds nine.', 0.4), ('Why nine?', 0.7)]),
 ('who', 'They left {r:EVERYTHING}', 'Surah Al-Kahf 18:13-16', [('They were young. They believed in Allah, but their people did not.', 0.4), ('So they left everything, and hid in a cave.', 0.7)]),
 ('sleep', 'They asked for {g:MERCY}', 'Surah Al-Kahf 18:10-11', [('They asked Allah for mercy.', 0.35), ('And He put them to sleep, for centuries.', 0.7)]),
 ('sun', 'Even the {o:SUN} turned', 'Surah Al-Kahf 18:17', [('When the sun rose, it leaned away from their cave.', 0.35), ('When it set, it passed them by.', 0.7)]),
 ('dog', 'At the door... their {g:DOG}', 'Surah Al-Kahf 18:18', [('Allah turned them to the right, and to the left, as they slept.', 0.4), ('And their dog lay at the entrance, with its paws stretched out.', 0.8)]),
 ('wake', '"Maybe... {o:A DAY}?"', 'Surah Al-Kahf 18:19', [('Then they woke up. One asked: how long did we sleep?', 0.4), ('A day, they said. Or part of a day.', 0.8)]),
 ('ayah', 'The real {r:NUMBER}', 'Surah Al-Kahf 18:25', [('But the Quran says:', 0.5), ('READ', '018025', 'They stayed in their cave three hundred years, and nine more.', 1.1, 0.94)]),
 ('nine', 'So why {r:+ 9}?', 'explained by Ibn Kathir', [('Now count three hundred years by the sun.', 0.45), ('Then count the same time by the moon.', 0.45), ('You get three hundred and nine.', 1.0)]),
 ('both', 'One sleep. {o:TWO} calendars.', 'Surah Al-Kahf 18:25-26', [('One sleep. Two calendars. Both in one short verse.', 0.5), ('But the true count was always with Allah.', 0.8)]),
 ('us', 'What did you leave for {g:HIM}?', '', [('They left their homes for Allah. And He took care of them, even while they slept.', 0.9, 0.95)]),
 ('send', 'Send this to someone who\ngave something {r:UP} for Allah', '', [('Send this to someone who gave something up for Allah.', 0.8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
