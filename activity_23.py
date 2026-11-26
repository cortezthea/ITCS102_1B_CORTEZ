# Act 23

def factorial(ans):
    no = 1
    for x in range(ans, 0, -1):
        no *= x
    return no


def greet_me():
    name = input("Enter your name:")
    greet = "Hello, " + name + "!"
    print(greet)


def box():
    b_size = int(input("Enter box size: "))

    for x in range(b_size):
        for y in range(b_size):
            if x == 0 or y == 0 or x == b_size - 1 or y == b_size - 1:
                print(y if x == 0 or y == b_size - 1 else 0, end=" ")
            else:
                print(" ", end=" ")
        print()


if __name__ == "__main__":
    print("output", factorial(2))
    print("output", factorial(4))
    print("output", factorial(6))
    print("output", factorial(1))
    print("output", factorial(3))
    print("output", factorial(5))

    print()
    greet_me()

    print()
    box()
