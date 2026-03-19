from pathlib import Path
import os

def create_folder():
    try:
        folder_name = input("Enter the folder name : ")
        p = Path(folder_name)
        if p.exists():
            print("Folder already exists")
        else:
            p.mkdir()
            print("Folder created successfully")
        
    except FileExistsError as err:
        print(f"Sorry, an error occured{err}")

def read_file_folder():
    p = Path("")
    item = list(p.rglob("*"))
    for i, v in enumerate(item):
        print(f"{i+1} : {v}")
        
def append_folder():
    try:
        read_file_folder()
        old_name = input("Enter the folder name you want to append : ")
        p = Path(old_name)
        if p.exists() and p.is_dir():
            new_name = input("Enter the new folder name : ")
            p.rename(new_name)
            print("Folder renamed successfully")
        else:
            print("Sorry,Folder does not exist or is not a directory")
    
    except FileNotFoundError as err:
        print(f"Sorry, an error occured{err}")
    except OSError as err:
        print(f"Sorry, an error occured{err}")        
        
def delete_folder():
    try:
        read_file_folder()
        folder_name = input("Enter the folder name you want to delete : ")
        p = Path(folder_name)
        if p.exists() and p.is_dir():
            p.rmdir()
            print("Folder deleted successfully")
        else:
            print("Sorry,Folder does not exist or is not a directory")
    
    except FileNotFoundError as err:
        print(f"Sorry, an error occured{err}")
    except OSError as err:
        print(f"Sorry, an error occured{err}")

def create_file():
    try:
        file_name = input("Enter the file name : ")
        p = Path(file_name)
        if not p.exists():
            with open(file_name, "w") as fs:
                content = input("Enter the content you want to write in the file : ")
                fs.write(content)
            print("File created successfully")
        else:
            print("File already exists")    
        
    except FileExistsError as err:
        print(f"Sorry, an error occured{err}")

def read_file():
    try:
        read_file_folder()
        file_name = input("Enter the file name you want to read : ")
        p = Path(file_name)
        if p.exists() and p.is_file():
            with open(file_name, "r") as fs:
                content = fs.read()
                print(content)
        else:
            print("Sorry,File does not exist or is not a file")
    
    except FileNotFoundError as err:
        print(f"Sorry, an error occured{err}")

def append_file():
    try:
        read_file_folder()
        file_name = input("Enter the file name you want to append : ")
        p = Path(file_name)
        if p.exists() and p.is_file():
            print("Options : -")
            print("1. Append content to the file")
            print("2. Rename the file")
            print("3. Overwrite the file")
            choose = int(input("Enter your choice : "))
            if choose == 1:
                with open(file_name, "a") as fs:
                    content = input("Enter the content you want to append to the file : ")
                    fs.write(content)
                print("Content appended successfully")
            elif choose == 2:
                new_name = input("Enter the new file name : ")
                new_path = Path(new_name)
                if not new_path.exists():
                    p.rename(new_path)   # rename OLD file
                    print("File renamed successfully")
                else:
                    print("Sorry, file with the new name already exists")
            else:
                with open(file_name, "w") as fs:
                    content = input("Enter the content you want to write in the file : ")
                    fs.write(content)
                print("File overwritten successfully")
    except FileNotFoundError as err:
        print(f"Sorry, an error occured{err}")

def delete_file():
    try:
        read_file_folder()
        file_name = input("Enter the file name you want to delete : ")
        p = Path(file_name)
        if p.exists() and p.is_file():
            os.remove(file_name)
            print("File deleted successfully")
        else:
            print("Sorry,File does not exist or is not a file")
    
    except FileNotFoundError as err:
        print(f"Sorry, an error occured{err}")
                            
                    
print("Option : - ")

print("1. Create a folder")
print("2. Read a file and folder")
print("3. Append to a folder")
print("4. Delete a folder")
print("5. Create a file")
print("6. Read a file")
print("7. Append to a file")
print("8. Delete a file")
print("0. Exit the program")

choose = int(input("Enter your choice : "))

if choose == 1:
    create_folder()
elif choose == 2:
    read_file_folder()
elif choose == 3:
    append_folder()
elif choose == 4:
    delete_folder()
elif choose == 5:
    create_file()
elif choose == 6:
    read_file()
elif choose == 7:
    append_file()
elif choose == 8:
    delete_file()
else:
    print("Invalid choice")    