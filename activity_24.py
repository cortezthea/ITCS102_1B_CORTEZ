#Act no. 24
#connected to no. 23

import os

from activity_23 import factorial
from activity_23 import greet_me
from activity_23 import box

while True:
    print("SELECT AN OPTION:")
    print("1 - Factorial")
    print("2 - Greet Me")
    print("3 - Box")
    print("4 - Exit")
    choose = int(input("Please type of your choice: "))

    if choose == 1:
        os.system('cls')
        print("FACTORIAL")
        num = int(input("Enter any number: "))
        print(factorial(num))
        continue

    elif choose == 2:
        os.system('cls')
        print("GREETINGS")
        greet_me()
        continue

    elif choose == 3:
        os.system('cls')
        print("BOX")
        box()
        continue

    elif choose == 4:
        print("Exited program")
        break

    else:
        print("Invalid choice!")
        continue
