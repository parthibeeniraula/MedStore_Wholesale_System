from write import write_medicine_file


# DISPLAY
def display_medicines(medicines):

    print("\nAvailable Medicines:\n")

    print("-" * 115)

    print(
        "Name".ljust(25) + " | " +
        "Brand".ljust(20) + " | " +
        "Stock".rjust(8) + " | " +
        "Rate/Tablet".rjust(15) + " | " +
        "Rate/Strip".rjust(15) + " | " +
        "Tablet/Strip".rjust(15)
    )

    print("-" * 115)

    for med in medicines:
        print(
            med['name'].ljust(25) + " | " +
            med['brand'].ljust(20) + " | " +
            str(med['stock']).rjust(8) + " | " +
            str(med['tablet_price']).rjust(15) + " | " +
            str(med['strip_price']).rjust(15) + " | " +
            str(med['per_strip']).rjust(15)
        )

    print("-" * 115)


# INVOICE
def generate_invoice(customer, items, total):

    import datetime
    now = datetime.datetime.now()

    filename = "invoice_" + str(now.year) + str(now.month) + str(now.day) + "_" + str(now.hour) + str(now.minute) + str(now.second) + ".txt"

    file = open(filename, "w")

    print("\n=========== INVOICE ===========")
    print("Customer Name:", customer)
    print("Date:", now)

    file.write("=========== INVOICE ===========\n")
    file.write("Customer Name: " + customer + "\n")
    file.write("Date: " + str(now) + "\n\n")

    print("\nItems Purchased:")
    file.write("Items Purchased:\n")

    for item in items:
        print("-----------------------------")
        print("Medicine :", item["name"])
        print("Brand    :", item["brand"])
        print("Quantity :", item["qty"])
        print("Total    :", item["total"])
        print("Discount :", item["discount"])
        print("Amount   :", item["amount"])

        file.write("-----------------------------\n")
        file.write("Medicine : " + item["name"] + "\n")
        file.write("Brand    : " + item["brand"] + "\n")
        file.write("Quantity : " + str(item["qty"]) + "\n")
        file.write("Total    : " + str(item["total"]) + "\n")
        file.write("Discount : " + str(item["discount"]) + "\n")
        file.write("Amount   : " + str(item["amount"]) + "\n")

    print("\nTotal Bill:", total)
    print("==============================")

    file.write("\nTotal Bill: " + str(total) + "\n")
    file.write("==============================\n")

    file.close()

    print("\nInvoice saved successfully!")


# BUY
def buy_medicine(medicines):

    print("\n--- Purchase Section ---")

    # CUSTOMER NAME VALIDATION
    while True:
        customer = input("Enter customer name: ").strip()

        if customer == "":
            print("Error: Name cannot be empty!")
        elif customer.isdigit():
            print("Error: Name cannot be numeric!")
        else:
            break

    total_bill = 0
    items = []

    while True:

        #Writes updated data of medicine to the file
        display_medicines(medicines)

        # MEDICINE NAME VALIDATION 
        while True:
            name = input("\nEnter medicine name: ").strip()

            if name == "":
                print("Error: Medicine name cannot be empty!")
                continue

            if name.isdigit():
                print("Error: Medicine name cannot be numeric!")
                continue

            found = None
            for med in medicines:
                if med['name'].strip().lower() == name.lower():
                    found = med
                    break

            if found is None:
                print("Error: Medicine not found!")
                continue

            break

        # QUANTITY VALIDATION
        while True:
            try:
                qty = int(input("Enter quantity (tablets): "))

                if qty <= 0:
                    print("Error: Quantity must be greater than 0!")
                elif qty > found['stock']:
                    print("Error: Not enough stock available!")
                else:
                    break

            except ValueError:
                print("Error: Please enter a valid number!")

        # CALCULATION
        strips = qty // found['per_strip']
        remaining = qty % found['per_strip']

        strip_cost = strips * found['strip_price']
        tablet_cost = remaining * found['tablet_price']

        total = strip_cost + tablet_cost

        # DISCOUNT
        discount = 0
        if qty >= 100:
            discount = total * 0.10
        elif qty >= 50:
            discount = total * 0.05

        final_amount = total - discount

        # UPDATE
        found['stock'] -= qty
        total_bill += final_amount

        items.append({
            "name": found['name'],
            "brand": found['brand'],
            "qty": qty,
            "total": total,
            "discount": discount,
            "amount": final_amount
        })

        print("\n--- Item Summary ---")
        print("Total Amount      :", total)
        print("Discount Amount   :", discount)
        print("Final Amount      :", final_amount)

        # YES/NO VALIDATION
        while True:
            more = input("Buy more? (yes/no): ").lower()

            if more == "yes" or more == "no":
                break
            else:
                print("Error: Enter yes or no only!")

        if more != "yes":
            break

    write_medicine_file(medicines)
    generate_invoice(customer, items, total_bill)

    print("\nPurchase successful!")


# RESTOCK
def restock_medicine(medicines):

    print("\n--- Restock Section ---")

    while True:

        while True:
            name = input("Enter medicine name: ").strip()

            if name == "":
                print("Error: Medicine name cannot be empty!")
            elif name.isdigit():
                print("Error: Medicine name cannot be numeric!")
            else:
                break

        found = None
        for med in medicines:
            if med['name'].strip().lower() == name.lower():
                found = med
                break

        if found is None:
            print("Error: Medicine not found!")
            continue

        while True:
            try:
                qty = int(input("Enter quantity to add: "))

                if qty <= 0:
                    print("Error: Quantity must be greater than 0!")
                else:
                    break

            except ValueError:
                print("Error: Please enter a valid number!")

        found['stock'] += qty

        print("Stock updated! New stock:", found['stock'])

        while True:
            more = input("Restock more? (yes/no): ").lower()

            if more == "yes" or more == "no":
                break
            else:
                print("Error: Enter yes or no only!")

        if more != "yes":
            break

    write_medicine_file(medicines)
