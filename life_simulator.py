money = 100
energy = 100
knowledge = 0

print("=== Life Simulator ===")

while True:
    print("\nMoney:", money)
    print("Energy:", energy)
    print("Knowledge:", knowledge)

    print("\n1. Study")
    print("2. Work")
    print("3. Rest")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        knowledge += 10
        energy -= 15
        print("You studied and learned something new.")

    elif choice == "2":
        money += 20
        energy -= 20
        print("You worked and earned money.")

    elif choice == "3":
        energy += 25

        if energy > 100:
            energy = 100

        print("You rested.")

    elif choice == "4":
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice.")

    if energy <= 0:
        print("\nYou are too tired. Game Over.")
        break
