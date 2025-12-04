import os
import shutil

FOLDER_PATH = r"C:\Users\Mansi\OneDrive\Pictures\Saved Pictures"

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xls", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Scripts": [".py", ".js", ".java", ".c"],
}

def create_folder(folder_name):
    folder_path = os.path.join(FOLDER_PATH, folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    return folder_path

def move_file(file_path, target_folder):
    file_name = os.path.basename(file_path)
    new_path = os.path.join(target_folder, file_name)
    if os.path.exists(new_path):
        name, ext = os.path.splitext(file_name)
        new_name = f"{name}_copy{ext}"
        new_path = os.path.join(target_folder, new_name)
    shutil.move(file_path, new_path)

def organize_folder():
    for file in os.listdir(FOLDER_PATH):
        file_path = os.path.join(FOLDER_PATH, file)
        if os.path.isdir(file_path):
            continue
        _, ext = os.path.splitext(file)
        moved = False
        for folder_name, extensions in FILE_TYPES.items():
            if ext.lower() in extensions:
                target_folder = create_folder(folder_name)
                move_file(file_path, target_folder)
                print(f"Moved: {file} → {folder_name}")
                moved = True
                break
        if not moved:
            others_folder = create_folder("Others")
            move_file(file_path, others_folder)
            print(f"Moved: {file} → Others")

if __name__ == "__main__":
    organize_folder()
    print("\n🎉 Folder organized successfully!")
