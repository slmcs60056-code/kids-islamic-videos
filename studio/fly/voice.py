"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ('hook', 'Can YOU make a {r:FLY}?', '', [('Can you make a fly?', 0.35), ('Not a toy. A real, living fly.', 0.6)]),
 ('mars', 'We reached {o:MARS}...', '', [('We walked on the moon. We sent robots to Mars.', 0.4), ('But the Quran gave a challenge that still stands.', 0.7)]),
 ('ayah', 'One tiny {r:CHALLENGE}', 'Surah Al-Hajj 22:73', [('Allah says:', 0.5), ('READ', '022073', 'Those you call upon besides Allah will never create a fly.', 0.35, 0.94), ('MORE', 'Even if they all came together for it.', 1.0, 0.94)]),
 ('inside', 'Look {o:CLOSER}', 'about the housefly', [('Now look closer at that tiny thing.', 0.35), ('Thousands of lenses in each eye.', 0.35), ('Wings that beat about two hundred times a second.', 0.7)]),
 ('steal', 'Then it gets {o:STRANGER}', 'Surah Al-Hajj 22:73', [('Then the verse says something even stranger.', 0.4), ('If the fly takes something from them, they cannot get it back.', 0.8)]),
 ('sugar', 'Why {r:NOT}?', 'how a housefly eats', [('Why not? Well, a fly cannot chew.', 0.4), ('So it drips saliva on your sugar, and melts it. Then it drinks it.', 0.4), ('Before you even chase it, that sugar is gone.', 0.8)]),
 ('weak', '{r:WEAK}... and {r:WEAK}', 'Surah Al-Hajj 22:73', [('So the verse ends: weak is the one who asks. And weak is the one who is asked.', 0.9, 0.95)]),
 ('us', 'So who do {o:WE} ask?', '', [('So why do we run to people first, when nobody can win against a fly?', 0.6), ('Ask the One who made it. Ask Allah.', 0.9, 0.95)]),
 ('send', 'Send this to someone\nwho needs to {g:ASK} Him', '', [('Send this to someone who needs to ask Allah today.', 0.8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
