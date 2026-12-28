"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ("hook", "You woke up {o:RICH} today", "", [("You woke up rich today.", .4), ("And you probably did not notice.", .6)]),
 ("three", "He named just {o:THREE} things", "Tirmidhi 2346 (hasan)", [("The Prophet, peace be upon him, named just three things.", .6)]),
 ("safe", "1. You are {g:SAFE}", "Tirmidhi 2346 (hasan)", [("One. You woke up safe in your home.", .6)]),
 ("health", "2. You are {g:HEALTHY}", "Tirmidhi 2346 (hasan)", [("Two. Your body is healthy.", .6)]),
 ("food", "3. You have {g:FOOD}", "Tirmidhi 2346 (hasan)", [("Three. You have food for the day.", .4), ("Not for the year. Just for today.", .7)]),
 ("world", "As if the whole {o:WORLD}\nis yours", "Tirmidhi 2346 (hasan)", [("If you have these three, it is as if the whole world was gathered for you.", 1.0, .95)]),
 ("phone", "But we count what\n{r:THEY} have", "", [("But what do we do? We pick up our phones, and count what other people have.", .8)]),
 ("count", "“You could {o:NEVER} count them”", "Quran 14:34 · meaning", [("And Allah says: If you tried to count His blessings, you could never count them all.", 1.0, .95)]),
 ("ask", "And if one is {r:MISSING}?", "Quran 2:186", [("And if one of the three is missing for you today, ask Him.", .4), ("He is near.", .9, .9)]),
 ("tomorrow", "Before you touch your phone", "", [("So tomorrow, before you touch your phone, say:", .4), ("Alhamdulillah.", 1.0, .92)]),
 ("send", "Send this to someone who\nneeds it {g:TODAY}", "", [("Send this to someone who needs it today.", .8)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=0.98)
