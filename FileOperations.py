#FileOperations.py
import os
import shutil
import glob
from datetime import datetime

from FileExcept import (
    CustomFileNotFoundError,
    FolderNotFoundError,
    FileAlreadyExistsError,
    InvalidFileOperationError
)

from FileValidation import (
    validate_file,
    validate_folder
)


# 1. ORGANIZE FILES

def organize_files():
    folder_path = input("ENTER FOLDER PATH: ")
    if not validate_folder(folder_path):
        raise FolderNotFoundError("Folder does not exist!")
    categories = {
        "Documents": [".pdf", ".doc", ".docx", ".txt",
                      ".ppt", ".pptx", ".xls", ".xlsx"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
    }

    for filename in os.listdir(folder_path):
        source_path = os.path.join(folder_path, filename)
        if not os.path.isfile(source_path):
            continue
        extension = os.path.splitext(filename)[1].lower()
        for category, extensions in categories.items():
            if extension in extensions:
                destination_folder = os.path.join(
                    folder_path, category
                )
                os.makedirs(destination_folder, exist_ok=True)
                destination_path = os.path.join(
                    destination_folder, filename
                )
                if os.path.exists(destination_path):
                    print("FILE ALREADY EXISTS:", filename)
                    break
                shutil.move(source_path, destination_path)
                print("MOVED:", filename, "->", category)
                break

    print("FILE ORGANIZATION COMPLETED!")

# 2. CREATE FOLDER

def create_folder():
    parent_path = input("ENTER PARENT FOLDER PATH: ")
    if not validate_folder(parent_path):
        raise FolderNotFoundError("Parent folder does not exist!")
    folder_name = input("ENTER NEW FOLDER NAME: ").strip()
    if not folder_name:
        raise InvalidFileOperationError("Folder name cannot be empty!")
    if os.path.basename(folder_name) != folder_name:
        raise InvalidFileOperationError("Enter only folder name!")
    new_folder = os.path.join(parent_path, folder_name)
    if os.path.exists(new_folder):
        raise FileAlreadyExistsError("Folder already exists!")
    os.mkdir(new_folder)
    print("FOLDER CREATED SUCCESSFULLY!")

# 3. RENAME FILE OR FOLDER
def rename_item():
    path = input("ENTER FILE OR FOLDER PATH: ")
    if not os.path.exists(path):
        raise CustomFileNotFoundError("Path does not exist!")
    new_name = input("ENTER NEW NAME: ").strip()
    if not new_name:
        raise InvalidFileOperationError("New name cannot be empty!")
    if os.path.basename(new_name) != new_name:
        raise InvalidFileOperationError("Enter only new name!")
    parent = os.path.dirname(path)
    new_path = os.path.join(parent, new_name)
    if os.path.exists(new_path):
        raise FileAlreadyExistsError("Name already exists!")
    os.rename(path, new_path)
    print("RENAMED SUCCESSFULLY!")

# 4. MOVE FILES
def move_files():
    source_folder = input("ENTER SOURCE FOLDER: ")
    destination_folder = input("ENTER DESTINATION FOLDER: ")
    if not validate_folder(source_folder):
        raise FolderNotFoundError("Source folder not found!")
    if not validate_folder(destination_folder):
        raise FolderNotFoundError("Destination folder not found!")
    filenames = input("ENTER FILE NAMES (COMMA SEPARATED): ")
    files = [name.strip() for name in filenames.split(",") if name.strip()]

    for filename in files:

        if os.path.basename(filename) != filename:
            raise InvalidFileOperationError("Enter file names only!")

        source_path = os.path.join(source_folder, filename)

        destination_path = os.path.join(destination_folder, filename)

        if not validate_file(source_path):
            print("FILE NOT FOUND:", filename)
            continue

        if os.path.exists(destination_path):
            print("FILE ALREADY EXISTS:", filename)
            continue

        confirm = input(f"MOVE {filename}? (yes/no): ").lower()

        if confirm == "yes":

            shutil.move(source_path, destination_path)

            print("MOVED:", filename)

    print("MOVE OPERATION COMPLETED!")


# 5. COPY FILES

def copy_files():

    source_folder = input("ENTER SOURCE FOLDER: ")
    destination_folder = input("ENTER DESTINATION FOLDER: ")

    if not validate_folder(source_folder):
        raise FolderNotFoundError("Source folder not found!")

    if not validate_folder(destination_folder):
        raise FolderNotFoundError("Destination folder not found!")

    filenames = input("ENTER FILE NAMES (COMMA SEPARATED): ")

    files = [name.strip() for name in filenames.split(",") if name.strip()]

    for filename in files:

        if os.path.basename(filename) != filename:
            raise InvalidFileOperationError("Enter file names only!")

        source_path = os.path.join(source_folder, filename)

        destination_path = os.path.join(destination_folder, filename)

        if not validate_file(source_path):
            print("FILE NOT FOUND:", filename)
            continue

        if os.path.exists(destination_path):
            print("FILE ALREADY EXISTS:", filename)
            continue

        confirm = input(f"COPY {filename}? (yes/no): ").lower()

        if confirm == "yes":

            shutil.copy2(source_path, destination_path)

            print("COPIED:", filename)

    print("COPY OPERATION COMPLETED!")


# 6. DELETE FILE

def delete_file():

    path = input("ENTER FILE PATH: ")

    if not validate_file(path):
        raise CustomFileNotFoundError("File does not exist!")

    confirm = input("ARE YOU SURE YOU WANT TO DELETE? (yes/no): ").lower()

    if confirm == "yes":

        os.remove(path)

        print("FILE DELETED SUCCESSFULLY!")

    else:

        print("DELETE CANCELLED!")


# 7. SEARCH FILES

def search_files():

    folder_path = input("ENTER FOLDER PATH: ")

    if not validate_folder(folder_path):
        raise FolderNotFoundError("Folder does not exist!")

    pattern = input("ENTER FILE NAME OR PATTERN (e.g. *.pdf): ")

    if not pattern.strip():
        raise InvalidFileOperationError("Search pattern cannot be empty!")

    results = glob.glob(
        os.path.join(folder_path, "**", pattern),
        recursive=True
    )

    if results:

        print("\nSEARCH RESULTS:")

        for path in results:
            print(path)

    else:

        print("NO FILES FOUND!")


# 8. SORT FILES

def sort_files():

    folder_path = input("ENTER FOLDER PATH: ")

    if not validate_folder(folder_path):
        raise FolderNotFoundError("Folder does not exist!")

    print("\n1. SORT BY SIZE")
    print("2. SORT BY MODIFICATION DATE")
    print("3. SORT BY EXTENSION")

    choice = input("ENTER YOUR CHOICE: ")

    files = [
        os.path.join(folder_path, filename)
        for filename in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, filename))
    ]

    if choice == "1":

        files.sort(key=os.path.getsize)

    elif choice == "2":

        files.sort(key=os.path.getmtime, reverse=True)

    elif choice == "3":

        files.sort(key=lambda path: os.path.splitext(path)[1].lower())

    else:

        raise InvalidFileOperationError("Invalid sorting choice!")

    print("\nSORTED FILES:")

    for path in files:

        filename = os.path.basename(path)
        size = os.path.getsize(path)
        extension = os.path.splitext(path)[1]

        modified = datetime.fromtimestamp(
            os.path.getmtime(path)
        ).strftime("%d-%m-%Y %H:%M")

        print(
            f"{filename} | Size: {size} bytes | "
            f"Extension: {extension} | Modified: {modified}"
        )
