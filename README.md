# File Organizer Script

A Python command-line tool that automatically organizes files in a directory into subfolders based on file type.
Built as a practical learning project to improve workflow efficiency and reinforce core Python concepts.

---

## Demo

![File organizer demo](assets/project2_demo.png)


## What This Project Does

* Scans a target folder
* Detects file types by extension
* Creates folders (if they don’t already exist)
* Moves files into categorized subfolders automatically

Example categories:

* Images
* Documents
* Audio
* Video
* Archives
* Other

This helps keep messy folders clean with minimal effort.

---

## Technologies Used

* Python 3
* Standard Library (`os`, `shutil`, `pathlib`)
* Command Line Interface (CLI)

---

## How to Run It

1. Navigate to the project directory:

   ```bash
   cd file_organizer
   ```

2. Run the script:

   ```bash
   python3 file_organizer.py
   ```

3. Follow the prompts (if applicable) or ensure files exist in the target folder

⚠️ **Important:**
Do **not** organize system folders (Desktop, Documents, etc.) while testing.
Use a test folder with sample files.

---

## Example Result

Before:

```
test_folder/
├── photo.jpg
├── resume.pdf
├── song.mp3
```

After:

```
test_folder/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── resume.pdf
├── Audio/
│   └── song.mp3
```

---

## What I Learned

* How to work with the filesystem safely
* How to detect and handle file extensions
* How to create directories dynamically
* How to move files programmatically
* How to build practical automation tools

---

## Future Improvements

* Add a dry-run mode (preview changes)
* Allow custom folder categories
* Add command-line flags
* Add logging and error reporting
* Package as a reusable CLI tool

---

## Author

Catherine McGraw
Freelancer • Builder • Problem Solver
# file-organizer
