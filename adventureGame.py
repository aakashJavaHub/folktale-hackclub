# Game setup
from random import choice

from test import answer, item

inventory = []
clues = []

desk_inspected = False
clock_solved = False
safe_opened = False
message_solved = False
final_solved = False


# Introduction

print("You wake up locked inside an old detective's office.")
print("The door is locked.")
print("A ticking clock hangs on the wall.")
print("An old desk sits in the corner.")
print("A note on the desk reads: Only those who solve the mystery may leave")

name = input("What is your name detective? ")

print("Welcome, " + name + " . ")
print("Your investigation begins now.")




# Main Game




while True:

    print("\n======================================")
    print("             OFFICE")
    print("======================================")

    print("\nWhat would you like to do?")
    print("1. Investigate the desk")
    print("2. Investigate the clock")
    print("3. Inspect the safe")
    print("4. Examine the mysterious message")
    print("5. View inventory")
    print("6. View clues")
    print("7. Ask for a hint")
    print("8. Try to unlock the exit")

    choice = input("\nEnter your choice: ")

    # Desk

    if choice == "1":

        if desk_inspected == False:
            print("\nYou walk towards the detective's desk")
            print("Inside the drawer, you discover a mysterious key")
            print("You also fina a hand written note.")

            inventory.append("Mysterious key")
            clues.append("The detective lef a handwritten note.")

            desk_inspected = True

        else:
            print("\nYou already searched the desk")



    # Clock Puzzle





    elif choice == "2":

        if clock_solved == False:

            print("\nYou examine the ticking clock.")
            print("An inscription read: ")
            print("'2, 4, 8, 16, __'")

            answer = input("\nWhat number comes next? ")

            if answer == "32":

                print("\nCorrect!")
                print("A hidden compartment opens.")
                print("Inside, you find a strange message.")

                inventory.append("Strang Message")
                clues.append("The clock revealed the number 32.")

                clock_solved = True

            else:

                print("\nIncorrect. Try investigating again.")


        else:

            print("\nYou have already solved the clock puzzle.")




    # Safe Puzzle




    elif choice == "3":

        if safe_opened == True:

            print("\nThe safe is already open.")

        elif "Mysterious key" not in inventory:

            print("\nThe safe has a small keyhole.")
            print("You need to find a key first.")

        else:

            print("\nYou approach the detective's safe")
            print("It requires a three digit combination.")

            print("\nA note reads: ")
            print("The first digit is 2")
            print("The second digit is twice the first one")
            print("The third digit is the sum of the first two")


            answer = input("\nEnter the combinations")

            if answer == "246":

                print("\nCLICK!")
                print("The safe opens")

                print("Inside, you find an important document")

                inventory.append()
                clues.append()

                safe_opened = True

            else:

                print("\nIncorrect Combination")



    # Mysterious Message






    elif choice == "4":

        if "Strange Message" not in inventory:

            print("\nYou haven't discovered the message yet")

        elif message_solved == True:

            print("You have already decoded this message.")

        else:

            print("\nYou examine the mysterious message")
            print("It reads: ")
            print("I am an odd number")
            print("Remove one letter and I become even")
            print("What number am I? ")

            answer = input("\nEnter your answer: ")


            if answer.lower() == "seven":

                print("\nCorrect!")
                print("The detective was hiding something important. ")

                clues.append("The secret message's answer was seven")
                message_solved = True

            else:

                print("\nIncorrect!, Think Carefully")









    # Inventory









    elif choice == "5":


        print("\n========== INVENTORY ==========")


        if len(inventory) == 0:

            print("Your inventory is empty")

        else:


            for item in inventory:

                print("- " + item)











    #Clues









    elif choice == "6":

        print("\n========== CLUES ==========")


        if len(clues) == 0:

            print("You haven't discovered any clues")

        else:

            for clue in clues:

                print("- " + clues)








    # Hint System


    elif choice == "7":

        print("\n========== HINTS ==========")


        print("1. Desk")
        print("2. Clock")
        print("3. Safe")
        print("Mysterious Mesaage")
        print("Final Puzzle")

        hint = input("\nWhich puzzle needs a hint?")


        if hint == "1":

            print("Hint: Check inside the desk drawer.")

        elif hint == "2":

            print("Hint: Each number is multiplied by 2")

        elif hint == "3":

            print("Hint: Read the three instructions very carefully")

        elif hint == "4":

            print("Hint: Think of how the number is spelled.")

        elif hint == "5":

            print("Hint: Look at the number of clues you have collected")

        else:

            print("Invalid hint selection")





    # Final puzzle








    elif choice == "8":

        if safe_opened == True and clock_solved == True and message_solved == True:

            print("\n======================================")
            print("             FINAL PUZZLE")
            print("======================================")


            print("\nA final message appears of the door")
            print("What is the missing number?")
            print("3, 6, 12, __")


            answer = input("\nEnter your answer")


            if answer == "48":

                print("\nThe Door unlocks")
                print("You have solved the mysery")


                final_solved = True
                break

            else:

                print("Incorrect,the door remains locked.")


        else:

            print("You haven't collected enough evidence")
            print("Solve the clock, safe, and message puzzles first")





    # Invalid Choice







    else:

        print("\n Invalid choice, enter a number from 1 to 8. ")










# Endings













if final_solved == True:

    print("\n======================================")
    print("                ENDING")
    print("======================================")

    if len(inventory) >= 3:

        print("\nENDING 1: THE MASTER DETECTIVE")
        print("You escaped with all the important evidence")
        print("You discovered the detective's hidden secret")



    elif len(clues) >= 3:

        print("\nENDING 2: THE GREAT ESCAPE")
        print("You solved the mysery and escaped")
        print("However, some secrets remain undiscovered")



    else:

        print("\nENDING 3: THE MYSTERIOUS ESCAPE")
        print("You escaped but never uncovered the entire truth")


    print("Congratulations, " + name + "!")
    print("Thank you for playing the detective's last case")











