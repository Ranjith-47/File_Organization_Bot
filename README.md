File Organization Bot

A Python-based automation tool that automatically organizes files in a folder by sorting them into categorized subfolders based on file type or extension. This helps keep directories clean, structured, and easy to navigate.

Features

- Automatically scans a selected folder
- Sorts files by type (Images, Documents, Videos, etc.)
- Creates folders if they do not exist
- Reduces manual file management effort
- Simple and fast execution

Technologies Used

- Python
- OS module
- File handling

How to Run

1. Make sure Python is installed on your system
2. Download or clone this repository
3. Place the script in the folder you want to organize
4. Run the script: python file_organizer.py

Example Output Structure

Before:

Downloads/
├── photo.jpg
├── resume.pdf
├── video.mp4
├── notes.txt

After:

Downloads/
├── Images/
│ └── photo.jpg
├── Documents/
│ ├── resume.pdf
│ └── notes.txt
└── Videos/
└── video.mp4

Future Improvements

- GUI interface
- Custom sorting rules
- Real-time folder monitoring
- Duplicate file detection

Author

Developed as a simple automation project using Python.
