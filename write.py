def write_medicine_file(medicines):
    try:
        with open("medicine.txt", "w") as file:
            for med in medicines:
                line = med['name'] + "," + med['brand'] + "," + str(med['stock']) + "," + str(med['tablet_price']) + "," + str(med['strip_price']) + "," + str(med['per_strip']) + "\n"
                file.write(line)

    except:
        print("Error writing file!")