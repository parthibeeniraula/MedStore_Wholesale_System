from read import read_medicine_file
from operations import display_medicines, buy_medicine, restock_medicine


def main():

    medicines = read_medicine_file()

    print("              ====================================")
    print("                  Welcome to MedStore Wholesale   ")
    print("              ====================================")

    while True:

        print("\nMenu:")
        print("1. Display Medicines")
        print("2. Buy Medicine")
        print("3. Restock Medicine")
        print("4. Exit")

        # VALIDATED INPUT
        while True:
            choice = input("Enter your choice: ")

            if choice in ["1", "2", "3", "4"]:
                break
            else:
                print("Error: Enter 1, 2, 3 or 4 only!")

        if choice == "1":
            display_medicines(medicines)

        elif choice == "2":
            buy_medicine(medicines)

        elif choice == "3":
            restock_medicine(medicines)

        elif choice == "4":
            print("Thank you!")
            break


main()