"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ("hook", "They built a {r:FIRE}\nfor one man", "Quran 37:97", [("They built a great fire. For just one man.", .6)]),
 ("idols", "His only {o:CRIME}?", "Quran 21:58-66", [("His name was Ibrahim, peace be upon him.", .35), ("He told his people: Stop worshipping idols that cannot even speak.", .6)]),
 ("burn", "“{r:BURN} him!”", "Quran 21:68", [("They had no answer. So they shouted: Burn him!", .7)]),
 ("alone", "Imagine {o:THAT} moment", "", [("Imagine it. Everyone is against you. And the flames are right in front of you.", .7, .95)]),
 ("words", "“Allah is {g:ENOUGH} for us”", "Bukhari 4563", [("As he was thrown in, he said:", .4), ("Allah is enough for us, and He is the best protector.", 1.0, .92)]),
 ("ayah", "Then Allah {o:SPOKE} to the fire", "Surah Al-Anbiya 21:69", [("Then Allah spoke to the fire.", .7, .95), ("READ", "021069", "O fire, be cool, and safe, for Ibrahim.", 1.3, .9)]),
 ("obey", "Even fire {g:OBEYS} Him", "", [("Fire only burns because Allah lets it.", .4), ("And that day, it obeyed Him.", .9, .95)]),
 ("same", "The {o:SAME} words", "Bukhari 4563 · Quran 3:173", [("Years later, an army gathered against the Prophet, peace be upon him.", .35), ("And he said those very same words.", .8)]),
 ("us", "Maybe you have a {r:FIRE} too", "", [("Maybe you are facing a fire of your own.", .4), ("A debt. An illness. A fear you have told no one.", .8, .95)]),
 ("dua", "Say what {g:HE} said", "", [("So say what he said.", .4), ("Allah is enough for me.", 1.1, .9)]),
 ("send", "Send this to someone\nwalking through {r:FIRE}", "", [("Send this to someone who is walking through fire.", .8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
