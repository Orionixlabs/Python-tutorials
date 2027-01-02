#print() is known as a  function.
#print("Hello world") The words inside brackets are known as argument
#Parameter is argument but blank.So sry future me if you dont understund.
#one can create their own funcions.

def hello(to = "world"):  #This creates a function called hello.It also creates default parameter called world  that can be changed.
    print("hello,",to)


def main():
    name = input("what's your name? ").strip().title()
    user_name = name.split() [0]  #N/B the [0] always has to be o in this case to avoid crashes if one name is inputed.
    print(f"Hello Sir.{user_name}")

main()