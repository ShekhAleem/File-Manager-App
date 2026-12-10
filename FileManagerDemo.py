
from FileMenu import menu

from FileOperations import (
    organize_files,
    create_folder,
    rename_item,
    move_files,
    copy_files,
    delete_file,
    search_files,
    sort_files
)

from FileExcept import (
    CustomFileNotFoundError,
    FolderNotFoundError,
    FileAlreadyExistsError,
    InvalidFileOperationError
)


while True:

    try:

        menu()

        ch = int(input("ENTER YOUR CHOICE: "))

        match ch:

            case 1:
                organize_files()

            case 2:
                create_folder()

            case 3:
                rename_item()

            case 4:
                move_files()

            case 5:
                copy_files()

            case 6:
                delete_file()

            case 7:
                search_files()

            case 8:
                sort_files()

            case 9:
                print("\nTHANK YOU FOR USING FILE MANAGER!")
                break

            case _:
                print("\nINVALID CHOICE! TRY AGAIN.")

    except (
        CustomFileNotFoundError,
        FolderNotFoundError,
        FileAlreadyExistsError,
        InvalidFileOperationError
    ) as e:

        print("\nERROR:", e)

    except PermissionError:

        print("\nERROR: PERMISSION DENIED!")

    except OSError as e:

        print("\nSYSTEM ERROR:", e)

    except ValueError:

        print("\nPLEASE ENTER A VALID MENU NUMBER.")
