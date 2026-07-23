def add_notes(name,sub,note):
    Seperator = "-"*35
    with open("StudentNotes/notes.txt", "a") as f:
        f.write(f"Student Name : {name}\n")
        f.write(f"Subject : {sub}\n")
        f.write(f"Note : {note}\n")
        f.write(Seperator + "\n")
    print("Note Added Successfully")
def search_note(name):
    with open("StudentNotes/notes.txt", "r") as f:
        lines = f.readlines()
        for i in range(len(lines)) :
          if name in lines[i]:
            for j in range(i, len(lines)):
               if lines[j].startswith("-"):
                   break
               print(lines[j], end="")
            return
        print("Notes not found!")
def Update_note(name):
    menu2 = ["1. Name", "2. Subject", "3. Notes", "4. Nothing"]
    with open("StudentNotes/notes.txt", "r") as f:
        line = f.readlines()
        for i in range(len(line)):
            if name in line[i]:
                for j in range(i,len(line)):
                    if line[j].startswith("-"):
                        break
                    print(line[j], end="")
                print("What do you want to Update : ")
                for item in menu2:
                     print(item)
                choose = int(input("Enter Your Choice : "))
                if choose == 1:
                    new_name = input("Enter new name : ")
                    line[i] = f"Student Name : {new_name}\n"
                    with open("StudentNotes/notes.txt", "w") as f:
                        f.writelines(line)
                    print("Name Updated Successfully!")
                    return
                if choose == 2:
                       new_subject = input("Enter new subject : ")
                       line[i+1] = f"Subject : {new_subject}\n"
                       with open("StudentNotes/notes.txt", "w") as f:
                           f.writelines(line)
                       print("Subject Updated Successfully!")
                       return
                if choose == 3:
                    new_note= input("Enter new note : ")
                    line[i+2] = f"Note : {new_note}\n"
                    with open("StudentNotes/notes.txt", "w") as f:
                        f.writelines(line)
                    print("Note Updated Successfully!")
                    return
                if choose == 4:
                    return
        print("Note Doesn't Exist!")
def Delete_note(name):
    new_lines = []
    with open("StudentNotes/notes.txt", "r") as f:
        skip = False
        line = f.readlines()
        for i in range(len(line)):
            if name in line[i]:
                skip = True
            elif skip:
                if line[i].startswith("-"):
                    skip = False    
                continue
            elif not skip: 
                new_lines.append(line[i])
        with open("StudentNotes/notes.txt", "w") as file:
            file.writelines(new_lines)
            print("Notes have been deleted!")
            return
menu = [
    "1. Add Note",
    "2. View All Notes",
    "3. Search Note",
    "4. Update Note",
    "5. Delete Note",
    "6. Count Total Notes",
    "7. Clear All Notes",
    "8. Exit"
]

while True:
    print("\n" + "=" * 40)
    print("      STUDENT NOTES MANAGER")
    print("=" * 40)

    for item in menu:
        print(item)

    print("=" * 40)

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    if choice == 1:
       name = input("Student name : ")
       sub = input("Subject : ")
       note = input("Take a note : ")
       add_notes(name,sub,note)
    elif choice == 2:
        with open("StudentNotes/notes.txt", "r") as f:
            content = f.read()
            if content:
                print(content)
            else :
                print("Note is Empty")
    elif choice == 3:
        name = input("Enter Student Name you want to Search : ")
        search_note(name)
    elif choice == 4:
        name = input("Enter the student name : ")
        Update_note(name)
    elif choice == 5:
        name = input("Enter the student name of the note you want to delete : ")
        Delete_note(name)
    elif choice == 6:
       count = 0
       with open("StudentNotes/notes.txt", "r") as f:
           lines = f.readlines()
           for i in range(len(lines)):
               if lines[i].startswith("-"):
                   count += 1
           print(f"Total Notes : {count}")
    elif choice == 7:
        with open("StudentNotes/notes.txt", "w") as f:
           pass
        print("All notes have been Deleted!")
    elif choice == 8:
        print("Thank you for using Student Notes Manager!")
        break
    else:
        print("❌ Invalid choice!")