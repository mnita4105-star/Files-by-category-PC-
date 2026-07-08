import os
import shutil

# Define the folder you want to clean
# Replace this with the path to your 'Downloads' folder
folder_path = "C:/Users/YourName/Downloads" 

# Define where files should go
extensions = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".zip": "Archives",
    ".exe": "Installers"
}

def organize_files():
    
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        
        if os.path.isfile(file_path):
            file_ext = os.path.splitext(filename)[1].lower()
            
            if file_ext in extensions:
                
                target_folder = os.path.join(folder_path, extensions[file_ext])
                os.makedirs(target_folder, exist_ok=True)
                
                
                shutil.move(file_path, os.path.join(target_folder, filename))
                print(f"Moved: {filename} -> {extensions[file_ext]}")

if __name__ == "__main__":
    organize_files()
    print("Done! Your folder is now clean.")
