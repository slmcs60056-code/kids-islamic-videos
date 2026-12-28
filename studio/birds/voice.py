"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ("hook", "Who feeds the {o:BIRDS}?", "", [("Every morning, this bird wakes up with nothing.", .5)]),
 ("nothing", "No {r:BACKUP PLAN}", "", [("No savings. No fridge. No salary.", .6)]),
 ("out", "Leaves {r:HUNGRY}...\ncomes home {g:FULL}", "", [("She leaves her nest hungry.", .5), ("And she comes home full.", .8)]),
 ("hadith", "If you {g:TRUSTED} Him\nas He deserves", "Tirmidhi 2344 (sahih)", [("The Prophet, peace be upon him, said:", .3), ("If you truly trusted Allah, the way He deserves, He would provide for you, just as He provides for the birds.", 1.0, .95)]),
 ("notice", "But did you {o:NOTICE}?", "", [("But did you notice something?", .4), ("The bird does not stay in the nest.", .7)]),
 ("part", "She does {o:HER} part", "", [("She flies. She searches. She tries again.", .5), ("Her wings do the work. But her food comes from Allah.", .9)]),
 ("mean", "This is {g:TAWAKKUL}", "", [("That is tawakkul.", .4, .92), ("You move your wings. And you trust Allah with the rest.", .9)]),
 ("us", "And then there is {r:US}", "", [("Now look at us. A full fridge. And a heart full of worry about tomorrow.", .8)]),
 ("ayah", "He provides for {o:IT}...\nand for {g:YOU}", "Surah Al-Ankabut 29:60", [("But the Quran says:", .5), ("READ", "029060", "How many creatures do not carry their own provision.", .35, .93), ("MORE", "Allah provides for them, and for you.", 1.3, .92)]),
 ("fly", "So tomorrow... {g:FLY}", "", [("So tomorrow, go out. Apply again. Try again. Ask again.", .5), ("And leave the result with Allah.", .9, .95)]),
 ("send", "Send this to someone\nworried about {o:TOMORROW}", "", [("Send this to someone who is worried about tomorrow.", .8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
