# Ok time to create hangman, 

# Let us design it.

# We know the user inputs a character, we know we have a word bank as well
# we will use a python api for a a word bank

# the user will get an input
import random
words = [
    "Lantern", "Breeze", "Marble", "Whistle", "Orbit", "Crisp", "Tangle", "Saffron", "Glimmer", "Husk",
    "Cobweb", "Velvet", "Quiver", "Driftwood", "Nexus", "Riddle", "Pebble", "Fable", "Blunt", "Chisel",
    "Ripple", "Frost", "Ember", "Mirth", "Crate", "Jumble", "Plume", "Wrench", "Latch", "Snarl",
    "Timber", "Cloak", "Squint", "Murmur", "Grit", "Cinder", "Vault", "Tweak", "Sliver", "Hinge",
    "Bramble", "Gush", "Lurk", "Spindle", "Trudge", "Quirk", "Dapple", "Gnarl", "Whisk", "Glint"
]

# choose a random word

word = random.choice(words)
myar = ["_"] * len(word)
tries = 0
while tries < 6:
    print(''.join(myar))
    print()
    if "_" not in myar:
        print("you win ")
        break
    print("Pick a letter!")
    print()
    letterchoice = input().lower()
    print()
    guessed = set()
    while letterchoice.isalpha() == False:
        letterchoice = input("Please make sure you choose a letter!")
    while letterchoice in guessed:
        letterchoice = input("You have already guessed this letter!")
    mymap = {}
    for i, el in enumerate(word):
        el = el.lower()
        if el in mymap:
            mymap[el].append(i)
        else:
            mymap[el] = [i]
    
    if letterchoice in mymap:
        print("you guessed correct!")
        print()
        for index in mymap[letterchoice]:
            myar[index] = letterchoice
    else:
        print("you guessed wrong")
        print()
        tries += 1
        print(str(6 - tries) + " tries left")
        print()
