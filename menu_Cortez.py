# ITCS102: FINAL PROJECT - MENU
# CORTEZ, ALTHEA A.     BSIT - 1B
#-------------------------------------------------------------

def for_zero():
    while True:
        go_back = input("Enter 0 if you want to go back: ")

        if go_back == "0":
            return
        else:
            print("Invalid input. Please enter 0.")

#Menu Content
def print_text():
    while True: 
        print ('''
        ==================== PRINT FUNCTION ====================
        1. Meaning 
        2. Example
        3. Use of Escape Sequence
        4. Use of Arithmetic and Relational Operators  
        5. Exit (Back to Menu)
        ''')
        print ()
        pili = input('''This section covers the topic of printing. If you wish to
        continue, PLEASE ENTER A NUMBER: ''')

        if pili == "1":
            print ('''

            [[MEANING]]

            print ()
            - is a built-in function used to displays text, numbers, decimals, and other objects on the standard output device. 
            - In Phyton you can display information by directly printing text, storing text or values in variables, or accepting input from the user. 
            - The information displayed can include:
                strings (text)
                integers (whole numbers)
                floats (decimal numbers)
                Booleans (True or False)
            ''')
            print ()

            for_zero()
            continue

        elif pili == "2":
            print ('''

            [[EXAMPLE]]

            EXAMPLE  1: Basic printing 
            print ("Hello World!")  -->      Hello World!''')
            print ()
            print ('''
            EXAMPLE 2: Printing with Variable
            name = "Thea"
            age = 18
            height = 160.02
            is_a_DLLstudent = True 

            print ("I am" + name) -->                       I am Thea
            print (age, "years old") -->                    18 years old
            print ("I am",height,"tall.") -->               I am 160.02 tall
            print ("A DLL Student:", is_a_DLLstudent) -->   True
            ''')
            print ()
            print ('''
            EXAMPLE 3: Printing with input 
            name = input ("What is your name?") -->     What is your name? Althea(Just type the text)
            print ("Hello,", name, "\b!")       -->     Hello, Althea!
            ''')
            print ()

            print ("This demonstrates how Example No. 3 works: ")
            name = input ("What is your name? ")
            print ("Hello,", name, "\b!")
            print ()
            for_zero()
            continue

        elif pili == "3":
            print ('''

            [[USE OF EXCAPE SEQUENCE]]

            In printing, ESCAPE SEQUENCES can also be used to control how text is displayed.
            It is used to perform special actions in a string, such as creating a new line, adding a tab space, or displaying quotation marks
            
            Common Escape Sequences:
            New Line                    \\n                            
            Tab Space                   \\t
            Carriage Return(obsolete)   \\r
            Back Space                  \\b
            Isert Lash                  \\\\
            Double Quotation            \\\"    ''')    
            print ()
            
            for_zero()
            continue

        elif pili == "4":
            print (''' 

        [[USE OF ARITHMETIC AND RRELATIONAL OPERATORS]]

        OPERATORS are symbols or keywords used to perform operations on variables and values, 
        such as mathematical calculations, comparisons, and logical decisions.''')
            print ()
            print ('''
        > ARITHMETIC OPERATORS - are used to perform mathematical calculations or operations on numerical values.
        Examples:
        a = 8       b = 6
    
        sum = a+b 
        difference = a - b 
        product = a * b
        quotient = a / b
        modulus = a % b 
        floor_division = a // b
        exponential = a ** b  
        
        print ("The sum of", a, "and", b, "is", sum)    -->     The sum of 8 and 6 is 14''')
            print()
            print ('This demonstrates how Arithmetic Operators works:')

            una= int(input("Enter your 1st number: "))
            ikalawa = int(input ("Enter your 2nd number: "))

            sum = una + ikalawa
            product = una * ikalawa
            print()
            print ("The sum of", una, "and", ikalawa, "is", sum)
            print ("The product of", una, "and", ikalawa, "is", product)
            print ()
            print ('''
        > RELATIONAL OPERATORS - are used to compare two values and determine their relationship. The result is always either True or False.
        Examples: 
        x = 3       y = 4

        >       greater than 
        <       less than 
        >=      greater than or equal 
        <=      less than or equal 
        ==      equal 
        !=      not equal

        print (x > y)   -->   False
        print (x < y)   -->   True''')
            print ()
            print ('This demonstrates how Relational Operators works:')
            x = input("Enter your 1st number: ")
            y = input ("Enter your 2nd number: ") 
            print ()
            print ("x > y: ",x > y)
            print ("x < y: ",x < y)
            print ("x == y: ",x == y)
            print ()
            
            for_zero()
            continue

        elif pili == "5":
            print ('''Thank you for looking at this section. ''')
            break
        else:
            print ("Invalid choice.")


