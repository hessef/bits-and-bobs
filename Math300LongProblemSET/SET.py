# ==================================================================
# Written by Fritz Hesse for Math 300 at Texas A&M University
# as a showcase of encoding SET cards to make them easy for a
# computer to designate as a set or not
# ==================================================================

import sys
from enum import Enum
import random

#enums for possible property values except
#for number, since that is already just an integer
class shape(Enum):
    diamond     = 0
    squiggle    = 1
    oval        = 2

class color(Enum):
    red     = 0
    purple  = 1
    green   = 2

class shading(Enum):
    open    = 0
    striped = 1
    solid   = 2

def print_card_prop(card):
    print(f"========== {card["Name"].upper()} ==========\nShape: {shape(card["Shape"]).name}")
    print(f"Color: {color(card["Color"]).name}\nShading: {shading(card["Shading"]).name}\nNumber: {card["Number"]}\n")

def check_if_valid_SET(card1, card2, card3):
    #check if each property is valid in order. If one is invalid, immediately return False
    for property in card1:

        if property != "Name": #don't check the names

            #since only valid combinations are all matching or all different,
            #the enums added together can only equal 0, 3, or 6 for valid SETs.
            #Other sums mean that two values match but the third does not
            if card1[property] + card2[property] + card3[property] not in [0, 3, 6]:
                return False
    
    #if all properties are checked and work, return True
    return True

def main():
    while(1):
        user_input = input("Press ENTER to generate three cards and evaluate. Type EXIT and press ENTER to exit.\n")
        
        if user_input.lower() == "exit": #check if user requested to exit
            break

        #start by creating three cards randomly
        card1 = {   "Name":     "Card 1",
                    "Shape":    random.randint(0,2),
                    "Color":    random.randint(0,2),
                    "Shading":  random.randint(0,2),
                    "Number":   random.randint(0,2)}
        
        card2 = {   "Name":     "Card 2",
                    "Shape":    random.randint(0,2),
                    "Color":    random.randint(0,2),
                    "Shading":  random.randint(0,2),
                    "Number":   random.randint(0,2)}
        
        card3 = {   "Name":     "Card 3",
                    "Shape":    random.randint(0,2),
                    "Color":    random.randint(0,2),
                    "Shading":  random.randint(0,2),
                    "Number":   random.randint(0,2)}
        
        #print the properties of each card
        print_card_prop(card1)
        print_card_prop(card2)
        print_card_prop(card3)

        #check if they form a valid SET
        if check_if_valid_SET(card1, card2, card3):
            print("SET is valid!")
        else:
            print("SET is not valid!")

if __name__ == '__main__':
    if main():
        sys.exit(0)
    else:
        sys.exit(1)