# Game Setup

inventory = []
clues = []

name = ""

desk_inspected = False
clock_solved = False
safe_opened = False
message_solved = False
final_solved = False


game_finished = False



# Introduction



def introduction():

    global name

    print("\n" + "=" * 55)
    print("             THE DETECTIVE'S LAST CASE")
    print("=" * 55)

    print("\nYou slowly open your eyes.")
    print("You are inside an old detective's office.")
    print("The windows are locked.")
    print("The main exit door refuses to open.")

    print("\nAn old desh sits in the corner.")
    print("A strange clock ticks on the wall")
    print("A mysterious safe rests beside a bookshelf")

    print("/nA message is written on the wall: ")
    print("Only those who solve the mystery may leave")

    name = input("\nWhat is your name?")

    while name.strip() == "":

        name = input("Please enter your name: ")

    name = name.strip()

    print("\nWelcome, " + name)
    print("Your investigation begins now")

    input("\nPress ENTER to continue...")



# Display system




def divider():

    print("\n" + "=" * 55)


def pause():

    print("\nPress ENTER to continue...")


def view_inventory():

    divider()
    print("                    INVENTORY")
    divider()


    if len(inventory) == 0:

        print("Your inventory is empty.")

    else:

        for item in inventory:

            print("- " + item)

    pause()


def view_clues():

    divider()
    print("                      CLUES")
    divider()

    if len(clues) == 0:

        print("You haven't discovered any clues")

    else:

        for clue in clues:

            print("- " + clue)

    pause()




# Hint System




def get_hint():

    divider()
    print("                    HINT SYSTEM")
    divider()

    print("Which puzzle would you like a hint for")

    print("\n1. Desk")
    print("2. Clock")
    print("3. Safe")
    print("4. Mysterious Message")
    print("5. Final Puzzle")
    print("6. Return")


    hint = input("\nPlease Enter your choice: ")


    if hint == "1":

        print("\nHINT: ")
        print("Look carefully inside the desk drawer.")


    elif hint == "2":

        print("\nHINT: ")
        print("Look at how each number changs")


    elif hint == "3":

        print("\nHINT: ")
        print("Read all three instructions")
        print("The digits are connected mathematically")


    elif hint == "4":

        print("\nHINT: ")
        print("Think about how the number is spelled")


    elif hint == "5":

        print("\nHINT: ")
        print("Look at how the numbers are increasing")


    elif hint == "6":

        print("Returning to the office")


    else:

        print("Invalid hint selection")

    pause()




# Desk Room





def desk_room():

    global desk_inspected

    while True:

        divider()
        print("                      DESK ROOM")
        divider()


        print("\nYou enter the desk room")
        print("An old wooden desk sits in front of you")

        print("\nWhat would you to do")

        print("1. Investigate the door")
        print("2. Look around the room")
        print("3. View inventory")
        print("4. View clues")
        print("5. Leave the room")


        action = input("\nEnter your choice: ")

        if action == "1":

            if desk_inspected:

                print("\nYou have already investigated the desk")


            else:

                print("\nYou walk towards the desh")
                print("You slowly open the drawer")


                print("\ninside, you discover a mysterious key")
                print("Beneath the key is a handwritten note")


                print("\nThe note reads: ")
                print("The truth is hidden in plain sight")


                inventory.append("Mysterious Key")

                clues.append("A handwritten note says the truth is hidden in plain sight")


                desk_inspected = True

                print("\nMysterious key added to inventory")


            pause()






    # Look Around






        elif action == "2":

            print("\nYou examine the room")

            print("There are scratches on the desk")
            print("Someone appears to have sarched the desk before you")

            pause()





    # Inventory







        elif action == "3":

            view_inventory()








    # Clues










        elif action == "4":

            view_clues()










    # Leave











        elif action == "5":

            print("\nYou leave the desk room")

            break


        else:

            print("Invalid choice")

            pause()









# Clock Room













def clock_room():

    global clock_solved

    while True:

        divider()
        print("                     CLOCK ROOM")
        divider()


        print("\nA large ticking clock hangs on the wall")

        print("It's hands appear to be frozen")

        print("\nWhat would you like to do")


        print("1. Examine the clock")
        print("2. Look around the room")
        print("3. View inventory")
        print("4. View clues")
        print("5. Leave the room")


        action = input("\nEnter you choice: ")


        #Clock Puzzle


        if action == "1":

            if clock_solved == True:

                print("\nYou have already solved the clock puzzle")


            else:

                print("\nYou examine the clock closely")