def ifelse ():
    while True: 
        print ('''
        ==================== IF-ELSE PROGRAMMING ====================
        1. Meaning 
        2. Multiple If and Else Conditions
        3. Exit (Back to Menu)
        ''')
        print ()
        pili = input('''This section discusses conditional statements. If you wish to
        continue, PLEASE ENTER A NUMBER: ''')

        if pili == "1":
            print ('''

            [[MEANING]]

            IF-ELSE is the most basic form of conditional statement. It allows you to execute a block of code only if a specified condition is true.
            If the first if statement evaluates to true, then the corresponding block gets executed, 
            otherwise the next else if condition is evaluated. 
            This allows multiples conditions to be checked sequentially.
            
            Syntax:
                    if:
                        //Code block executed if condition is true
                    else:
                        //Code block executed if condition is false
            ''')
            print ()

            for_zero()
            continue

        elif pili == "2":
            print ("This section discusses the three types of conditional statements in Python, along with examples of each.")
            print ('''
            
            [[MULTIPLE IF AND ELSE CONDITIONS]]

            1. IF-ELSE
            - Chooses between two possible outcomes depending on whether the condition is True or False.
            
            Example syntax:                                                                User Interface:
                username = "altheaAC"
                password = "cortez18"

                u= input ("Username:")                                              Username: (this is where you type)
                p= input ("Enter your password:")                                   Enter your password: (this is where you type)

                if u == username and p == password:                                 If the condition is met, it will display the specified message.
	                print ("Username and password correct")                         Otherwise, it will display the message specified 
                                                                                    in the else statement.
                else: 
	                print ("Incorrect.Recheck your username and password.")
            
                    
            2. IF-ELIF-ELSE
            - Checks multiple conditions and executes the block corresponding to the first True condition.

            Example syntax:
                #Input
                sender_name = input ("Sender's name:")
                item_type = input ("Type of Item:")
                is_fragile = input("Fragile (Yes/No):")
                weight = float (input("Weight (kg):"))
                distance = float (input("Distance (km): "))
                is_express = bool(input("Is the delivery express? (yes/no): ") == "yes")
                is_international = bool(input("Is the item international? (yes/no): ") == "yes")

                #Calculate Base Cost 
                base_cost = (weight * 2.50) + (distance * 0.15)
                #Pricing Tiers 
                if weight <= 2.0 and distance <= 100 and not is_express and not is_international:
                    total = 0.00
                elif is_international and is_express: 
                    total = (base_cost * 1.40) + 50
                elif is_express or (is_international and weight >20):
                    total = (base_cost * 1.20) + 25
                elif weight > 30 or distance >1000:
                    total = base_cost + 30 
                else:
                    total = base_cost

                    
            3. NESTED IF
            - An if statement placed inside another if statement to check additional conditions.

            Example syntax:
                age = int (input("Enter your age: "))
                is_employed = input("Are you currently employed --> ") == "True"
                crdt_score = eval (input("Enter your credit score history: "))
                annual_income = eval (input("Enter your annual income: "))
                has_collateral= input("Do you have any collateral --> ") == "True"
                print (".................................")

                if age >= 21 and is_employed == True: #Tier 1
                    if crdt_score >= 750:
                        base_interest_rate = 5.0
                        if annual_income >= 100000:
                                base_interest_rate = 4.5
                        print ("Your final rate is", base_interest_rate)
                    elif 600 <= crdt_score < 750: #Tier 2
                        base_interest_rate = 8.0
                        if has_collateral == True:
                            base_interest_rate = 7.0
                        elif annual_income < 40000:
                            base_interest_rate = 9.5
                        print ("Your final rate is", base_interest_rate,"%")
                    elif crdt_score < 600: #Tier 3
                        print ("Rejected: Credit score too low")
                else: 
                        print ("Rejected: Fails baseline criteria")
            ''')
            print ()
            print ("This demonstrates how conditional statements work (Refer to If-Else Example No. 1): ")
            username = "altheaAC"
            password = "cortez18"

            u= input ("Username:")
            p= input ("Enter your password:")

            if u == username and p == password:
                print ("Username and password correct")

            else:
                print ("Incorrect.Recheck your username and password.")

            print ()
            for_zero()
            continue

        elif pili == "3":
            print ("Thank you for looking at this section.")
            break
        else:
            print ("Invalid choice.")


