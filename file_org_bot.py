import os
import shutil

# 🔹 CHANGE THIS PATH
SOURCE_FOLDER = r"C:\Users\Ranjith_Ramanathan\Desktop\Essentials"

# 🔹 File type rules
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar", ".7z"]
}

def organize_files():
    for file_name in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, file_name)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        _, extension = os.path.splitext(file_name)
        moved = False

        for folder, extensions in FILE_TYPES.items():
            if extension.lower() in extensions:
                target_folder = os.path.join(SOURCE_FOLDER, folder)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(target_folder, file_name))
                moved = True
                break

        # Move unknown files
        if not moved:
            other_folder = os.path.join(SOURCE_FOLDER, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, file_name))

    print("✅ File organization completed successfully!")

if __name__ == "__main__":
    organize_files()
