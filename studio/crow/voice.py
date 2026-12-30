"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ('ask', 'The first burial...\ntaught by a {r:BIRD}?', '', [('The first burial was taught by a bird.', 0.3), ('And the Quran tells us why.', 0.5)]),
 ('two', 'Two {o:BROTHERS}', "Surah Al-Ma'idah 5:27", [('Two sons of Adam each gave an offering to Allah.', 0.35), ('One was accepted. The other was not.', 0.8)]),
 ('envy', 'Then came {r:ENVY}', "Surah Al-Ma'idah 5:27", [('And envy started to burn. He told his brother: I will kill you.', 0.8)]),
 ('calm', 'The {g:CALM} answer', "Surah Al-Ma'idah 5:28", [('His brother said: even if you raise your hand against me, I will not raise mine.', 0.35), ('The One I fear is Allah.', 0.9)]),
 ('dark', 'And he {r:DID IT}', "Surah Al-Ma'idah 5:30", [('But he did it. He killed his own brother.', 0.5), ('And then, he had no idea what to do.', 0.8)]),
 ('ayah', 'A small black {o:TEACHER}', "Surah Al-Ma'idah 5:31", [('Then Allah sent him a teacher.', 0.45), ('READ', '005031', 'A crow, digging in the ground, to show him how to cover his brother.', 1.2, 0.94)]),
 ('sci', 'Crows and their {o:DEAD}', 'Swift & Marzluff, 2015', [('Today, scientists have watched crows gather around their own dead.', 0.35), ('They seem to learn from it, what is dangerous.', 0.8)]),
 ('regret', 'Too {r:LATE}', "Surah Al-Ma'idah 5:31", [('He cried: could I not even be like this crow?', 0.4), ('And he was filled with regret.', 0.9)]),
 ('us', 'It started so {r:SMALL}', '', [('But look at how it started. Not with a weapon.', 0.35), ('With one small thought: why him, and not me?', 0.9)]),
 ('do', 'So when you {o:FEEL} it...', '', [('So when you see a blessing on someone, pray for them.', 0.35), ('Then, for yours, ask Allah.', 0.9)]),
 ('send', 'Send this to a brother\nor sister you {g:LOVE}', '', [('Send this to a brother or sister you love.', 0.8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
