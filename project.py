import os 

def create_file():
    filename = input("Enter filename to create: ")
    file = open(filename, "w")
    file.close()
    print("File created successfully")

def write_file():
    filename = input("Enter file name: ")
    data = input("Enter data to write: ")
    file = open(filename, "w")
    file.write(data)
    file.close()
    print("Data written into file")
    
def replace_file():
    filename = input("Enter filename: ")
    data = input("Enter new data: ")
    file = open(filename, "w")
    file.write(data)
    file.close()
    print("File data replaced")

def append_file():
    filename = input("Enter filename: ")
    data = input("Enter data to file: ")
    file = open(filename, "a")
    file.write("\n"+data)
    file.close()
    print("Data appended successfully")

def read_file():
    filename = input("Enter file name: ")
    file=open(filename, "r")
    print("\n Content inside file: ")
    print(file.read())
    file.close()

def rename_file():
    old_name = input("Enter old file name: ")
    new_name = input("Enter new file name: ")
    os.rename(old_name, new_name)
    print("File name replaced successfully")

def delete_file():
    filename = input("Enter file name to delete: ")
    os.remove(filename)
    print("File deleted successfully")

while True:
    print("\n File handling Menu ")
    print("1. Create File")
    print("2. Write data into File")
    print("3. Replace data in File")
    print("4. Append data into File")
    print("5. Read File")
    print("6. Rename File")
    print("7. Delete File")
    print("8. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        create_file()
    
    elif choice == 2:
        write_file()
    elif choice == 3:
        replace_file()

    elif choice == 4:
        append_file()

    elif choice == 5:
        read_file()

    elif choice == 6:
        rename_file()

    elif choice == 7:
        delete_file()
    
    elif choice == 8:
        print("Exiting Program....")
        break 
    else:
        print("Invalid option")