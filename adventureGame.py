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

                print("An inscription is carved behind it")

                print("\n       2, 4, 6, 8, 16, __")

                print("\nWhat number comes next?")

                answer = input("Your answer: ").strip()


                if answer == "32":

                    print("\nCorrect!")

                    print("The clock suddenly starts ticking")
                    print("A hidden compartment opens")
                    print("Inside, you discover a strange message")


                    inventory.append("Strange Message")
                    clues.append("The clock revealed the number sequence 2, 4, 6, 8, 16, 32")


                    clock_solved = True

                    print("\nStrange message added to inventory")

                else:

                    print("\nIncorrect")

                    print("Think about how the number changes")

            pause()





        # Room Description








        elif action == "2":

            print("\nThe room is unusually quiet...")

            print("A small component")

            print("You wonder what else the detective is hiding.")

            pause()


        elif action == "3":

            view_inventory()


        elif action == "4":

            view_clues()


        elif action == "5":

            print("\nYou should leave the room")

            break


        else:

            print("\nInvalid choice")

            pause()









# Safe Room












def safe_room():


    global safe_opened


    while True:

        divider()
        print("                      SAFE ROOM")
        divider()


        print("\nA large metal safe rests against the wall.")

        print("There is a small keyhole and a combination lock")

        print("\nwhat would you like to do?")


        print("1. Investigate the safe")
        print("2. Look around the room")
        print("3. View inventory")
        print("4. View clues")
        print("5. Leave the room")


        action = input("\nEnter your choice: ")


        # Safe Puzzle



        if action == "1":

            if safe_opened:

                print("\nThe safe is already open")


            elif "Mysterious Key" not in inventory:


                print("\nYou approach the safe")

                print("It has a small keyhole")

                print("You need to find a key before continuing")


            else:

                print("\nYou insert the mysterious key")

                print("CLICK!")

                print("The keyhole unlocks the first mechanism")

                print("\nHowver, the combination lock remains.")

                print("\nA note is attached to the safe")


                print("\nThe first digit is 2.")
                print("The second digit is twice the first")
                print("The third digit is the sum of the first two")


                print("\nEnter the three digit combination: ")

                answer = input("Combination: ").strip()


                if answer == "246":

                    print("\nCLICK!")

                    print("The safe slowly opens")

                    print("\nInside, you discover an important document")

                    inventory.append("Important Document")

                    clues.append("The safe contained a document left by the detective")

                    safe_opened = True

                    print("\nImportant Document added to inventory")


                else:

                    print("\nIncorrect combination")

                    print("The safe remains locked.")


            pause()








        # Look around


        elif action == "2":

            print("\nYou examine the walls.")

            print("There are several old photographs")

            print("One photograph shows the detective standing")
            print("outside the same office")


            pause()


        elif action == "3":

            view_inventory()


        elif action == "4":

            view_clues()


        elif action == "5":

            print("\nYou leave the safe room")

            break


        else:

            print("\nInvalid choice")

            pause()








# Message Room







def message_room():


    global message_solved


    while True:

        divider()
        print("                    MESSAGE ROOM")
        divider()


        print("\nA mysterious message in pinned to the wall")

        print("Its writing looks old and faded")

        print("\nWhat would you like to do")

        print("1. Examine the myserious message")
        print("2. Look around the room")
        print("3. View inventory")
        print("4. View clues")
        print("5. Leave the room")


        action = input("\nEnter your choice: ")


        # Message Puzzle



        if action == "1":

            if "Strange Message" not in inventory:

                print("\nYou haven't discovered the strange message yet")

            elif message_solved:

                print("\nYou have already solved this message")

            else:

                print("\nYou examine the mysterious message")

                print("\nIt reads: ")

                print("I am an odd number")
                print("Remove one letter and I become even")

                print("\nWhat letter am I?")


                answer = input("Your answer: ").strip().lower()


                if answer == "seven":

                    print("\nCorrect!")

                    print("The message begins to make sense")

                    print("The detective was hiding something important")

                    clues.append("The mysterious message's answer was seven.")


                    message_solved = True


                else:

                    print("\nIncorrect")

                    print("Think carefully about the spelling")


            pause()




        # Room Description



        elif action == "2":

            print("\nThe room is covered in old documents")
            
            print("Some of the papers appear to have been torn.")

            print("You suspect that the detective was investigating")
            print("something before disappearing")

            pause()

        elif action == "3":

            view_inventory()

        elif action == "4":

            view_clues()

        elif action == "5":

            print("\nYou leave the message room")


            break


        else:

            print("\nInvalid choice")


            pause()




