stu={'Arun': 85, 'Priya': 90}
while True:
  print("Student Record Manager")
  print("1. Add Student")
  print("2. View all students")
  print("3. Search Student")
  print("4. Exit")
  c=input("Enter choice:")

  if c=='1':
    name = input("Enter student name: ")
    mark = int(input("Enter student mark: "))
    stu[name] = mark
    print("Student added successfully!")

  elif c=='2':
     if stu:
        for name, mark in stu.items():
            print(name, ":", mark)
     else:
        print("No student records found")

  elif c=='3' :
    name = input("Enter student name to search: ")

    if name in stu:
        print("Name:", name)
        print("Mark:", stu[name])
    else:
        print("Student not found")

  elif c=='4':
    print("Exit")
    break
  else:
    print("Invalid choice")

 



