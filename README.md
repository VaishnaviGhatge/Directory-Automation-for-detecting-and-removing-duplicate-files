# Directory Automation for Detecting and Removing Duplicate Files

A Python automation tool that scans a directory, identifies duplicate files using file hashing, and removes redundant copies while preserving one original file.

## Overview

This project automates the process of finding duplicate files in a folder. It compares files using cryptographic hashes instead of filenames, making duplicate detection accurate even when files have different names.

The program helps reduce unnecessary storage usage and demonstrates practical applications of:

- File system automation
- Hashing algorithms
- Python file handling
- Directory traversal
- Automation scripting

---

## Features

- Scan an entire directory recursively
- Detect duplicate files using SHA-256 hashing
- Preserve one original copy
- Remove duplicate files safely
- Display duplicate file information
- Reduce disk space usage

---

## Technologies Used

- Python 3
- os
- hashlib
- shutil (if used)

---

## Project Structure

```
directory-automation-for-removing-duplicate-files/
│
├── duplicate_detector.py
├── README.md

```

---

## How It Works

1. Walk through every file in the selected directory.
2. Generate a SHA-256 hash for each file.
3. Store hashes in a dictionary.
4. If another file has the same hash:
   - Keep the first file.
   - Delete the duplicate.

---

## Example Output

```
Duplicate found:
C:\Images\photo_copy.jpg

Original:
C:\Images\photo.jpg

Duplicate deleted successfully.
```


## Skills Demonstrated

- Python programming
- Automation scripting
- File management
- Hash tables (Dictionary)
- SHA-256 hashing
- Operating system modules
- Clean code organization

---

