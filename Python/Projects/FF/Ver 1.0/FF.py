import os
from collections import defaultdict
import easygui

def find_duplicate_files(starting_directory):
    file_dict = defaultdict(list)

    for root, dirs, files in os.walk(starting_directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path)
            file_dict[(file, file_size)].append(file_path)

    return {file_info: file_paths for file_info, file_paths in file_dict.items() if len(file_paths) > 1}

def delete_file(file_path):
    if os.path.exists(file_path):
        os.remove(file_path)
        easygui.msgbox(f"{file_path} has been deleted.")
        return True
    else:
        easygui.msgbox(f"Error: {file_path} does not exist.")
        return False

def rename_file(file_path, file_paths):
    if os.path.exists(file_path):
        base_name, ext = os.path.splitext(file_path)
        new_name = f"{base_name}_{len(file_paths)}{ext}"
        os.rename(file_path, new_name)
        easygui.msgbox(f"{file_path} has been renamed to {new_name}.")
        return True
    else:
        easygui.msgbox(f"Error: {file_path} does not exist.")
        return False

def open_directory(file_path):
    directory = os.path.dirname(file_path)
    os.startfile(directory)

def rescan_directory(starting_directory):
    return find_duplicate_files(starting_directory)

def delete_or_rename_files(duplicate_files):
    if not duplicate_files:
        easygui.msgbox("No more duplicate files found.")
        return

    while True:
        for file_info, file_paths in duplicate_files.items():
            msg = f"Duplicate files '{file_info[0]}' with size {file_info[1]} bytes found in the following directories:\n"
            choices = ["Skip"]
            for file_path in file_paths:
                choices.append(file_path)
            choice = easygui.choicebox(msg, "Choose a file to delete or rename", choices=choices, width=800, height=600)
            
            if choice and choice != "Skip":
                action = easygui.buttonbox("Choose an action to perform on the file:", "Action", choices=["Delete", "Rename", "Open Directory", "Skip"])
                if action == "Delete":
                    if delete_file(choice):
                        return True
                elif action == "Rename":
                    if rename_file(choice, file_paths):
                        return True
                elif action == "Open Directory":
                    open_directory(choice)
        else:
            return False

def main():
    while True:
        starting_directory = os.getcwd()  # Start searching from the directory where the script is run
        duplicate_files = find_duplicate_files(starting_directory)

        output_filename = "duplicate_files_output.txt"
        with open(output_filename, "w") as output_file:
            if duplicate_files:
                for file_info, file_paths in duplicate_files.items():
                    output_file.write(f"Duplicate files '{file_info[0]}' with size {file_info[1]} bytes found in the following directories:\n")
                    for file_path in file_paths:
                        output_file.write(file_path + "\n")
                    if delete_or_rename_files(duplicate_files):
                        duplicate_files = rescan_directory(starting_directory)
                        break
            else:
                output_file.write("No duplicate files found.\n")

        easygui.msgbox(f"Output written to {output_filename}", width=800, height=200)

        choice = easygui.buttonbox("Do you want to search for duplicate files again or quit?", "Continue", choices=["Search Again", "Quit"], width=800, height=200)
        if choice == "Quit":
            break

if __name__ == "__main__":
    main()
