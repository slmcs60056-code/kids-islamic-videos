"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ("hook", "", "", [("Here is your job.", .25), ("Build an animal that can live in the desert.", .5)]),
 ("feet", "", "", [("First problem. The sand is soft, and her legs just sink.", .3), ("So you give her wide, padded feet, that spread her weight.", .3), ("Now she can walk.", .5)]),
 ("hump", "", "", [("But out here, there is no food for days.", .3), ("So you build a hump on her back, and pack it with fat. Up to thirty six kilos.", .3), ("It is not water. It is fuel.", .5)]),
 ("eyes", "", "", [("Then the wind comes, and throws sand in her eyes.", .3), ("So you give her two rows of long lashes.", .2), ("And a third eyelid, that wipes the sand away.", .25), ("And nostrils that shut like doors.", .5)]),
 ("nose", "", "", [("But every time she breathes out, she loses water.", .3), ("So you fold the inside of her nose into tiny passages, that catch the water, and give it back.", .5)]),
 ("drink", "", "", [("At last, she finds water.", .3), ("And she drinks a hundred litres in ten minutes.", .5)]),
 ("blood", "", "", [("But that much water, that fast, can burst ordinary blood cells.", .3), ("So you make hers oval, and let them swell to more than twice their size.", .6)]),
 ("reveal", "", "", [("There. You built a camel.", .8), ("No. You did not.", .45, .95), ("Allah made it.", 1.1, .9)]),
 ("quran", "", "", [("And in the Quran, He asks us:", .45), ("Do they not look at the camels, how they are created?", 2.0, .92)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=1.05, tail=2.4)
