def read_medicine_file():
    medicines = []

    try:
        with open("medicine.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")

                med = {
                    "name": parts[0],
                    "brand": parts[1],
                    "stock": int(parts[2]),
                    "tablet_price": int(parts[3]),
                    "strip_price": int(parts[4]),
                    "per_strip": int(parts[5])
                }

                medicines.append(med)

    except:
        print("Error reading file!")

    return medicines