# Final Exit Room



def exit_room():


    global final_solved
    global game_finished


    divider()
    print("                       EXIT ROOM")
    divider()


    print("\nYou approach the large exit door")
    print("A digital keypad is attached to the wall.")

    print("A final message appears:")

    print("\n       3, 6, 12, __")

    print("\nBefore attempting the puzzle, you examine your evidence.")

    print("\nWhat would you like to do?")

    print("1. Attempt the final puzzle")
    print("2. View inventory")
    print("3. View clues")
    print("4. Return to the office")

    action = input("\nEnter your choice: ")

    if action == "1":

        if not (clock_solved and safe_opened and message_solved):

            print("\nThe keypad flashes red.")

            print("You haven't collected enough evidence.")

            print("\nYou must solve:")
            print("- The clock puzzle")
            print("- The safe puzzle")
            print("- The mysterious message")

            pause()

            return

        print("\nYou study the number sequence")

        answer = input("\nEnter the missing number: ").strip()


        if answer == "24":

            print("\nThe keypad flashes green.")

            print("CLICK!")

            print("\nTHE DOOR UNLOCKS.")

            final_solved = True
            game_finished = True

            pause()

            endings()

        else:

            print("\nIncorrect.")

            print("The door remains locked.")

            pause()

    elif action == "2":

        view_inventory()

    elif action == "3":

        view_clues()

    elif action == "4":

        print("\nYou return to the main office")

    else:

        print("\nInvalid choice")

        pause()




# Endings




def endings():


    divider()
    print("                       ENDING")
    divider()


    print("\nThe door opens slowly")

    print("You step outside the detectives office")

    print("After everything you discovered, ")
    print("you finally discovered what happened")

    #ENDING 1

    if len(inventory) >= 3 and len(clues) >= 3:

        divider()

        print("\nENDING 1: THE MASTER DETECTIVE")

        print("\nYou escaped with all the important evidence.")

        print("You discovered the detective's hidden secret.")

        print("Your investigation uncovered the entire mystery.")

        print("You are remembered as one of the greatest detectives.")


    # ENDING 2

    elif len(clues) >= 2:

        divider()

        print("\nENDING 2: THE GREAT ESCAPE")

        print("\nYou solved the mystery and escaped.")

        print("However, some secrets remain undiscovered.")

        print("Perhaps another detective will finish the investigation.")


    # ENDING 3

    else:

        divider()

        print("\nENDING 3: THE MYSTERIOUS ESCAPE")

        print("\nYou managed to escape.")

        print("But you never uncovered the entire truth.")

        print("Some mysteries are better left unsolved.")

    divider()

    print("\nCongratulations, " + name + "!")

    print("Thank you for playing THE DETECTIVE'S LAST CASE.")

    print("\n                    THE END")

    divider()



# Main Game




def main_game():


    global game_finished

    introduction()

    while not game_finished:

        divider()

        print("                    MAIN OFFICE")

        divider()

        print("\nWelcome back, " + name + ".")

        print("\nWhere would you like to go?")

        print("\n1. Desk Room")
        print("2. Clock Room")
        print("3. Safe Room")
        print("4. Message Room")
        print("5. Exit Door")

        print("\n6. View Inventory")
        print("7. View Clues")
        print("8. Ask for a Hint")
        print("9. Quit Game")

        action = input("\nEnter your choice: ").strip()


        # Desk Room

        if action == "1":

            desk_room()

        elif action == "2":

            clock_room()

        elif action == "3":

            safe_room()

        elif action == "4":

            message_room()

        elif action == "5":

            exit_room()

        elif action == "6":

            view_inventory()

        elif action == "7":

            view_clues()

        elif action == "8":

            get_hint()

        elif action == "9":


            confirm = input(
                "\nAre you sure you want to quit? (yes/no): "
            ).strip().lower()

            if confirm == "yes":

                print("\nThank you for playing.")

                game_finished = True


        else:

            print("\nInvalid choice")

            pause()




# Start Game




main_game()

































































