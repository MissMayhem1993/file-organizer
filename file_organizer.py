import os
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
    "Scripts": [".py"],
}

def organize_folder(path):
    if not os.path.isdir(path):
        print("Invalid folder path.")
        return

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        if os.path.isfile(file_path):
            moved = False
            for category, extensions in CATEGORIES.items():
                if filename.lower().endswith(tuple(extensions)):
                    category_path = os.path.join(path, category)
                    os.makedirs(category_path, exist_ok=True)
                    shutil.move(file_path, os.path.join(category_path, filename))
                    moved = True
                    break

            if not moved:
                other_path = os.path.join(path, "Other")
                os.makedirs(other_path, exist_ok=True)
                shutil.move(file_path, os.path.join(other_path, filename))

    print("Files organized successfully.")

if __name__ == "__main__":
    target = input("Enter folder path to organize: ").strip()
    organize_folder(target)

