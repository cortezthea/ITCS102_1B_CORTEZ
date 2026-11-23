#Act 23 
#python function (def)
# syntax: def function_name (parameter)

def factorial (ans):
    no = 1
    for x in range (ans, 0, -1):
        no *= x
    return no

print ("output", factorial(2))
print ("output", factorial(4))
print ("output", factorial(6))
print ("output", factorial(1))
print ("output", factorial(3))
print ("output", factorial(5))
