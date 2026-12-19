import os, time, inspect

# FUNCTION SLOW PRINT & START-UP
def slow_print(text, delay=0.025):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

os.system("color 04")
os.system("cls")
slow_print("Hi user, welcome to the project!")
time.sleep(1)
slow_print("I am your asssistant RIVIEL for this system.")
time.sleep(1)
slow_print("This is the final project in ITCS102 made by Dan Gabriel D. Deyro from Section 1B.\n")
time.sleep(1)
slow_print("What is your name for formalization?")
name = input("--> ")

while True:
    ooption = None
    osoption = None
    otoption = None
    toption = None
    thoption = None
    os.system("cls")
    slow_print(f"Welcome again, {name}! This is the SYSTEM PORTFOLIO made by Deyro.")
    time.sleep(1)
    mainoption = False
    print("___________________________________________________")
    slow_print("|      SELECT WHICH ONE DO YOU WANT TO OPEN:      |")
    print("___________________________________________________")
    slow_print("     > [1] ACTIVITIES \n     > [2] LESSONS \n     > [3] CODE CHALLENGES \n     > [0] EXIT")
    print("___________________________________________________")
    foption = input("--> ")
    if foption == "1":
        def act1():
            print("Dan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \nDan Gabriel D. Deyro \n\nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology")

        def act2():
            # HELLO WORLD PROGRAM

            print("Hello, World!")

        def act3():
            # Act 3: Variables

            # Integer
            age = 19
            notebook = 5
            paper = 3
            pen = 10

            # Float
            temp = 38.6
            food_weight = 1.3
            weight = 75.8
            height = 173.7

            # String
            name = "Dan Gabriel D. Deyro"
            year_section = "2C"
            course = "BSIT"
            subject = "ITCS102"

            # Boolean
            is_experienced = True
            is_gamer = True
            is_rich = False
            have_job = False

            print("My name is " + name)
            print("I am ", age, " years old.")
            print("My body weight & height is ", weight, "kg and ", height, "cm.") 
            print("My course is " + course + " from section " + year_section + " with a subject " + subject)
            print("The temperature in this classroom is ", temp, " celcius.")
            print("The weight of the food I am holding is ", food_weight, "kg.")
            print("I own ", notebook, " notebooks, ", paper, " papers, and ", pen, " pens.")
            print("Is this user experienced: ", is_experienced)
            print("Is this user a gamer: ", is_gamer)
            print("Is this user rich: ", is_rich)
            print("Is this user have job: ", have_job)

        def act4():
            # Escape Sequence
            # \n
            # \t
            # \r
            # \b
            # \\
            # \"

            statement = "\r\t\"Python is one of the most basic programming language. \\\n\tIt is known for itss\b flexibility and stuffs.\""

            print(statement)

        def act5():
            # Arithmetic Operators

            a = 8
            b = 6
            c = 0

            print("A = ", a)
            print("B = ", b)
            c = a + b
            print("The sum of A and B is ", c) 
            c = a - b
            print("The difference of A and B is ", c) 
            c = a * b
            print("The multiplication of A and B is ", c) 
            c = a / b
            print("The division of A and B is ", c) 
            c = a % b
            print("The modulo of A and B is ", c) 
            c = a ** b
            print("The exponent of A to the power of B is ", c) 
            c = a // b
            print("The floor division of A and B is ", c) 

        def act6():
            # input()

            number = (eval(input("Enter a number: ---->")))

            print(type(number))

            total = number + 10

            print("Total = ", total)

        def act7():
            # ASSIGNMENT OPERATOR

            result = 10
            print("Your current number is: ", result)
            a = eval(input("Enter the number you want to add: ---> "))
            result += a

            print("Your partial result is: ", result)

            b = eval(input("Enter the number you want to add: ---> "))
            result += b

            print("Your partial result is: ", result)

            c = eval(input("Enter the number you want to subtract: ---> "))
            result -= c

            print("Your partial result is: ", result)

            d = eval(input("Enter the number you want to subtract: ---> "))
            result -= d

            print("Your partial result is: ", result)

            e = eval(input("Enter the number you want to add: ---> "))
            result += e

            print("Your partial result is: ", result)

            f = eval(input("Enter the number you want to subtract: ---> "))
            result -= f

            print("Your partial result is: ", result)

            g = eval(input("Enter the number you want to multiply: ---> "))
            result *= g

            print("Your partial result is: ", result)

            h = eval(input("Enter the number you want to divide: ---> "))
            result /= h

            print("Your partial result is: ", result)

            i = eval(input("Enter the number you want to add: ---> "))
            result += i

            print("Your partial result is: ", result)

            j = eval(input("Enter the number you want to add: ---> "))
            result += j

            print("Your total result is: ", result)

        def act8():
            # STRING ASSIGNMENT OPERATOR

            hobbies = ""

            a = input("What are your hobbies? (One at a time) ")
            hobbies += a + ", "

            b = input("What else? ")
            hobbies += b + ", "

            c = input("Anything else? ")
            hobbies += c + ", "

            d = input("Anything else? ")
            hobbies += d + ", "

            e = input("Anything else? ")
            hobbies += e + ", "

            f = input("Anything else? ")
            hobbies += f + ", "

            g = input("Anything else? ")
            hobbies += g + ", "

            h = input("Anything else? ")
            hobbies += h + ", "

            i = input("Anything else? ")
            hobbies += i + ", "

            j = input("Anything else? ")
            hobbies += j + "."

            print("Your hobbies are: {", hobbies, "}")

        def act9():
            # RELATIONAL OPERATOR

            x = eval(input(">> Give me the value of x: "))
            y = eval(input(">> Give me the value of y: "))

            print("____________________________________")
            print("Relational/s: \n")

            print("\tX is greater than Y: ", x > y)
            print("\tX is less than Y: ", x < y)
            print("\tX is greater than or equals to Y: ", x >= y)
            print("\tX is less than or equals to Y: ", x <= y)
            print("\tX is not equals to Y: ", x != y)
            print("\tX is equals to Y: ", x == y)

            print(" \n ____________________________________")

            a = input(">> Give me the word for a: ")
            b = input(">> Give me the word for b: ")

            print("____________________________________")
            print("Relational/s: \n")

            print("\tA is not equals to B: ", a != b)
            print("\tA is equals to B: ", a == b)

            print(" \n ____________________________________")

        def act10():
            # SELECTION STATEMENT (IF-ELSE)

            print("<---- Register your account ---->")
            username = input("Register your username: ")
            password = input("Input your password: ")

            print("\n----> Log-In System <----")
            lusername = input("Username: ")
            lpassword = input("Password: ")

            if lusername == username and lpassword == password:
                print("\n---> You have successfully LOGGED IN! <---")
                print("Welcome to ACTIVITIY 10! :>")
                print("User: ", username)
            else:
                print("\nAccess DENIED!")
                print("Please run the code to try again")

        def act11():
            # demo
            import getpass

            print("<---- Register your account ---->")
            username = input("Register your username: ")
            password = input("Input your password: ")

            print("\n----> Log-In System <----")
            lusername = input("Username: ")
            lpassword = getpass.getpass("Password: ")

            if lusername == username and lpassword == password:
                print("\n---> You have successfully LOGGED IN! <---")
                print("Welcome to ACTIVITIY 10! :>")
                print("User: ", username)
            else:
                print("\nAccess DENIED!")
                print("Please run the code to try again")
                

        def act12():
            # Multiple IF AND ELIF CONDITIONS

            name = input("Please input your name --> ")
            age = int(input("Please input your age --> "))

            if age >= 0 and age <= 5:
                print("Your age is considered as INFANT!")
            elif age >= 6 and age <= 12:
                print("Your age is considered as KID!")
            elif age >= 13 and age <= 15:
                print("Your age is considered as PRE-TEEN!")
            elif age >= 16 and age <= 19:
                print("Your age is considered as TEENAGER!")
            elif age >= 20 and age <= 29:
                print("Your age is considered as EARLY ADULTHOOD!")
            elif age >= 30 and age <= 58:
                print("Your age is considered as ADULT!")
            elif age >= 59 and age <= 150:
                print("Your age is considered as SENIOR!")
            else:
                print("Your age is INVALID!")

        def act13():
            # ACTIVITY 13 LOAN

            age = int(input("Enter your age --> "))
            is_employed = bool(input("Are you employed? (True/Leave it Blank) --> "))
            cred_score = eval(input("What is your credit score? (0-1000) --> "))
            annual_income = eval(input("What is your annual income? --> "))
            print("________________________________________________")
            has_collateral = bool(input("Do you have any collateral? (True/Leave it blank) --> "))

            print("________________________________________________")
            if (age >= 21 and is_employed == True):
                if cred_score >= 750:
                    if annual_income >= 100000:
                        inz = 0.045
                    else:
                        inz = 0.05
                elif 600 <= cred_score < 750:
                    if has_collateral == True:
                        inz = 0.07
                    elif annual_income < 40000:
                        inz = 0.095
                    elif has_collateral == True and annual_income < 40000:
                        inz = 0.080
                    else:
                        inz = 0.08
                else:
                    print("Rejected: Credit score too low.")
                    exit()
            else:
                print("Rejected: Fails baseline criteria.")
                exit()
                
            print("Interest: ", inz * 100, "%")

        def act14():
            # LOOP

            for counting in range(2001):
                print(counting, "- Hello World")

            # LOOP

            for bilang in range(10, 0, -1):
                print(bilang)

        def act15():
            # NESTED LOOPING

            for x in range(1, 6, 1):
                for y in range(1, 16, 1):
                    print(y, end= " ")
                print()

        def act16():
            # 1 LINE ASTERISK

            for x in range(1, 6):
                for y in range(1, x + 1):
                    print("*", end=" ")
                print()

        def act17():
            # LIST

            fruits = ["APPLE", "BANANA", "ORANGE", "NICO", "KIWI", "DUHAT"]

            print(fruits)

            fruits.append("MANSANAS")

            print(fruits)
            print(fruits[6])

            fruits.insert(1, "LANSONES")

            print(fruits)
            print(fruits[1])

            print(fruits[2:6])

            fruits.remove("NICO")

            print(fruits)

            print(fruits.pop(3))
            print(fruits)

            print("NICO" in fruits)
            print("APPLE" in fruits)

        def act18():
            # BOOLEAN VARIABLE

            while True:
                ask = input("Do you wish to continue? (yes/no): ")
                
                if ask == "yes" or ask == "Yes":
                    print("Continuing...")
                else:
                    print("Stopping the code...")
                    break

        def act19():
            import getpass

            loginattempt = 0

            username = "dan"
            password = "1234"

            while True:
                lusername = input("Username: --> ")
                lpassword = input("Password: --> ")

                if lusername == username and lpassword == password:
                    print("Login Successfully...")
                    print("Login Attempts: ", loginattempt)
                    break
                else:
                    print("Login Unsuccessfully...")
                    loginattempt = loginattempt + 1


        def act20():
            anime = []

            ans = input("Do you know any anime? (YES/NO) --> ").lower()

            while True:
                
                if ans == "yes":
                    title = input("What is the title of the anime --> ")
                    anime.append(title)
                    ans = input("Do you want to continue to give anime title? (YES/NO) --> ").lower()
                else:
                    print(anime)
                    break

        def act21():
            # JEEPNEY SIMULATOR (INTERACTIVE)

            route = ["Grand Terminal", "SM Lucena City", "Perez Park", "Pacific Mall", "Ibabang Iyam"]
            passengers = []
            seats = 18
            fare = 14
            discount = 0.07
            total = 0

            while True:
                print("===============================")
                print(f"--> Sakay: {passengers}")
                print(f"--> {len(passengers)} of {seats} Seats.")
                print(f"Options: \n1. Sakay \n2. Priority Seat \n3. Para po! \n4. Baba sa pinto \n5. Baba sa harap\n6. Seat check \n7. Balikan \n8. Exit")
                print("===============================")

                choice = input("Choice: ")
                
                if choice == "1":
                    if len(passengers) == seats:
                        print("Puno na!")
                    else:
                        name = input("Name: ")
                        passengers.append(name)
                        total = total + fare
                        print(f"{name}, boarded at the back.")
                
                elif choice == "2":
                    if len(passengers) == seats:
                        print("Puno na!")
                    else:
                        name = input("Name: ")
                        passengers.insert(0, name)
                        total = total + (fare * discount)
                        print(f"{name}, took the priority seat.")
                
                elif choice == "3":
                    name = input("Who is getting off? --> ")
                    if name in passengers:
                        passengers.remove(name)
                        print(f"{name}, got off. Ingat!")
                
                elif choice == "4":
                    if len(passengers) == 0:
                        print("The jeep is empty.")
                    else:
                        left = passengers.pop()
                        print(f"{left}, got off at the door.")
                        
                elif choice == "5":
                    if len(passengers) == 0:
                                print("The jeep is empty.")
                    else:
                        left = passengers.pop()
                        print(f"{left}, got off at the front.")
                
                elif choice == "6":
                    for i in range(len(passengers)):
                        print(f"Seat: {i + 1, passengers[i]}")
                
                elif choice == "7":
                    route.reverse()
                    print(f"Route: {route}")
                
                elif choice == "8":
                    print(f"Total Fare Today: {total}")
                    break
                
                else:
                    print("Invalid Choice.")

        def act22():
            # Multiple Dimensional List/Dictionary

            # DRAGON_BALL CHARACTER & SKILLS
            goku_power = {
                "Character Description": "Human-Saiyanjin",
                "Name:": "Goku",
                "skill_1": "Kamehameha",
                "skill_2": "Super Saiyan",
                "skill_3": "Ultra Instinct",
                "skill_4": "Mastered Ultra Instinct"
            }

            vegeta_power = {
                "Character Description": "Proud Prince of the Fallen Saiyan",
                "Name:": "Vegeta",
                "skill_1": "Projectile Disc",
                "skill_2": "Super Saiyan",
                "skill_3": "Ego Saiyan",
                "skill_4": "Projectile Barrage"
            }

            jiren_power = {
                "Character Description": "Extraterresterial Warrior",
                "Name:": "Jiren",
                "skill_1": "Projectile Disc",
                "skill_2": "Rage Power-Up",
                "skill_3": "Big Projectile Disc",
                "skill_4": "Projectile Barrage"
            }
            
            # DEMON_SLAYER CHARACTER & SKILLS
            kamado_power = {
                "Character Description": "The Last Sun Breathing User",
                "Name: ": "Kamado Tanjiro",
                "skill_1": "Water Breathing",
                "skill_2": "Sun Breathing",
                "skill_3": "Demon Slayer Mark",
                "skill_4": "See Through Wall"
            }

            zenitsu_power = {
                "Character Description": "Godspeed of Agatsuma",
                "Name: ": "Zenitsu Agatsuma",
                "skill_1": "Lightning Breathing",
                "skill_2": "Strong Smell",
                "skill_3": "Multiple First Forms",
                "skill_4": "Eight Form"
            }

            kokushibo_power = {
                "Character Description": "Upper Rank One: Kizuki",
                "Name:": "Kokushibo",
                "skill_1": "Moon Breathing",
                "skill_2": "Selfless-State",
                "skill_3": "See-Through World",
                "skill_4": "Regeneration"
            }
            # SOLO_LEVELING CHARACTER & SKILLS
            sung_power = {
                "Character Description": "The Shadow Monarch",
                "Name: ": "Sung Jin Woo",
                "skill_1": "System",
                "skill_2": "Arise",
                "skill_3": "Limitless Growth",
                "skill_4": "Speed Rapid"
            }

            cha_power = {
                "Character Description": "Dancer of the Hunter",
                "Name: ": "Cha Hae-In",
                "skill_1": "Swift Sword",
                "skill_2": "Waltz of the Sword",
                "skill_3": "The Dancer",
                "skill_4": "Rampant of Light"
            }

            go_power = {
                "Character Description": "Chairman of Korean Association",
                "Name: ": "Go Gun-Hee",
                "skill_1": "Golden Light",
                "skill_2": "Intimidating Aura",
                "skill_3": "Spiritual Body",
                "skill_4": "Ruler's Authority"
            }

            # RECALLING VARIABLE NAMES
            Goku = goku_power
            Vegeta = vegeta_power
            Jiren = jiren_power

            Kamado = kamado_power
            Zenitsu = zenitsu_power
            Kokushibo = kokushibo_power

            Jinwoo = sung_power
            Chahaein = cha_power
            GoGunHee = go_power

            # PUTTING CHARACTERS IN A LIST
            Dragonball = [Goku, Vegeta, Jiren]
            DemonSlayer = [Kamado, Zenitsu, Kokushibo]
            SoloLeveling = [Jinwoo, Chahaein, GoGunHee]

            # ANIMES
            Anime = {
                "Dragon Ball": Dragonball,
                "Demon Slayer": DemonSlayer,
                "Solo Leveling": SoloLeveling
            }

            # PRINT LIBRARY
            print("________________________________________________________________________")
            print("<---- List of Anime: ---->")
            print("________________________________________________________________________")
            for name, description in Anime.items():
                print(f"Anime Name: {name} | Description: {description} \n")

            while True:
                ask = input("Which number do you specifically want to check? \n [1] Dragon Ball \n [2] Demon Slayer \n [3] Solo Leveling \n [4] Quit \n -------> ")

                if ask == "1":
                    print("________________________________________________________________________")
                    print("<---- List of Dragon Ball Characters: ---->")
                    print("________________________________________________________________________")
                    for hero in Dragonball:
                        print(f"Character Name: {hero} \n\n")  

                    question = input("Press [0] to go Back. \n -------> ")   
                elif ask == "2":
                    print("________________________________________________________________________")
                    print("<---- List of Demon Slayer Characters: ---->")
                    print("________________________________________________________________________")
                    for hero in DemonSlayer:
                                print(f"Character Name: {hero} \n\n")  

                    question = input("Press [0] to go Back. \n -------> ")   

                elif ask == "3":
                    print("________________________________________________________________________")
                    print("<---- List of Solo Leveling Characters: ---->")
                    print("________________________________________________________________________")
                    for hero in SoloLeveling:
                                print(f"Character Name: {hero} \n\n")  

                    question = input("Press [0] to go Back. \n -------> ")   

                elif ask == "4":
                    break 

                else:
                    print("Error: Your choice isn't on the option.")

        def act23():
            # FACTORIAL PROGRAM

            def factorial(answer):
                fact = 1
                
                for i in range(answer, 0, -1):
                    fact *= answer
                    answer -= 1

                return fact

            def greet_me(name):
                print("hi " + name) 

            def box(size):
                for x in range(size+1):
                    for y in range(size+1):
                        if x == 0 or y == 0 or x == size or y == size:
                            print("*", end=" ")
                        else:
                            print(" ", end=" ")
                    print()
                    
            if __name__ == "__main__":
                number = int(input("Enter a factorial number: "))
                print(f"Factorial Number: {factorial(number)}")

                namez = input("Enter your name: ")
                greet_me(namez)

                size = int(input("Input your size of box: "))
                print(box(size))


        def act24():
            from finalproj import factorial, greet_me, box
            import os

            while True:
                question = input(f"SELECT AN OPTION: \n --> [1] Factorial \n --> [2] Greet_Me \n --> [3] Box \n --> [4] Quit \n >> ")

                if question == "1":
                    os.system('cls')
                    print("OUTPUT:  ----->")
                    number = int(input("Enter a factorial number: "))
                    print(f"Factorial Number: {factorial(number)}")
                elif question == "2":
                    os.system('cls')
                    print("OUTPUT:  ----->")
                    namez = input("Enter your name: ")
                    greet_me(namez)
                elif question == "3":
                    os.system('cls')
                    print("OUTPUT:  ----->")
                    size = int(input("Input your size of box: "))
                    print(box(size))
                elif question == "4":
                    os.system('cls')
                    break
                else:
                    print("Error: The choice you have picked isn't included.")

        def act25():
            # ===== DATA: same nested dictionary as before =====
            luffy = ["Captain of the Straw Hat Pirates", "Gum-Gum Fruit (rubber body)"]
            zoro = ["Swordsman of the Straw Hat crew", "Three-Sword Style"]
            nami = ["Navigator of the Straw Hat crew", "Clima-Tact (weather control)"]
            naruto = ["Ninja who dreams of becoming Hokage", "Shadow Clone Jutsu"]
            sasuke = ["Last of the Uchiha clan", "Sharingan"]
            ichigo = ["Substitute Soul Reaper", "Bankai: Tensa Zangetsu"]
            subaru = ["Boy summoned to another world", "Return by Death"]
            rem = ["Oni maid of the Roswaal mansion", "Oni power"]
            rimuru = ["Reincarnated as a slime", "Predator and Great Sage"]

            one_piece = {"Luffy": luffy, "Zoro": zoro, "Nami": nami}
            naruto_series = {"Naruto": naruto, "Sasuke": sasuke}
            bleach = {"Ichigo": ichigo}
            re_zero = {"Subaru": subaru, "Rem": rem}
            slime = {"Rimuru": rimuru}

            shonen = {"One Piece": one_piece, "Naruto": naruto_series, "Bleach": bleach}
            isekai = {"Re:Zero": re_zero, "Slime": slime}

            anime = {"Old Anime": shonen, "New Anime": isekai}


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
                """Print one character's name, description and power."""
                print("    " + name)
                print("      Description:", info[0])
                print("      Power:", info[1])


            def visit_anime():
                """Let the user pick a category, then an anime, then a character."""
                print("Which category?")
                category = choose(anime, "category")
                print("Which anime in", category + "?")
                title = choose(anime[category], "anime")
                characters = anime[category][title]
                print("Welcome to", title, "- characters here:")
                for name in characters:
                    print("  *", name)
                print("Who do you want to meet?")
                name = choose(characters, "character")
                show_character(name, characters[name])


            def show_all():
                """Print every category, title and character."""
                for category, titles in anime.items():
                    print(category)
                    for title, characters in titles.items():
                        print("  " + title)
                        for name, info in characters.items():
                            show_character(name, info)


            def count_characters():
                """Return how many characters there are in total."""
                count = 0
                for titles in anime.values():
                    for characters in titles.values():
                        count = count + len(characters)
                return count


            def search_character(search):
                """Print where a character is from, or 'not found'."""
                found = False
                for category, titles in anime.items():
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
                category = choose(anime, "category", allow_new=True)
                print("Which anime in", category + "?")
                title = choose(anime[category], "anime", allow_new=True)
                name = input("Character name: ")
                description = input("Description: ")
                power = input("Power: ")
                anime[category][title][name] = [description, power]
                print(name, "was saved in", category, ">", title)


            # ===== MAIN PROGRAM: the while loop just CALLS the functions =====
            while True:
                print()
                print("===== ANIME DATABASE =====")
                print("1. Visit an anime")
                print("2. Show everything")
                print("3. Search a character")
                print("4. Add a character")
                print("5. Count characters")
                print("6. Exit")
                choice = input("Choice: ")

                if choice == "1":
                    visit_anime()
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
                    print("Sayonara!")
                    break
                else:
                    print("Invalid choice. Enter 1 to 6.")

        while True:
            if mainoption == True:
                break

            ovar = ooption
            if ovar is None:
                os.system("cls")
                print("___________________________________________________")
                print("|                SELECT AN ACTIVITY:               |")
                print("___________________________________________________")
                slow_print("     > [1] ACTIVITY 1 \n     > [2] ACTIVITY 2 \n     > [3] ACTIVITY 3 \n     > [4] ACTIVITY 4\n     > [5] ACTIVITY 5\n     > [6] ACTIVITY 6\n     > [7] ACTIVITY 7\n     > [8] ACTIVITY 8\n     > [9] ACTIVITY 9\n     > [+] NEXT")
                print("___________________________________________________")
                slow_print("     > [0] BACK")
                print("___________________________________________________")
                ooption = input("--> ")

            if ooption == "1":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #1:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act1))
                    print("\nOutput: \n")
                    print(act1())
                    print("___________________________________________________")
                    print("     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "2"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "2":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #2:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act2))
                    print("\nOutput: \n")
                    print(act2())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "3"
                        break
                    elif selector == "-":
                        ooption = "1"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "3":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #3:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act3))
                    print("\nOutput: \n")
                    print(act3())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "4"
                        break
                    elif selector == "-":
                        ooption = "2"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "4":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #4:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act4))
                    print("\nOutput: \n")
                    print(act4())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "5"
                        break
                    elif selector == "-":
                        ooption = "3"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "5":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #5:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act5))
                    print("\nOutput: \n")
                    print(act5())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "6"
                        break
                    elif selector == "-":
                        ooption = "4"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "6":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #6:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act6))
                    print("\nOutput: \n")
                    print(act6())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "7"
                        break
                    elif selector == "-":
                        ooption = "5"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "7":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #7:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act7))
                    print("\nOutput: \n")
                    print(act7())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "8"
                        break
                    elif selector == "-":
                        ooption = "6"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "8":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                   ACTIVITY #8:                  |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(act8))
                    print("\nOutput: \n")
                    print(act8())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        ovar = None
                        ooption = None
                        break
                    elif selector == "0":
                        ovar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        ooption = "9"
                        break
                    elif selector == "-":
                        ooption = "7"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif ooption == "9":
                    while True:
                        os.system("cls")
                        print("___________________________________________________")
                        print("|                   ACTIVITY #9:                  |")
                        print("___________________________________________________")
                        print("Source Code: \n")
                        print(inspect.getsource(act9))
                        print("\nOutput: \n")
                        print(act9())
                        print("___________________________________________________")
                        print("     > [-] PREVIOUS\n     > [9] BACK\n     > [0] MAIN MENU")
                        print("___________________________________________________")
                        selector = input("--> ")
    
                        if selector == "9":
                            ovar = None
                            ooption = None
                            break
                        elif selector == "0":
                            ovar = None
                            mainoption = True
                            break
                        elif selector == "-":
                            ooption = "8"
                            break
                        else:
                            os.system("cls")
                            slow_print("Error: Invalid Input, Please Try Again.")
                            time.sleep(1)
            elif ooption == "0":
                break
            elif ooption == "+":
                while True:
                    if mainoption == True:
                        break

                    osvar = osoption
                    if osvar is None:
                        os.system("cls")
                        print("___________________________________________________")
                        print("|                SELECT AN ACTIVITY:               |")
                        print("___________________________________________________")
                        slow_print("     > [1] ACTIVITY 10 \n     > [2] ACTIVITY 11 \n     > [3] ACTIVITY 12 \n     > [4] ACTIVITY 13\n     > [5] ACTIVITY 14\n     > [6] ACTIVITY 15\n     > [7] ACTIVITY 16\n     > [8] ACTIVITY 17\n     > [9] ACTIVITY 18\n     > [+] NEXT")
                        print("___________________________________________________")
                        slow_print("     > [0] BACK")
                        print("___________________________________________________")
                        osoption = input("--> ")
                    
                    if osoption == "1":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                  ACTIVITY #10:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act10))
                            print("\nOutput: \n")
                            print(act10())
                            print("___________________________________________________")
                            print("     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "2"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "2":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                  ACTIVITY #11:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act11))
                            print("\nOutput: \n")
                            print(act11())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "3"
                                break
                            elif selector == "-":
                                osoption = "1"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "3":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                   ACTIVITY #12:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act12))
                            print("\nOutput: \n")
                            print(act12())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "4"
                                break
                            elif selector == "-":
                                osoption = "2"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "4":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                   ACTIVITY #13:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act13))
                            print("\nOutput: \n")
                            print(act13())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "5"
                                break
                            elif selector == "-":
                                osoption = "3"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "5":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                  ACTIVITY #14:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act14))
                            print("\nOutput: \n")
                            print(act14())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "6"
                                break
                            elif selector == "-":
                                osoption = "4"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "6":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                  ACTIVITY #15:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act15))
                            print("\nOutput: \n")
                            print(act15())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "7"
                                break
                            elif selector == "-":
                                osoption = "5"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "7":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                   ACTIVITY #16:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act16))
                            print("\nOutput: \n")
                            print(act16())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "8"
                                break
                            elif selector == "-":
                                osoption = "6"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "8":
                        while True:
                            os.system("cls")
                            print("___________________________________________________")
                            print("|                  ACTIVITY #17:                  |")
                            print("___________________________________________________")
                            print("Source Code: \n")
                            print(inspect.getsource(act17))
                            print("\nOutput: \n")
                            print(act17())
                            print("___________________________________________________")
                            print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                            print("___________________________________________________")
                            selector = input("--> ")
        
                            if selector == "9":
                                osvar = None
                                osoption = None
                                break
                            elif selector == "0":
                                osvar = None
                                mainoption = True
                                break
                            elif selector == "+":
                                osoption = "9"
                                break
                            elif selector == "-":
                                osoption = "7"
                                break
                            else:
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    elif osoption == "9":
                            while True:
                                os.system("cls")
                                print("___________________________________________________")
                                print("|                  ACTIVITY #18:                  |")
                                print("___________________________________________________")
                                print("Source Code: \n")
                                print(inspect.getsource(act18))
                                print("\nOutput: \n")
                                print(act18())
                                print("___________________________________________________")
                                print("     > [-] PREVIOUS\n     > [9] BACK\n     > [0] MAIN MENU")
                                print("___________________________________________________")
                                selector = input("--> ")
            
                                if selector == "9":
                                    osvar = None
                                    osoption = None
                                    break
                                elif selector == "0":
                                    osvar = None
                                    mainoption = True
                                    break
                                elif selector == "-":
                                    osoption = "8"
                                    break
                                else:
                                    os.system("cls")
                                    slow_print("Error: Invalid Input, Please Try Again.")
                                    time.sleep(1)
                    elif osoption == "0":
                        mainoption = True
                        break
                    elif osoption == "+":
                        while True:
                            if mainoption == True:
                                break

                            os.system("cls")
                            otvar = otoption
                            if otvar is None:
                                print("___________________________________________________")
                                print("|                SELECT AN ACTIVITY:               |")
                                print("___________________________________________________")
                                slow_print("     > [1] ACTIVITY 19 \n     > [2] ACTIVITY 20 \n     > [3] ACTIVITY 21 \n     > [4] ACTIVITY 22\n     > [5] ACTIVITY 23\n     > [6] ACTIVITY 24\n     > [7] ACTIVITY 25")
                                print("___________________________________________________")
                                slow_print("     > [0] BACK")
                                print("___________________________________________________")
                                otoption = input("--> ")
                            
                            if otoption == "1":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #19:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act19))
                                    print("\nOutput: \n")
                                    print(act19())
                                    print("___________________________________________________")
                                    print("     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "+":
                                        otoption = "2"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "2":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #20:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act20))
                                    print("\nOutput: \n")
                                    print(act20())
                                    print("___________________________________________________")
                                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "+":
                                        otoption = "3"
                                        break
                                    elif selector == "-":
                                        otoption = "1"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "3":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #21:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act21))
                                    print("\nOutput: \n")
                                    print(act21())
                                    print("___________________________________________________")
                                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "+":
                                        otoption = "4"
                                        break
                                    elif selector == "-":
                                        otoption = "2"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "4":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #22:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act22))
                                    print("\nOutput: \n")
                                    print(act22())
                                    print("___________________________________________________")
                                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "+":
                                        otoption = "5"
                                        break
                                    elif selector == "-":
                                        otoption = "3"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "5":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #23:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act23))
                                    print("\nOutput: \n")
                                    print(act23())
                                    print("___________________________________________________")
                                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "+":
                                        otoption = "6"
                                        break
                                    elif selector == "-":
                                        otoption = "4"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "6":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #24:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act24))
                                    print("\nOutput: \n")
                                    print(act24())
                                    print("___________________________________________________")
                                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "+":
                                        otoption = "7"
                                        break
                                    elif selector == "-":
                                        otoption = "5"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "7":
                                while True:
                                    os.system("cls")
                                    print("___________________________________________________")
                                    print("|                  ACTIVITY #25:                  |")
                                    print("___________________________________________________")
                                    print("Source Code: \n")
                                    print(inspect.getsource(act25))
                                    print("\nOutput: \n")
                                    print(act25())
                                    print("___________________________________________________")
                                    print("     > [-] PREVIOUS\n     > [9] BACK\n     > [0] MAIN MENU")
                                    print("___________________________________________________")
                                    selector = input("--> ")
                
                                    if selector == "9":
                                        otvar = None
                                        otoption = None
                                        break
                                    elif selector == "0":
                                        otvar = None
                                        otoption = None
                                        mainoption = True
                                        break
                                    elif selector == "-":
                                        otoption = "6"
                                        break
                                    else:
                                        os.system("cls")
                                        slow_print("Error: Invalid Input, Please Try Again.")
                                        time.sleep(1)
                            elif otoption == "0":
                                mainoption = True
                                break
                            else:
                                otvar = None
                                otoption = None
                                os.system("cls")
                                slow_print("Error: Invalid Input, Please Try Again.")
                                time.sleep(1)
                    else:
                        osvar = None
                        osoption = None
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            else:
                ovar = None
                ooption = None
                os.system("cls")
                slow_print("Error: Invalid Input, Please Try Again.")
                time.sleep(1)

    elif foption == "2":
        def printz():
            print("The print() function in Python is used to display information on the screen. It allows programmers to show words, numbers, calculations, and other types of data. It is one of the most commonly used functions in Python because it helps users see the output of their programs. To use it, write print() and place the information you want to display inside the parentheses. If you want to display text, you must put quotation marks around it.")
            print("\nExample: \nprint(\"Hello, World!\") \nprint(\"Welcome to Python!\") \nprint(10 + 5)")
            print("\nOutput: \nHello, World! \nWelcome to Python! \n15")
        
        def escsequence():
            print("Escape sequences are special characters in Python that begin with a backslash (\\). They are used to control how text appears when displayed using the print() function. For example, \\n creates a new line, which allows text to move to the next line. Meanwhile, \\t adds a tab or extra space between words, and \\\\ displays an actual backslash. Escape sequences are useful when organizing text and making program outputs cleaner and easier to read.")
            print("\nExample: \nprint(\"Hello\\nWorld\") \nprint(\"Name:\\tJohn\") \nprint(\"This is a backslash: \\\\\")")
            print("\nOutput: \nHello \nWorld \nName:   John \nThis is a backslash: \\")

        def operators():
            print("Operators are symbols used in Python to perform different operations on values and variables. They allow programmers to perform mathematical calculations, compare values, and combine conditions. Arithmetic operators include + for addition, - for subtraction, * for multiplication, / for division, and % for getting the remainder. Comparison operators, such as ==, !=, >, and <, are used to compare two values. Logical operators, such as and, or, and not, are used to combine or reverse conditions. Operators are important because they help programs calculate information and make decisions.")
            print("\nExample: \na = 10 \nb = 5 \nprint(a + b) \nprint(a - b) \nprint(a * b) \nprint(a / b) \nprint(a > b) \nprint(a == b)")
            print("\nOutput: \n15 \n5 \n50 \n2.0 \nTrue \nFalse")

        def ifs():
            print("If statements are used in Python to make decisions based on certain conditions. They allow a program to perform different actions depending on whether a condition is true or false. The if statement checks the first condition, while elif means \"else if\" and checks another condition if the previous one is false. The else statement runs when none of the previous conditions are true. If statements are useful when creating programs that need to make choices, such as checking grades, determining age requirements, or identifying whether a number is positive or negative.")
            print("\nExample: \ngrade = 90 \n\nif grade >= 90: \n\tprint(\"Excellent!\") \nelif grade >= 75: \n\tprint(\"Passed!\") \nelse: \n\tprint(\"Failed!\")")
            print("\nOutput: \nExcellent!")

        def loops():
            print("Loops are used in Python to repeat a block of code multiple times without writing the same instructions repeatedly. There are two common types of loops: for loops and while loops. A for loop is used when you want to repeat an action for each item in a sequence or for a specific number of times. On the other hand, a while loop continues repeating as long as its condition remains true. Loops are useful for tasks such as counting numbers, displaying multiple messages, and processing several pieces of information.")
            print("\nExample (using a for loop): \nfor number in range(1, 6): \n\tprint(number)")
            print("\nOutput: \n1\n2\n3\n4\n5")
            print("\nExample (using a while loop): \ncount = 1 \n\nwhile count <= 5: \n\tprint(count) \n\tcount += 1")
            print("\nOutput: \n1\n2\n3\n4\n5")

        def lists():
            print("Lists are used in Python to store multiple values in a single variable. They are created using square brackets [], with each item separated by a comma. A list can contain different types of data, such as strings, integers, and even other lists. One important feature of lists is that they are changeable, meaning you can add, remove, or modify their elements. Each item in a list has an index, starting from 0, which allows programmers to access specific elements. Lists are useful when storing collections of information, such as student names, grades, or favorite foods.")
            print("\nExample: \nfruits = [\"Apple\", \"Banana\", \"Orange\"] \n\nprint(fruits) \nprint(fruits[0]) \n\nfruits.append(\"Mango\") \nprint(fruits) \n\nfruits.remove(\"Banana\") \nprint(fruits)")
            print("\nOutput: \n['Apple', 'Banana', 'Orange'] \nApple \n['Apple', 'Banana', 'Orange', 'Mango'] \n['Apple', 'Orange', 'Mango']")

        def dictionary():
            print("Dictionaries are used in Python to store information in pairs of keys and values. They are created using curly brackets {}, where each item has a key followed by a colon and its corresponding value. Unlike lists, which use numbered indexes, dictionaries use keys to access specific information. For example, a student dictionary can contain keys such as \"name\", \"age\", and \"grade\", with their corresponding values. Dictionaries are changeable, allowing programmers to add, update, or remove information. They are useful when organizing related data that has specific labels.")
            print("\nExample: \nstudent = { \n\t\"name\": \"John\", \n\t\"age\": 18, \n\t\"grade\": 95 \n} \n\nprint(student[\"name\"]) \nprint(student[\"age\"]) \n\nstudent[\"grade\"] = 98 \nstudent[\"course\"] = \"IT\" \n\nprint(student)")
            print("\nOutput: \nJohn \n18 \n{'name': 'John', 'age': 18, 'grade': 98, 'course': 'IT'}")
        
        def function():
            print("Functions are reusable blocks of code that perform a specific task. In Python, functions are created using the def keyword, followed by the function name and parentheses. The code inside the function must be indented. A function does not run automatically when it is created; it must be called by writing its name followed by parentheses. Functions can also accept parameters, which allow users to provide information, and they can return values using the return statement. Functions are important because they help organize code, avoid repetition, and make programs easier to understand and maintain.")
            print("\nExample: \ndef greet(name): \n\tprint(\"Hello, \" + name + \"!\") \n\ngreet(\"John\") \ngreet(\"Maria\")")
            print("\nOutput: \nHello, John! \nHello, Maria!")

        while True:
            if mainoption == True:
                break

            tvar = toption
            if tvar is None:      
                os.system("cls")
                print("___________________________________________________")
                print("|                 SELECT A LESSON:                |")
                print("___________________________________________________")
                slow_print("     > [1] PRINT \n     > [2] ESCAPE SEQUENCE \n     > [3] OPERATORS \n     > [4] IFs STATEMENT\n     > [5] LOOPS\n     > [6] LISTS\n     > [7] DICTIONARY\n     > [8] FUNCTIONS")
                print("___________________________________________________")
                slow_print("     > [0] BACK")
                print("___________________________________________________")
                toption = input("--> ")

            if toption == "1":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                  PRINT LESSON:                  |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    printz()
                    print("___________________________________________________")
                    print("     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "2"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "2":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|             ESCAPE SEQUENCE LESSON:             |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    escsequence()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "3"
                        break
                    elif selector == "-":
                        toption = "1"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "3":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                 OPERATOR LESSON:                |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    operators()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "4"
                        break
                    elif selector == "-":
                        toption = "2"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "4":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|               IF STATEMENT LESSON:              |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    ifs()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "5"
                        break
                    elif selector == "-":
                        toption = "3"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "5":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                  LOOPS LESSON:                  |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    loops()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "6"
                        break
                    elif selector == "-":
                        toption = "4"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "6":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                  LISTS LESSON:                  |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    lists()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "7"
                        break
                    elif selector == "-":
                        toption = "5"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "7":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                DICTIONARY LESSON:               |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    dictionary()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        toption = "8"
                        break
                    elif selector == "-":
                        toption = "6"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "8":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                 FUNCTION LESSON:                |")
                    print("___________________________________________________")
                    print("Lesson: \n")
                    function()
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        tvar = None
                        toption = None
                        break
                    elif selector == "0":
                        tvar = None
                        mainoption = True
                        break
                    elif selector == "-":
                        toption = "7"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif toption == "0":
                break
            else:
                tvar = None
                toption = None
                os.system("cls")
                slow_print("Error: Invalid Input, Please Try Again.")
                time.sleep(1)

    elif foption == "3":
        def cc1():
            # Code Challenge 1 (Pyramid Asterisk)

            a = "\t\t\t\t\t\t\t\t\t\t\t\t*\n\t\t\t\t\t\t\t\t\t\t\t*\t\t*\n\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*\n\t\t\t\t\t\t\t\t\t *\t\t\t\t\t\t*\n"
            b = "\t\t\t\t\t\t\t\t\t**"
            c = "\t\t\t\t\t\t**\n"
            d = "\t\t\t\t\t\t\t\t\t**\t"
            e = "\t**\n"
            f = "\t\t\t\t\t\t\t\t\t***\t*\t*\t**\t*\t*      ***\n"

            print(a, b, c, d, "Hi, My name is Dan Gabriel D. Deyro", e, d, "\t\tBSIT-2C\t\t", e, f, f)

        def cc2():
            # Code Challenge 2
            amount = 5000

            money = amount
            dot = 0
            dfh = 0
            dth = 0
            doh = 0
            df = 0
            dt = 0
            dtn = 0
            dfv = 0
            do = 0

            print("Your currently money is:", money)
            print("Money to deposit --> ", money)
            dot = money // 1000
            money = money % 1000
            print("One Thousand Pesos: ", dot)
            dfh = money // 500
            money = money % 500
            print("Five Hundred Pesos: ", dfh)
            dth = money // 200
            money = money % 200
            print("Two Hundred Pesos: ", dth)
            doh = money // 100
            money = money % 100
            print("One Hundred Pesos: ", doh)
            df = money // 50
            money = money % 50
            print("Fifty Pesos: ", df)
            dt = money // 20
            money = money % 20
            print("Twenty Pesos: ", dt)
            dtn = money // 10
            money = money % 10
            print("Ten Pesos: ", dtn)
            dfv = money // 5
            money = money % 5
            print("Five Pesos: ", dfv)
            do = money // 1
            money = money % 1
            print("One Peso: ", do)

        def cc3():
            # Global Freight Calculator

            sender_name = input("Input your name --> ")
            type_of_item = input("What type is your item? --> ")
            weight = float(input("Enter weight (kg) --> "))
            distance = float(input("Enter distance (km) -->  "))
            is_express = bool(input("Is it express? (True/False) --> "))
            is_international = bool(input("Is it international? (True/False) --> "))
            is_fragile = bool(input("Is your item fragile? (True/False) --> "))

            base_cost = (weight * 2.50) + (distance * 0.15)

            if weight <= 2.0 and distance <= 100 and is_express == False and is_international == False:
                total = 0.00
            elif is_international and is_express:
                total = (base_cost * 1.40) + 50
            elif is_express or (is_international and weight > 20):
                total = (base_cost * 1.20) + 25
            elif weight > 30 or distance > 1000:
                total = base_cost + 30
            else:
                total = base_cost

            print("\n_______________________________")
            print("Sender Name: ", sender_name)
            print("Type of Item: ", type_of_item)
            print("Shipping Cost: ₱", total)
            print("_______________________________")
            print("Weight: ", weight, "kg")
            print("Distance: ", distance, "km")
            print("_______________________________")
            print("Is international: ", is_international)
            print("Is express: ", is_express)
            print("Is fragile: ", is_fragile)
            print("_______________________________")

        def cc4():
            # ACTIVITY 13 LOAN [CODE CHALLENGE 4 BETTER LOANING]
            import getpass

            acc_username = "utanganph"
            password = "utangna123"

            loguser = input("Username: --> ")
            logpass = getpass.getpass("Password: --> ")
            print("________________________________________________")

            if loguser == acc_username and logpass == password:
                firstname = input("What is your first name? --> ")
                jobdescript = input("What is your job? (Include job description if you have job) --> ")
                age = int(input("Enter your age --> "))
                is_employed = bool(input("Are you employed? (True/Leave it Blank) --> "))
                cred_score = eval(input("What is your credit score? (0-1000) --> "))
                annual_income = eval(input("What is your annual income? --> "))
                print("________________________________________________")
                has_collateral = bool(input("Do you have any collateral? (True/Leave it blank) --> "))

                if has_collateral == True:
                    print("________________________________________________")
                    item_collateral = input("What item is your collateral? --> ")
                    value_collateral = eval(input("How much value is your collateral? --> "))

                    if value_collateral >= 30000:
                        has_collateral = True
                    else:
                        has_collateral = False
                else:
                    item_collateral = "None"

                print("________________________________________________")
                if (age >= 21 and age <= 65) and is_employed == True:
                    if cred_score >= 750:
                        if annual_income >= 100000:
                            inz = 0.045
                            inzp = inz * 100
                        else:
                            inz = 0.05
                            inzp = inz * 100
                    elif 600 <= cred_score < 750:
                        if has_collateral == True:
                            inz = 0.07
                            inzp = inz * 100
                        elif annual_income < 40000:
                            inz = 0.095
                            inzp = inz * 100
                        elif has_collateral == True and annual_income < 40000:
                            inz = 0.080
                            inzp = inz * 100
                        else:
                            inz = 0.08
                            inzp = inz * 100
                    else:
                        print("Rejected: Credit score too low.")
                        exit()
                else:
                    print("Rejected: Fails baseline criteria.")
                    exit()
                    
                print("________________________________________________\n")
                loan = eval(input("How much do you want to loan? --> "))
                print("\n________________________________________________\n")
                print("First Name: ", firstname)
                print("Money loaned: ₱", loan)
                print("Interest: ", inzp, "%")
                print("Money Interest: ₱", loan * inz)
                print("Loan with Interest: ₱", loan + (loan * inz))
                print("Item Collateral: ", item_collateral)
                print("Value Collateral: ", value_collateral)
            else:
                print("Account username/password is incorrect.")

            print("________________________________________________")

        def cc5():
            # CODE CHALLENGE NUMBER 5

            for x in range(8, 1, -1):
                for y in range(1, x):
                    print("*", end=" ")
                print()

            print()

            for equal in range(1, 25):
                print("=", end="")

            print()
            print()

            for a in range(1, 8):
                for b in range(1, a+1):
                    print(a, end=" ")
                print()

        def cc6():
            # CODE CHALLENGE 6
            # THE X 

            rows = 6

            for x in range(0, rows):
                for y in range(0, rows):
                    if x == y or x+y == rows-1:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        def cc7():
            # CODE CHALLENGE 7
            # FLOYD'S TRIANGLE

            rows = 6
            counter = 1

            for x in range(0, rows, 1):
                for y in range(-1, x):
                    print(counter, end=" ")
                    counter = counter + 1
                print()

        def cc8():
            # CODE CHALLENGE 8 
            # DIAMOND W/ SPACES
            # MANUAL
            rows = 7

            for x in range(0, rows):
                for y in range(0, rows):
                    if x+y == 3 or x+y == 9 or (y != 5 and x+y == 5 and x != 5) or (y != 6 and x+y == 7 and x != 6):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
                
            print("\n=======\n")

            # AUTOMATIC
            rows = int(input("Enter how many rows: "))

            for x in range(rows):
                for y in range(rows - x - 1):
                    print(" ", end="")
                for z in range(x+1):
                    print("* ", end="")
                print()

            for x in range(rows):
                for y in range(x+1):
                    print(" ", end="")
                for z in range(rows - x - 1):
                    print("* ", end="")
                print()

        def cc9():
            # CODE CHALLENGE 9 

            # TASK1
            loanamount = 1000
            loanyears = 2
            rate = 0.00256
            remainingloan = loanamount
            principal = loanamount / (loanyears * 12)
            interest = remainingloan * rate
            monthlypayment = interest + principal


            print(f"TASK #1 \n \n Enter the loan amount: ${loanamount} \n Enter the loan period in years: {loanyears}")
            print("\n Payment Schedule \n Month \t | \t Monthly Payment \t | \t Interest \t | \t Principal \t | \t Remaining Loan")
            print("----------------------------------------------------------------------------------------------------------------")

            for x in range(1, (12 * loanyears) + 1):
                interest = remainingloan * rate
                monthlypayment = interest + principal
                remainingloan = remainingloan - principal

                
                for y in range(0, 1):
                    print(f"{x} \t | \t ${monthlypayment:.2f} \t\t | \t ${interest:.2f} \t\t | \t ${principal:.2f} \t | \t ${remainingloan:.2f}")
                print(end="")

            # TASK2
            print("\n\n TASK #2 \n\n")

            for x in range(0, 7):
                for y in range(0, 13):
                    if x == 6 or x+y == 6 or x == y - 6:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

            # TASK3
            print("\n\n TASK #3 \n\n")

            for x in range(0, 5):
                for y in range(0, 5):
                    if x == 0 or x == 4 or x+y == 4:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        while True:
            if mainoption == True:
                break
            
            thvar = thoption
            if thvar is None:
                os.system("cls")
                print("___________________________________________________")
                print("|            SELECT A CODE CHALLENGE:             |")
                print("___________________________________________________")
                slow_print("     > [1] CODE CHALLENGE #1 \n     > [2] CODE CHALLENGE #2 \n     > [3] CODE CHALLENGE #3 \n     > [4] CODE CHALLENGE #4\n     > [5] CODE CHALLENGE #5\n     > [6] CODE CHALLENGE #6\n     > [7] CODE CHALLENGE #7\n     > [8] CODE CHALLENGE #8\n     > [9] CODE CHALLENGE #9")
                print("___________________________________________________")
                slow_print("     > [0] BACK")
                print("___________________________________________________")
                thoption = input("--> ")

            if thoption == "1":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #1:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc1))
                    print("\nOutput: \n")
                    print(cc1())
                    print("___________________________________________________")
                    print("     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "2"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "2":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #2:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc2))
                    print("\nOutput: \n")
                    print(cc2())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "3"
                        break
                    elif selector == "-":
                        thoption = "1"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "3":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #3:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc3))
                    print("\nOutput: \n")
                    print(cc3())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "4"
                        break
                    elif selector == "-":
                        thoption = "2"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "4":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #4:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc4))
                    print("\nOutput: \n")
                    print(cc4())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "5"
                        break
                    elif selector == "-":
                        thoption = "3"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "5":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #5:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc5))
                    print("\nOutput: \n")
                    print(cc5())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "6"
                        break
                    elif selector == "-":
                        thoption = "4"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "6":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #6:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc6))
                    print("\nOutput: \n")
                    print(cc6())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "7"
                        break
                    elif selector == "-":
                        thoption = "5"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "7":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #7:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc7))
                    print("\nOutput: \n")
                    print(cc7())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "8"
                        break
                    elif selector == "-":
                        thoption = "6"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "8":
                while True:
                    os.system("cls")
                    print("___________________________________________________")
                    print("|                CODE CHALLENGE #8:               |")
                    print("___________________________________________________")
                    print("Source Code: \n")
                    print(inspect.getsource(cc8))
                    print("\nOutput: \n")
                    print(cc8())
                    print("___________________________________________________")
                    print("     > [-] PREVIOUS\n     > [+] NEXT\n     > [9] BACK\n     > [0] MAIN MENU")
                    print("___________________________________________________")
                    selector = input("--> ")

                    if selector == "9":
                        thvar = None
                        thoption = None
                        break
                    elif selector == "0":
                        thvar = None
                        mainoption = True
                        break
                    elif selector == "+":
                        thoption = "9"
                        break
                    elif selector == "-":
                        thoption = "7"
                        break
                    else:
                        os.system("cls")
                        slow_print("Error: Invalid Input, Please Try Again.")
                        time.sleep(1)
            elif thoption == "9":
                    while True:
                        os.system("cls")
                        print("___________________________________________________")
                        print("|                CODE CHALLENGE #9:               |")
                        print("___________________________________________________")
                        print("Source Code: \n")
                        print(inspect.getsource(cc9))
                        print("\nOutput: \n")
                        print(cc9())
                        print("___________________________________________________")
                        print("     > [-] PREVIOUS\n     > [9] BACK\n     > [0] MAIN MENU")
                        print("___________________________________________________")
                        selector = input("--> ")
    
                        if selector == "9":
                            thvar = None
                            thoption = None
                            break
                        elif selector == "0":
                            thvar = None
                            mainoption = True
                            break
                        elif selector == "-":
                            thoption = "8"
                            break
                        else:
                            os.system("cls")
                            slow_print("Error: Invalid Input, Please Try Again.")
                            time.sleep(1)
            elif thoption == "0":
                break
            else:
                thvar = None
                thoption = None
                os.system("cls")
                slow_print("Error: Invalid Input, Please Try Again.")
                time.sleep(1)
            
    elif foption == "0":
        break
    else:
        os.system("cls")
        slow_print("Error: Invalid Input, Please Try Again.")
        time.sleep(1)
