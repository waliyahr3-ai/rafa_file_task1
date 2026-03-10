with open("students.csv", "r") as file:
    next(file)
    for line in file:
        data = line.strip().split(",")
        name = data[0]
        section = data[1]
        age = data[2]
        print(name, "is in section", section + ", her age is", age)