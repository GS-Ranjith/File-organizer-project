🗂️ File Organizer (Python)

A Python script that automatically organizes files in a folder based on their file extensions.
It helps you keep your folders clean by sorting documents, images, videos, audio files, and others into separate subfolders.

This project is beginner-friendly and teaches you:

* File handling

* Working with the os and shutil modules

* Automation using Python scripts

* Handling directories and files safely

📌 Features

Automatically detects file extensions

Creates folders only when needed

Prevents overwriting files with same names

Supports all file types

Helps keep your computer organized

Works on Windows, macOS, and Linux

💻 Code Overview

os.listdir() → Reads all files

os.path.splitext() → Gets the extension

shutil.move() → Moves files safely

Condition checks → Categorizes files

Creates directories only if they don’t exist
