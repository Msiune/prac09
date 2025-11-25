"""
taxi simulator
CP1404/CP5632 Practical

"""
from taxi import Taxi
from silver_service_taxi import SilverServiceTaxi

menu = "q)uit, c)hoose taxi, d)rive"


def main():
    current_taxi = None
    bill_to_date = 0.0
    taxis = [Taxi("Prius", 100), SilverServiceTaxi("Limo", 100, 2), SilverServiceTaxi("Hummer", 200, 4)]
    print("Let's drive!")
    choice = get_choice()
    while choice != 'q':
        if choice == 'c':
            try:
                current_taxi = select_taxi(taxis)
                print(f"Bill to date: ${bill_to_date:.2f}")
            except (ValueError, IndexError):
                print("Please enter a valid number.")
        elif choice == 'd':
            if current_taxi:
                try:
                    current_taxi.start_fare()
                    distance = int(input("Drive how far?: "))
                    current_taxi.drive(distance)
                    bill_to_date += current_taxi.get_fare()
                    print(f"Your {current_taxi.name} trip cost you ${current_taxi.get_fare():.2f}")
                except ValueError:
                    print("Invalid distance")
            else:
                print("You need to choose a taxi before you can drive.")
        else:
            print("Invalid option")
        choice = get_choice()

    print(f"Your total trip cost: ${bill_to_date:.2f}")
    print("Taxis are now:")
    display_taxis(taxis)


def get_choice():
    """print menu and get user input"""
    print("q)uit, c)hoose taxi, d)rive")
    return input(">>>").lower()


def display_taxis(taxis):
    """display taxis"""
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")


def select_taxi(taxis):
    """Allow the user to choose a taxi from the available list"""
    print("Taxis available:")
    display_taxis(taxis)
    current_taxi = taxis[int(input("Choose taxi: "))]
    return current_taxi


main()
