import os
import shutil

def get_unique_name(path):
    base, extension = os.path.splitext(path)
    counter = 1

    while os.path.exists(path):
        path = (f""
                f"{base}_{counter}{extension}")
        counter += 1

    return path

folder = input("Enter the folder path: ")

confirm = input("Organize files now? (y/n): ").lower()

if confirm != "y":
    print("Operation cancelled.")
    exit()

categories = {
    ".pdf": "Documents",
    ".odt": "Documents",
    ".odp": "Presentations",
    ".odg": "Drawings",
    ".ods": "Spreadsheets",
    ".accdb": "Databases"
}

files = os.listdir(folder)

for file in files:
    full_path = os.path.join(folder, file)

    if os.path.isfile(full_path):
        name, extension = os.path.splitext(file)
        extension = extension.lower()

        if extension in categories:
            destination_folder = categories[extension]
        else:
            destination_folder = "Others"

        destination_path = os.path.join(folder, destination_folder)

        #criar pasta se não existir
        if not os.path.exists(destination_path):
            os.makedirs(destination_path)

        #caminho final do arquivo
        new_path = os.path.join(destination_path, file)
        new_path = get_unique_name(new_path)

        # mover arquivo
        shutil.move (full_path, new_path)

        print(f"Moved: {file} -> {destination_folder}")