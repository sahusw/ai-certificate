def start_game():
    print("The Treasure Hunt\n\n")
    print("Somewhere nearby, someone buried a treasure")
    print("chest a long time ago (allegedly). You've decided to go look for it.\n")

    name = input("Before we start, what's your name? ").strip()
    if not name:
        name = "Friend"

    print(f"\nAlright, {name}. You head outside and reach a fork in the path.\n")
    print("You can go one of two ways:")
    print("  1. Through the woods to the left")
    print("  2. Toward the old cave to the right")

    while True:
        choice = input("\nWhich way? (1/2): ").strip()
        if choice == "1":
            forest_path(name)
            break
        elif choice == "2":
            cave_path(name)
            break
        else:
            print("Please enter 1 or 2.")


def forest_path(name):
    print("You head into the woods. It's quiet and a bit muddy.")
    print("After a while you come to another choice:")
    print("  1. Follow the stream that runs along the left")
    print("  2. Climb a tree to try and get a better look around")

    while True:
        choice = input("\nWhat do you do? (1/2): ").strip()
        if choice == "1":
            print("\nYou follow the stream for a while. Eventually it widens")
            print("out near a rocky bank. Tucked under a flat stone you")
            print("notice an old wooden chest")
            print(f"\nNice work, {name}. You found the treasure!")
            break
        elif choice == "2":
            print("\nYou pick a tree and start climbing. It's going fine")
            print("until you slip on some wet bark, fall to your death and die.")
            print(f"\nNo luck today, {name}. Maybe try a different approach next time.")
            break
        else:
            print("Please enter 1 or 2.")

    play_again()


def cave_path(name):
    print("You make your way to the cave, but it's darker than expected")
    print("You have two options:")
    print("  1. Use the small flashlight you brought with you")
    print("  2. Just walk in slowly and hope your eyes adjust")

    while True:
        choice = input("\nWhat do you do? (1/2): ").strip()
        if choice == "1":
            print("Smart. The flashlight makes things a lot easier to see.")
            print("You make your way through without any trouble and find")
            print("a small brown box near the back that you make out to be the chest")
            print(f"\nNice work, {name}. You found the treasure!")
            break
        elif choice == "2":
            print("\n" + "-" * 55)
            print("Your eyes don't really adjust. You make one wrong step")
            print("which causes you to fall into a ravine and die.")
            print(f"\nNo luck today, {name}. Maybe bring a flashlight next time.")
            break
        else:
            print("Please enter 1 or 2.")

    play_again()


def play_again():
    while True:
        choice = input("Want to play again? (yes/no): ").strip().lower()
        if choice in ("yes", "y"):
            print("\nOkay, starting over...\n")
            start_game()
            break
        elif choice in ("no", "n"):
            print("\nFair enough. See you next time:)")
            break
        else:
            print("Please enter yes or no.")


#main
if __name__ == "__main__":
    start_game()