def loops():
    while True: 
        print ('''
        ==================== LOOPS ====================
        1. Meaning 
        2. For Loop
        3. While Loop
        4. Nested Loop
        5. Exit (Back to Menu)
        ''')    
        print ()
        pili = input('''This section covers the different types of loops in Python. If you wish to
        continue, PLEASE ENTER A NUMBER: ''')

        if pili == "1":
            print ('''   
            
            [[MEANING]]
            
            LOOPS are control flow statements that execute a block of code 
            repeatedly based on a specified condition or sequence. They simplify 
            repetitive operations without requiring the same instructions to be written multiple times.''')
            print ()

            for_zero()
            continue

        elif pili == "2":
            print ('''
            
            [[FOR LOOP]]
            
            FOR LOOP combines initialization, condition checking and updating in a single loop header. 
            It is commonly used when the number of iterations is known in advance.
            Syntax:
                for variable in range (start,stop,step):
                    statement

            EXAMPLE:                                                        OUTPUT:
                for i in range (3, 0, -1):                                      3
                    print (i)                                                   ...
                    print ("...")                                               2
                print ("Good Day!")                                             ...
                print ()                                                        1
                                                                                ...
                                                                                Good day!   ''')
            print ()

            for_zero()
            continue
            
        elif pili == "3":
            print ('''
            
            [[WHILE LOOP]]

            WHILE LOOP executes a block of code as long as its condition remains true. 
            It is useful when the number of iterations depends on a changing value or state.
            Syntax:
                while condition:
                    statement

            EXAMPLE:                                                                        OUTPUT:                                                                    
                tuloy = True                                                                Do you wish to continue this program (yes/no): yes
                                                                                            Continuing...
                while tuloy == True:                                                        Do you wish to continue this program (yes/no): yes
                    ask = input ("Do you wish to continue this program (yes/no): ")         Continuing...
                                                                                            Do you wish to continue this program (yes/no): yes
                    if ask.lower () == "yes":                                               Continuing...
                        print ("Continuing...")                                             Do you wish to continue this program (yes/no): no
                        continue                                                            Stopping now.
                    else:
                        print ("Stopping now.")
                        break
            ''')

            for_zero()
            continue

        elif pili == "4":
            print ('''
            
            [[NESTED LOOP]]
            
            NESTED LOOP refers to a loop placed inside another loop. The inner loop executes completely for every single iteration of the outer loop.
            Syntax:
                for variable1 in sequence:
                    for variable2 in sequence:
                        statement

            EXAMPLE: 
                b_size = int(input("Enter box size: "))

                for x in range(b_size):
                    for y in range(b_size):
                        if x == 0 or y == 0 or x == b_size - 1 or y == b_size - 1:
                            print(y if x == 0 or y == b_size - 1 else 0, end=" ")
                        else:
                            print(" ", end=" ")
                    print()
            
            OUTPUT (depends on the input):
            0 1 2 3 4 5 6 7 
            0             7 
            0             7 
            0             7 
            0             7 
            0             7 
            0             7 
            0 0 0 0 0 0 0 7 
            ''')
            print ()
            print ("This demonstrates how looping works: ")
            b_size = int(input("Enter box size: "))

            for x in range(b_size):
                for y in range(b_size):
                    if x == 0 or y == 0 or x == b_size - 1 or y == b_size - 1:
                        print(y if x == 0 or y == b_size - 1 else 0, end=" ")
                    else:
                        print(" ", end=" ")
                print()

            print ()
            for_zero()
            continue

        elif pili == "5":
            print ("Thank you for looking at this section.")
            break
        else:
            print ("Invalid choice.")


