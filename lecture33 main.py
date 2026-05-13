#project -> CRUD Operations (CREATE READ UPDATE DELETE)

#Exception handling
"""
try
except"""

from pathlib import Path
import os # operating system
def readfileandfolder():
    # C:\Users\Ritik Tomar\OneDrive\Desktop\File handling
        try:
            p = Path("")
            items = list(p.rglob('*'))
            for index, file in enumerate(items):
                print(f"{index} - {file}")
        except Exception as e:
            print(e)

def create_file():
    try:
        readfileandfolder()
        file_name = input("Enter name of your file:")
        p = Path(file_name)
        if p.exists():
            print("File already exists")
        else:
            with open(file_name,"w") as file:
                content = input("Enter your file content:")
                file.write(content)
                print("File addded!")
    except Exception as e:
        print(e)
def read_file():
    readfileandfolder()
    try:
        file_name = input("Enter name of your file:")
        p = Path(file_name)
        if p.exists():
            with open(file_name,"r") as file:
                print(file.read())
        else:
            print("File not found!")
    except Exception as e:
        print(e)
    
def update_file():
    try:
        readfileandfolder()
        file_name = input("Enter name of your file:")
        p = Path(file_name)
        if p.exists():
            print("Press 1 to overwrite the content:-")
            print("Press 2 to append new content:-")
            option = int(input("Enter your choice for updating a file:-"))
            if option == 1 :
                with open(file_name,"w") as file:
                    content = input("Enter your content:-")
                    file.write(content)
                    print("CONTEND CHANGE....")

            elif option == 2:
                with open(file_name,"a") as file:
                    content = input("Enter your content:-")
                    file.write(content)
                    print("CONTEND CHANGE....")
            else:
                print("Invalid input")
        else:
            print("FILE DOES NOT EXISTS!")
    except Exception as e:
        print(e)

def delete_file():
    try:
        readfileandfolder()
        file_name = input("Enter name of your file:")
        p = Path(file_name)
        if p.exists():
            os.remove(p) #OS is removing path of the file completely from the system.
            print("FILE DELETED")
        else:
            print("FILE DOES NOT EXISTS!!")
    except Exception as e:
        print(e)

def rename_file():
    try:
        readfileandfolder()
        file_name = input("Enter name of your file:-")
        p = Path(file_name)
        if p.exists():
            new_file = input("Enter new name of your file:")
            p.rename(new_file)
            print("File Renamed!")
        else:
            print("file not found!")
    except Exception as e:
        print(e)

def create_folder():
    try:
        readfileandfolder()
        folder_name = input("Enter name of your folder:-")
        p = Path(folder_name)
        if p.exists():
            print("Folder already exists!")
        else:
            p.mkdir()
            print("Folder created!")
    except Exception as e:
        print(e)
    
def delete_folder():
    try:
        readfileandfolder()
        folder_name = input("Enter name of your folder:-")
        p = Path(folder_name)
        if p.exists():
            p.rmdir()
            print("Folder Deleted!!")
        else:
            print("Folder not found!")
    except Exception as e:
        print(e)

def create_file_in_folder():
    try:
        folder_name = input("Enter your folder name:")
        file_name = input("Enter name  of your file:")
        p = Path(folder_name/file_name)
        if p.exists():
            print("file already exists!")
        else:
            with open(file_name,"w") as file:
                content = input("Enter your file content:")
                file.write(content)
                print("File addded!")
    except Exception as e:
        print(e)
        
    
while True:
    print("Press 1 for creating a file:")
    print("Press 2 for reading a file:")
    print("Press 3 for updating a file:")
    print("Press 4 for deleting a file:")
    print("Press 5 for renaming a file:")
    print("Press 6 for creating a folder:")
    print("Press 7 for remove a folder:")
    print("Press 8 for creating a file in a new folder")
    print("Press 0 for exiting....")
    option = int(input("Enter your choice:"))
    if option == 1:
        create_file()
    elif option == 2:
        read_file()
    elif option == 3:
        update_file()
    elif option == 4:
        delete_file()
    elif option == 5:
        rename_file()
    elif option == 6:
        create_folder()
    elif option == 7:
        delete_folder()
    elif option == 8:
        create_file_in_folder()
    elif option == 0:
        break