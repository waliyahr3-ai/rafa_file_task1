with open("student_info.txt", "w") as file:
    file.write("C12\n")
    file.write("C23\n")
    file.write("C44\n")
with open("student_info.txt", "a") as file:
    file.write("C55\n")
    file.write("C66\n")
    file.write("C77\n")
    file.write("C88\n")
with open("student_info.txt", "r") as file:
    for line in file:
        print(line.strip())