def ld ():
    while True: 
        print ('''
        ==================== LIST & DICTIONARY ====================
        1. List 
        2. Dictionary
        3. Combined List and Dictionary
        4. Exit (Back to Menu) ''')
        print ()
        pili = input('''This section covers lists and dictionaries in Python. If you wish to
        continue, PLEASE ENTER A NUMBER: ''')

        if pili == "1":
            print ('''
            
            [[LIST]]
            
            LIST is a built-in data structure used to store an ordered collection of items. 
            They are dynamic, resizable and capable of storing multiple data types.
                - List elements can be changed, updated, added, or removed after the list is created.
                - Elements maintain the order in which they are inserted.
                - Elements are accessed using their position, starting from index 0.
            Syntax:
                list_name = [item1, item2, item3] 
            
            In lists, you can store multiple items in a single variable and access or modify their contents...
                > Indexing – allows you to access an item in a list through its position. It starts from 0 (first item) and -1 (last item).
                Example: 
                    fruits = ["Apple", "Banana", "Mango", "Orange"]
                    print(fruits[0])
                    print(fruits[1])
                    print(fruits[2])
                
                > APPEND() – adds an item at the end of the list.
                Example:
                    fruits = []
                    fruits.append("Apple")
                    fruits.append("Blueberry")
                    fruits.append("Cherry")
                    print(fruits)

                > INSERT() – adds an item at a specific index or position.
                Example:
                    fruits.insert(1, "Mango")
                    fruits.insert(0, "Liputi")
                    print(fruits)

                > Accessing Single Items – allows you to retrieve a specific item using its index, including negative indexing.
                Example:
                    print(fruits[-1])  # Last item
                    print(fruits[3])

                > List Slicing – allows you to access a specific portion or range of items in a list using [start:stop].
                        print(fruits[0:2])
                        print(fruits[:-3])
                        print(fruits)
            ''')

            for_zero()
            continue

        elif pili == "2":
            print ('''
            
            [[DICTIONARY]]

            DICTIONARIES allow data to be accessed using keys instead of numeric indexes.
            Values can be of any data type, including mutable and immutable types. Dictionaries internally use hashing to implement key value pairs.
            Syntax:
                dictionary_name = {
                    key1: value1,               --> key, unique identifier used to access a value
                    key2: value2,                   value, data associated with a key
                    key3: value3
                } ''')
            print ()

            for_zero()
            continue

        elif pili == "3":
            print ('''
            
            [[COMBINED LIST AND DICTIONARY]]
            
            LISTS and DICTIONARIES can be combined in Python to organize and store multiple sets of related information. 
            A list can contain dictionaries as its elements, allowing you to store multiple records, each with its own key-value pairs.
            This is useful when handling several records, such as student information, employee details, or product information.
            
            EXAMPLE:
                #1 (traits)
                tink = ["inventive","stubborn","A tinker fairy who can fix almost anything."]
                silvermist = ["The gentle water fairy","optimistic","empathetic"]
                vidia = ["sarcastic","independent","The fastest-flying fairy"]
                print ()
                woody = ["loyal","leader","Andy's loyal cowboy doll"]
                buzz = ["brave","confident","The space ranger"]
                jessie = ["energetic","adventurous","The energetic cowgirl with a fearless spirit"]

                vee= ["friendly","optimistic","A friendly vampire girl trying to fit into the human world"]
                poppy= ["creative","outgoing","The outgoing and creative best friend"]
                bridget=["shy","kindhearted","The shy but sweet girl"]

                harry=["Courageous","Selfless","The Boy Who Lived"]
                hermione=["Intelligent","Analytical","Diligent","The brightest witch of her age"]
                ron=["Humorous","Loyal", "Insecure","Harry's loyal best friend"]

                #2(Characters)
                tinkerbell = {"Tink":tink,"Silvermist":silvermist,"Vidia":vidia}
                toy_story = {"Woody":woody,"Buzz":buzz,"Jessie":jessie}
                print ()
                vampirina = {"Vee":vee,"Poppy":poppy,"Bridget":bridget}
                print()
                harry_potter = {"Harry":harry,"Hermione":hermione,"ron":ron}

                #3 (Categories)
                peak = {"Tinkerbell":tinkerbell,"Toy Story":toy_story}
                animated_c = {"Vampirina":vampirina}
                fantasy = {"Harry Potter":harry_potter}

                #4 (MAIN DICTIONARY)
                shows = {"Memorable Cartoons":peak, "Fav animated cartoons":animated_c,"Loved fantasy shows":fantasy}
            ''')

            for_zero()
            continue

        elif pili == "4":
            print ("Thank you for looking at this section.")
            break
        else:
            print ("Invalid choice.")


