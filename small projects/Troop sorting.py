#This is not something serious im just trying to learn conditionals so bare with my trash code.

def userinfo():
    name =  input("what's your Name? ").strip().title()
    first_name = name.split() [0]
    print(f"Hello {first_name}. I'm Anakin and today we will be sorting you into groups")




def sorting():
    print("There will be two groups, mine and for master Obi-wan.You will be sorted acording to age! Younglings will go to master obi-wan and padwans will go to my group.")
    #I definetley don't want Anakin to have the youglings again.😅
    age = int(input("How old are you? "))
    if age <= 12:
        print("welcome young padawan. I'll  make you become a gret jedi knight")
    else:
        print("You will be sorted to Master oni-wan's group. May the force be with you.")


userinfo() 
sorting()