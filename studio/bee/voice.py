"""python voice.py out_dir   (run from the folder holding model/ and asr/)"""
import sys, os, json
src = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, src+"/..")
from talk import *
CARDS = [
 ("hook", "", "", [("This bee has two stomachs.", .3), ("And one of them is not for her.", .5)]),
 ("flower", "", "", [("She lands on a flower, and unrolls a tongue that works like a straw.", .25), ("She sips a tiny drop of nectar. And most of it is just water.", .4)]),
 ("tank", "", "", [("But she does not digest it.", .25), ("It goes into a separate tank, called the honey stomach.", .25), ("And a tiny valve keeps it apart from her own food.", .4)]),
 ("enzyme", "", "", [("Inside, her body adds enzymes. And the sugar starts to change.", .4)]),
 ("fly", "", "", [("She can visit a hundred flowers before the tank is full.", .25), ("Then she finds her way home, along paths in the sky that no human ever drew.", .4)]),
 ("comb", "", "", [("In the hive, the bees build cells of wax. Every one with six sides.", .25), ("And into each cell goes a drop of that nectar.", .4)]),
 ("fan", "", "", [("Then they beat their wings, hour after hour, until most of the water is gone.", .25), ("And the thin drop turns thick, and golden.", .3), ("Honey.", .5, .9)]),
 ("spoon", "", "", [("In her whole life, one bee makes about one twelfth of a teaspoon.", .5)]),
 ("quran", "", "", [("Fourteen hundred years ago, the Quran said: Your Lord inspired the bee.", .5), ("From their bellies comes a drink of different colors, in which there is healing for people.", .5, .95), ("Surely in that is a sign, for people who think.", 1.6, .93)]),
]
build(CARDS, sys.argv[1], blend(am_fenrir=.6, am_puck=.4), "en-us", "", json.load(open(src+"/../ayat.json")), speed=1.05)