def function ():
    while True: 
        print ('''
        ==================== FUNCTION DEFINITION ====================
        1. Meaning 
        2. Creating and Calling a Function   
        3. Return Statement
        4. Exit (Back to Menu) ''')
        print ()
        pili = input('''This section covers function definitions in Python. If you wish to
        continue, PLEASE ENTER A NUMBER: ''')

        if pili == "1":
            print ('''
            
            [[MEANING]]
            
            def ()
            - is used to define user-defined functions. Functions help organize code into reusable blocks, 
            making programs easier to read, maintain, and reuse. 
            They can accept input values through parameters, perform specific tasks and optionally return results.

            Syntax:
                def function_name():            def function_name - Defines a function named function_name
                    statement                   statement - Code inside the function that runs when called
                    #return (optional)          return- statement used to send a value back to the caller
                                                () - parentheses that may contain parameters ''')

            for_zero()
            continue   

        elif pili == "2":
            print ('''
            
            [[CREATING AND CALLING A FUNCTION]]

            Creating a function uses the def keyword to define a function and specify the task it will perform. 
            It is called by writing its name followed by parentheses.
            
            EXAMPLE:                                        OUTPUT: 
                def greet_me():
                    print("Hello World!")                  Hello World!

                greet_me()
            ''')

            for_zero()
            continue   

        elif pili == "3":
            print ('''
            
            [[RETURN STATEMENT]]
            
            Return, uses the return keyword to send a value back from a function to the place where it was called. 
            It also ends the function's execution
            
            EXAMPLE:                                        OUTPUT:
                def add_numbers(a, b):                      15
                    return a + b

                result = add_numbers(5, 10)

                print(result)            
            ''')

            for_zero()
            continue

        elif pili == "4":
            print ("Thank you for looking at this section.")
            break
        else:
            print ("Invalid choice.")


#Lists
lessons = {
    "PRINT FUNCTION": 
    [
        "Meaning",
        "Example",
        "Use of Escape Sequence",
        "Use of Arithmetic and Relational Operators"
    ],
    "IF-ELSE PROGRAMMING": 
    [
        "Meaning",
        '''Multiple If and Else Conditions
            - If-Else
            - If-Elif-Else
            - Nested If-Else'''
    ],

    "LOOPS": 
    [
        "Meaning",
        "For Loop",
        "While Loop",
        "Nested Loop"
    ],

    "LIST & DICTIONARY": 
    [
        "List",
        "Dictionary",
        "Combined List and Dictionary"
    ],

    "FUNCTION DEFINITION": 
    [
        "Meaning",
        "Creating and Calling a Function",
        "Return Statement"
    ]
}

# for the list of lessons
def lessonlist():
    print("\n==================== LESSON OVERVIEW ====================")

    for topic, lesson_titles in lessons.items():
        print("\n" + topic)

        for number, title in enumerate(lesson_titles, 1):
            print("  ", number, ". ", title, sep="")

    while True:
        go_back = input("\nEnter 0 to return to the main menu: ")

        if go_back == "0":
            break
        else:
            print("Invalid input. Please enter 0.")

#for user
def for_user():
    print("\n==================== RUNNING USER-DEFINED PROGRAMS ====================")
    print ('''As you explore the different sections containing Python-related topics, this interface also allows you to write own basic code and run it.''')
    print("You may enter your code below.")
    print ("Type END and Enter when you have finished writing your code.")
    print ()

    code = ""

    while True:
        line = input()

        if line.upper() == "END":
            break

        code += line + "\n"

    try:
        exec(code)
    except Exception as error:
        print("Error:", error)

    for_zero()

#MAIN MENU
name = str(input("Good Day! \nPlease enter your name: ")).upper()
print ()
print ("Welcome to this program,",name,"\b!")
tuloy = input ("Would you like to continue and explore the contents of this program? (yes|no): ").lower()

if tuloy == "yes":
    while True: 
        #Contain the main program
        print()
        print('''
        ==========================================================================================================================================
        This program covers the different Python topics discussed during our first semester. It consists of five sections that you can explore, each containing lessons and examples to help you understand the topics. Throughout the program, you will be asked to enter a number to navigate to a specific section or exit the program.''')
        print ()
        print ("""
        ==================== MENU ====================
        1. PRINT FUNCTION
        2. CONDITIONAL STATEMENTS
        3. LOOPS
        4. LISTS & DICTIONARIES
        5. FUNCTION DEFINITION
        6. SHOW ALL LESSONS
        7. RUN YOUR OWN PROGRAM
        8. EXIT
        ==============================================
        """)
        print ()
        pili_main = input('''To explore the contents, please enter the number of your chosen option: ''')
        print ()
        if pili_main == "1":
            print_text ()
        elif pili_main == "2":
            ifelse ()
        elif pili_main == "3":
            loops ()
        elif pili_main == "4":
            ld ()
        elif pili_main == "5":
            function ()
        elif pili_main == "6":
            lessonlist ()
        elif pili_main == "7":
            for_user ()
        elif pili_main == "8":
            print ('''I hope you learned something from this program! 
        ==========================================================================================================================================
            ''')
            break
        else:
            print ("Invalid choice.")

elif tuloy == "no":
    print()
    print("Thank you for visiting, " + name + "!")
    print("Have a great day!")

else:
    print()
    print("Invalid choice. Please run the program again.")
