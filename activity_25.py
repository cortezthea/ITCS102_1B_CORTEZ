# ===== DATA: same nested dictionary as before =====
hiccup = ["Courageous","He changed how humans and dragons coexist"]
toothless = ["Loyal","The loyal and playful Night Fury"]
print ()
tink = ["Inventive","A tinker fairy who can fix almost anything"]
silvermist = ["Optimistic","The gentle water fairy"]
vidia = ["Independent","The fastest-flying fairy"]
iridessa = ["Cautious","A responsible light fairy."]
rosetta = ["Charming","The fashionable garden fairy"]
fawn = ["Adventurous","The adventurous animal fairy with a special love for creatures"]
print ()
woody = ["Loyal", "Andy's loyal cowboy doll"]
buzz = ["Brave", "The space ranger"]

print ()
vee= ["Optimistic","A friendly vampire girl trying to fit into the human world"]
poppy= ["Outgoing","The outgoing and creative best friend"]
bridget=["Kindhearted","The shy but sweet girl"]
print ()
elena=["Determined","The brave princess destined to rule the kingdom of Avalor"]
skylar=["Loyal","The magical flying jaquin"]
print()
sara=["Resilient","The little princess who never loses her kindness"]
lavinia=["Arrogant","A jealous classmate who constantly seeks attention"]
miss_minchin=["Cruel","The cruel headmistress"]

print ()
harry=["Courageous","The Boy Who Lived"]
hermione=["Intelligent","The brightest witch of her age"]
ron=["Humorous","Harry's loyal best friend"]
print ()
jesse=["Imaginative","The artistic boy who discovers the magic of imagination"]
leslie=["Creative","The imaginative girl who creates the magical kingdom of Terabithia"]
print ()
jack=["Courageous","A giant-slaying hero"]
princess_isabelle=["Strong-willed","The adventurous princess"]


#2(Characters)
how_to_train_your_dragon = {"Hiccup":hiccup,"Toothless":toothless}
tinkerbell = {"Tink":tink,"Silvermist":silvermist,"Vidia":vidia,"Iridessa":iridessa,"rosetta":rosetta,"Fawn":fawn}
toy_story = {"Woody":woody,"Buzz":buzz}
print ()
vampirina = {"Vee":vee,"Poppy":poppy,"Bridget":bridget}
elena_of_avalor = {"Elena":elena,"Skylar":skylar}
princess_sarah = {"Sara":sara,"Lavinia":lavinia,"Miss":miss_minchin}
print()
harry_potter = {"Harry":harry,"Hermione":hermione,"ron":ron}
bridge_to_terabithia = {"Jesse":jesse,"Leslie":leslie}
jack_the_giant_slayer = {"Jack":jack,"Princess":princess_isabelle}

#3 (Categories)
peak = {"HTTYD":how_to_train_your_dragon,"Tinkerbell":tinkerbell,"Toy Story":toy_story}
animated_c = {"Vampirina":vampirina,"EOA":elena_of_avalor,"Princess Sara":princess_sarah}
fantasy = {"Harry Potter":harry_potter,"BTT":bridge_to_terabithia,"JTGS":jack_the_giant_slayer}

#4 (Main Dictionary)
shows = {"Memorable Cartoons":peak, "Fav animated cartoons":animated_c,"Loved fantasy shows":fantasy}


# ===== FUNCTIONS: each one does ONE job =====

def choose(dictionary, label, allow_new=False):
    """Show the keys as a numbered menu and return the one the user picks.
    If allow_new is True, option 0 lets the user make a new one."""
    options = []
    for key in dictionary:
        options.append(key)
    if allow_new:
        print("  0 - (new " + label + ")")
    for i in range(len(options)):
        print(" ", i + 1, "-", options[i])

    while True:
        try:
            number = int(input("Enter the " + label + " number: "))
        except ValueError:
            print("Numbers only.")
            continue
        if allow_new and number == 0:
            new_key = input("Name of the new " + label + ": ")
            dictionary[new_key] = {}           # make an empty dictionary for it
            return new_key
        if number >= 1 and number <= len(options):
            return options[number - 1]
        print("No such number. Try again.")


def show_character(name, info):
    """Print one character's name, Characteristic and Description."""
    print("    " + name)
    print("      Characteristic:", info[0])
    print("      Description:", info[1])


def visit_shows():
    """Let the user pick a category, then a show, then a character."""
    print("Which category?")
    category = choose(shows, "category")
    print("Which show in", category + "?")
    title = choose(shows[category], "Show")
    characters = shows[category][title]
    print("Welcome to", title, "- characters here:")
    for name in characters:
        print("  *", name)
    print("Who do you want to meet?")
    name = choose(characters, "character")
    show_character(name, characters[name])


def show_all():
    """Print every category, title and character."""
    for category, titles in shows.items():
        print(category)
        for title, characters in titles.items():
            print("  " + title)
            for name, info in characters.items():
                show_character(name, info)


def count_characters():
    """Return how many characters there are in total."""
    count = 0
    for titles in shows.values():
        for characters in titles.values():
            count = count + len(characters)
    return count


def search_character(search):
    """Print where a character is from, or 'not found'."""
    found = False
    for category, titles in shows.items():
        for title, characters in titles.items():
            if search in characters:
                print(search, "is from", title, "(" + category + ")")
                show_character(search, characters[search])
                found = True
    if found == False:
        print(search, "not found.")


def add_character():
    """Ask where the character belongs, then store it in the right place."""
    print("Where does the character belong?")
    category = choose(shows, "category", allow_new=True)
    print("Which show in", category + "?")
    title = choose(shows[category], "Show", allow_new=True)
    name = input("Character name: ")
    character = input("Characteristic: ")
    description = input("Description: ")
    shows[category][title][name] = [character, description]
    print(name, "was saved in", category, ">", title)


# ===== MAIN PROGRAM: the while loop just CALLS the functions =====
while True:
    print()
    print("===== SHOW DATABASE =====")
    print("1. Visit a TV show")
    print("2. Show everything")
    print("3. Search a character")
    print("4. Add a character")
    print("5. Count characters")
    print("6. Exit")
    choice = input("Choice: ")

    if choice == "1":
        visit_shows()
    elif choice == "2":
        show_all()
    elif choice == "3":
        name = input("Character name: ")
        search_character(name)
    elif choice == "4":
        add_character()
    elif choice == "5":
        print("Total characters:", count_characters())
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Enter 1 to 6.")