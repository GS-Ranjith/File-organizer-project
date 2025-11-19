import os
import shutil

path = input("enter the folder path you want to organize: ")

file_types={"images":[".jpg",".png",".jpeg"],
            "videos":[".mp4",".mkv",".mov"],
            "documents":[".pdf",".txt",".docx"],
            "music":[".mp3",".wav"]}

for folder in file_types.keys():
    folder_path = os.path.join(path,folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

for file in os.listdir(path):
    file_path = os.path.join(path,file)
    if os.path.isdir(file_path):
        continue
    for folder , extensions in file_types.items():
        if any(file.endswith(ext) for ext in extensions):
            shutil.move(file_path,os.path.join(path,folder,file))
            print(f"moved : {file}-->{folder}")
            break

print("\n files orgenized successfully!")
