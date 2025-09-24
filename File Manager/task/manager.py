import os
import shutil
import re

# Set the working directory to the root of the simulated file system
os.chdir('module/root_folder')

def get_dirs_and_files(user_input):
    """
    Handles 'ls' commands: displays directory contents.
    Supports optional size and human-readable size formats.
    """
    dir_list = [d for d in os.listdir() if os.path.isdir(d)]
    file_list = [f for f in os.listdir() if os.path.isfile(f)]

    if user_input == "ls":
        for item in dir_list:
            print(item)
        for item in file_list:
            print(item)

    elif user_input == "ls -1" or user_input == "ls -l":
        for item in dir_list:
            print(item)
        for item in file_list:
            print(item, os.stat(item).st_size)

    elif user_input == "ls -1h" or user_input == "ls -lh":
        dir_list.sort()
        file_list.sort()
        for item in dir_list:
            print(item)
        for item in file_list:
            size = os.stat(item).st_size
            # Convert size to human-readable format
            if size > 1024 * 1024 * 1024:
                print(f'{item} {round(size / (1024 * 1024 * 1024), 0)}GB')
            elif size > 1024 * 1024:
                print(f'{item} {round(size / (1024 * 1024), 0)}MB')
            elif size > 1024:
                print(f'{item} {size // 1024}KB')
            elif size < 1024:
                print(f'{item} {round(size, 0)}B')

print("Input the command")

def remove(user_input):
    """
    Handles the 'rm' command. Deletes a specific file, directory, or all files by extension.
    """
    path = user_input.split()

    if len(path) == 1:
        print("Specify the file or directory")
        return

    # Mass delete by extension (e.g., .txt)
    elif len(path) == 2 and path[1].startswith("."):
        ext = path[1]
        no_file = True
        for item in os.listdir():
            if item.endswith(ext):
                os.remove(item)
                no_file = False
        if no_file:
            print(f"File extension {ext} not found in this directory")
        return  # Prevent further execution

    # Delete specific file or directory
    if path[1] not in os.listdir():
        print("No such file or directory")
        return
    elif os.path.isfile(path[1]):
        os.remove(path[1])
    elif os.path.isdir(path[1]):
        shutil.rmtree(path[1])

def move_rename(user_input):
    """
    Handles the 'mv' command. Supports:
    - Moving or renaming a single file or directory
    - Mass moving files based on extension
    """
    path = user_input.strip().split()

    if len(path) != 3:
        print("Specify the current name of the file or directory and the new location and/or name")
        return

    _, src, dst = path

    # Mass move by file extension
    if src.startswith('.') and not os.path.exists(src):
        ext = src
        files_to_move = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(ext)]

        if not files_to_move:
            print(f"File extension {ext} not found in this directory")
            return

        if not os.path.exists(dst) or not os.path.isdir(dst):
            print("No such file or directory")
            return

        for file in files_to_move:
            dst_file = os.path.join(dst, file)
            while os.path.exists(dst_file):
                print(f"{file} already exists in this directory. Replace? (y/n)")
                answer = input().strip().lower()
                if answer == 'y':
                    shutil.move(file, dst_file)
                    break
                elif answer == 'n':
                    break
                else:
                    continue
            else:
                shutil.move(file, dst_file)
        return

    # Single file/directory move or rename
    if not os.path.exists(src):
        print("No such file or directory")
        return

    # If destination is a directory, move into it
    if os.path.isdir(dst):
        dst_path = os.path.join(dst, os.path.basename(src))
    else:
        dst_path = dst  # Rename or full destination path

    if os.path.exists(dst_path):
        print("The file or directory already exists")
        return

    try:
        shutil.move(src, dst_path)
    except Exception:
        print("No such file or directory")

def make_dir(user_input):
    """
    Handles 'mkdir' command to create new directories.
    """
    path = user_input.split()
    if len(path) == 1:
        print("Specify the name of the directory to be made")
    elif path[1] in os.listdir():
        print("The directory already exists")
    else:
        os.mkdir(path[1])

def valid_name_pattern():
    """
    Returns a compiled regex pattern for valid file/directory names.
    Invalid names include '.' and '..'
    """
    return re.compile(r'^(?!\.{1,2}$)[\w\-. ]+$')

def copy_dir(user_input):
    """
    Handles the 'cp' command. Supports:
    - Copying individual files/directories
    - Mass copy of files based on extension, with overwrite prompt
    """
    path = user_input.strip().split()

    if len(path) < 3:
        print("Specify the file")
        return
    elif len(path) > 3:
        print("Specify the current name of the file or directory and the new location and/or name")
        return

    _, src, dst = path

    # Validate destination directory
    if not os.path.exists(dst) or not os.path.isdir(dst):
        print("No such file or directory")
        return

    # Mass copy by extension
    if src.startswith('.'):
        ext = src
        files_to_copy = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(ext)]

        if not files_to_copy:
            print(f"File extension {ext} not found in this directory")
            return

        for file in files_to_copy:
            dst_file = os.path.join(dst, file)
            while os.path.exists(dst_file):
                print(f"{file} already exists in this directory. Replace? (y/n)")
                answer = input().strip().lower()
                if answer == 'y':
                    shutil.copy2(file, dst_file)
                    break
                elif answer == 'n':
                    break
                else:
                    continue
            else:
                shutil.copy2(file, dst_file)
        return

    # Copy specific file or directory
    if not os.path.exists(src):
        print("No such file or directory")
        return

    if os.path.isdir(dst):
        dst = os.path.join(dst, os.path.basename(src))

    if os.path.exists(dst):
        print(f"{os.path.basename(dst)} already exists in this directory")
        return

    if os.path.isfile(src):
        shutil.copy2(src, dst)
    elif os.path.isdir(src):
        shutil.copytree(src, dst)

# === Main Command Loop === #
while True:
    user_input = input()

    if user_input == "pwd":
        # Print the current working directory
        print(os.getcwd())

    elif user_input == "cd..":
        # Navigate one directory up
        dir_list = os.getcwd().split("\\")[0:-1]
        try:
            os.chdir("\\".join(dir_list))
        except FileNotFoundError:
            print("No such folder")
        else:
            print(os.getcwd())

    elif user_input.startswith("cd "):
        # Navigate into specified directory
        dir_list = user_input.split()[1:]
        try:
            os.chdir("\\".join(dir_list))
        except FileNotFoundError:
            print("No such folder")
        else:
            print(''.join(os.getcwd().split("/")[-1:]))

    elif user_input in ("ls", "ls 1", "ls -1h", "ls -l", "ls -lh"):
        # List directory contents
        get_dirs_and_files(user_input)

    elif user_input.startswith("rm"):
        # Remove file(s) or directory
        remove(user_input)

    elif user_input.startswith("mv"):
        # Move or rename files/directories or bulk move by extension
        move_rename(user_input)

    elif user_input.startswith("mkdir"):
        # Make a new directory
        make_dir(user_input)

    elif user_input.startswith("cp"):
        # Copy file(s) or directory or bulk copy by extension
        copy_dir(user_input)

    elif user_input == "quit":
        # Exit the program
        break

    else:
        print("Invalid command")



