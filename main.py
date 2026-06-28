#file handling crud operation system python project

from pathlib import Path
import os

def createfile():
    try:
        name=input("Pls tell your file name: ")
        path=Path(name)
        if not path.exists():
            with open(name, 'w') as f:
                data=input("What you want to write in the file: ")
                f.write(data)
            print(f"File '{name}' created successfully.")
        else:
            print(f"ERROR: File '{name}' already exists.")
    except Exception as err:
        print(f"An error occurred: {err}")

def readfile():
    try:    
        name=input("Pls tell your file name: ")
        path=Path(name)
        if path.exists():
            with open(name, 'r') as f:
                content=f.read()
                print("File content is:\n", content)
        else:
            print(f"ERROR: File '{name}' does not exist.")
    except Exception as err:
        print(f"An error occurred: {err}")


def updatefile():
    try:
        name=input("Pls tell your file name: ")
        path=Path(name)
        if path.exists():
            print("operations:")
            print("1. renaming the file")
            print("2. appending data to the file")
            print("3. overwriting the file")

            choice=int(input("Enter your choice: "))

            if choice == 1:
                newname= input("Tell your new file name:- ")
                new_path = Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("renamed succesfully!")
                else:
                    print("file already exists")
        elif choice == 2:
            with open(path, 'a') as f:
                data= input("What do you want to append:- ")
                f.write(" \n"+data)
                print("successfully appended")

        elif choice == 3:
            with open(path, 'w') as f:
                with open(path, 'a') as f:
                    data= input("What do you want to overwrite:- ")
                    f.write(" \n"+data)
                    print("successfully overwritten")
    except Exception as err:
        print(f"An error occurred as {err}")

def deletefile():
    try:
        name= input("Please tell your file name:= ")
        path= Path(name)
        if path.exists():
            path.unlink()
            print("File deleted successfully")
        else:
            print("Error: no such file exits")
    except Exception as err:
        print(f"An error occurred as {err}")

print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

a=int(input("Enter your choice: "))

if a==1:
    createfile()

if a==2:
    readfile()

if a==3:
    updatefile()

if a==4:
    deletefile()