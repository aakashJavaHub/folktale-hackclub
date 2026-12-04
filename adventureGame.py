print("You wake up locked inside an old detective's office with a ticking clock on the wall.")
choice = input("Enter '1' to explore, or enter '2' to leave")

if choice =="1":
    print("You decide to explore the detective's office")

    print("There is an old desk and a strange ticking clock.")

    choice2 = input("Enter '1' to inspect the desk, or '2' to inspect the clock")

    if choice2 == "1":
        print("You open the desk drawer and find a mysterious key!")
    elif choice2 == "2":
        print("You inspect the clock and notice something strange...")
    else:
        print("Invalid choice, please enter '1' or '2'")



elif choice == "2":
    print("You try to leave but the door is locked")
else:
    print("Invalid choice. Try again.")


print("Hi")