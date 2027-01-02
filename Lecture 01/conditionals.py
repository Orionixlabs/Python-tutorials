def Conditions0():
    x = int(input("What's X? :")) 
    y = int(input("Whats y? :"))
    if x > y:
        print("X is greater than y")  #If statements are used to check if a condition is met
    elif x < y:
        print("x is less than y") # elif is still checks if  another condition is met
    else:
        print("x is equalse to y")  #else  produces a set output if all above conditions aren't met


Conditions0()

def Conditions1():
    x = int(input("What's X? :"))
    y = int(input("Whats y? :"))
    if x < y or x > y: #or can be used to compare two conditions in an if statement
        print("x is not equal to y")

Conditions1()


