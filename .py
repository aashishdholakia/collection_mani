print("Welcome to Student Data Organizer!")
print("You can add, view, update, and delete student records.\n")

students = []
all_subjects = set()

while True:
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display Unique Subjects")
    print("6. Exit")

    choice = input("Enter choice (1-6): ")

    if choice == "1":
        sid = input("Enter Student ID: ")
        dob = input("Enter Date of Birth: ")
        id_dob = (sid, dob)

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        grade = float(input("Enter Grade: "))

        subs = input("Enter subjects (comma-separated): ").split(",")
        sub_list = []
        for s in subs:
            clean_s = s.strip()
            if clean_s != "":
                sub_list.append(clean_s)
                all_subjects.add(clean_s)

        student = {
            "id_dob": id_dob,
            "name": name,
            "age": age,
            "grade": grade,
            "subjects": sub_list
        }

        students.append(student)
        print("Student added!\n")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.\n")
        else:
            for st in students:
                sid = st["id_dob"][0]
                dob = st["id_dob"][1]
                print(f"ID: {sid}, DOB: {dob}, Name: {st['name']}")
                print("Age: {}, Grade: {}".format(st["age"], st["grade"]))
                print("Subjects: %s" % ", ".join(st["subjects"]))
                print("-----------------------------------")

    elif choice == "3":
        sid = input("Enter Student ID to update: ")
        found = False
        for st in students:
            if st["id_dob"][0] == sid:
                found = True
                st["age"] = int(input("Enter new Age: "))
                new_sub = input("Enter new Subject to add: ").strip()
                if new_sub != "":
                    st["subjects"].append(new_sub)
                    all_subjects.add(new_sub)
                print("Student updated!\n")
                break
    
        if not found:
            print("Student not found.\n")

    elif choice == "4":
        sid = input("Enter Student ID to delete: ")
        found = False
        for i in range(len(students)):
            if students[i]["id_dob"][0] == sid:
                del students[i]
                found = True
                print("Student deleted!\n")
                break
        if not found:
            print("Student not found.\n")

    elif choice == "5":
        if len(all_subjects) == 0:
            print("No subjects found.\n")
        else:
            print("Unique Subjects:")
            for sub in all_subjects:
                print("-", sub)
            print()