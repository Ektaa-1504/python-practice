"""
==================== FILE TYPES IN PYTHON ====================

1. TEXT FILE (.txt)
- Plain text data store karne ke liye
Example:
    Hello
    This is a text file

Use:
- Logs, simple notes

--------------------------------------------------------------------------

2. CSV FILE (.csv)  [MOST IMPORTANT]
- Comma-Separated Values (tabular data)

Example:
    name,age,marks
    Ekta,20,90
    Aman,21,85

Python Example:
    import pandas as pd
    df = pd.read_csv("data.csv")

Use:
- Datasets for Machine Learning
- Excel-like structured data

--------------------------------------------------------------------------

3. JSON FILE (.json)
- Key-value pair format (nested data support)

Example:
    {
        "name": "Ekta",
        "age": 20
    }

Python Example:
    import json
    with open("data.json") as f:
        data = json.load(f)

Use:
- API responses
- Config files
- Structured data

--------------------------------------------------------------------------

4. EXCEL FILE (.xlsx)
- Spreadsheet format

Python Example:
    import pandas as pd
    df = pd.read_excel("data.xlsx")

Use:
- Business datasets
- Large structured data

--------------------------------------------------------------------------

5. PICKLE FILE (.pkl)  [IMPORTANT]
- Python objects (models) store karne ke liye

Python Example:
    import pickle
    pickle.dump(model, open("model.pkl", "wb"))
    model = pickle.load(open("model.pkl", "rb"))

Use:
- Save & load trained ML models

--------------------------------------------------------------------------

6. NUMPY FILE (.npy / .npz)
- Arrays store karne ke liye (fast access)

Python Example:
    import numpy as np
    np.save("data.npy", arr)
    arr = np.load("data.npy")

Use:
- ML data storage (numerical arrays)

--------------------------------------------------------------------------

7. IMAGE FILES (.jpg, .png)
Use:
- Computer Vision (image classification, detection)

--------------------------------------------------------------------------

8. AUDIO FILES (.mp3, .wav)
Use:
- Speech recognition
- Voice-based AI

--------------------------------------------------------------------------

9. PARQUET FILE (.parquet)  [ADVANCED]
- Column-based storage (fast + compressed)

Use:
- Big data processing
- Faster than CSV

--------------------------------------------------------------------------

SUMMARY (MOST IMPORTANT FOR AI/ML):
- CSV → datasets
- JSON → structured/API data
- PKL → model saving
- NPY → numerical arrays
- Images → computer vision

==========================================================================

"""

"""
==================== FILE MODES IN PYTHON (+ SEEK) ====================

👉 FILE POINTER:
- A file pointer indicates the current position in the file
- After read() or write(), the pointer moves automatically

Functions:
    f.tell()   → returns current position of pointer
    f.seek(n)  → moves pointer to position n

---------------------------------------------------------------------

1. "r"  (READ MODE)
- Used to read a file
- File must exist
- Pointer starts at beginning (0)

Example:
    f = open("file.txt", "r")
    print(f.tell())   # 0
    data = f.read()
    print(f.tell())   # end
    f.seek(0)         # move back to start

---------------------------------------------------------------------

2. "w"  (WRITE MODE)
- Used to write into a file
- Overwrites existing data
- Creates file if it doesn't exist
- Pointer starts at beginning

Example:
    f = open("file.txt", "w")
    f.write("Hello")
    print(f.tell())   # 5
    f.seek(0)
    f.write("Hi")     # overwrite from beginning

---------------------------------------------------------------------

3. "a"  (APPEND MODE)
- Adds data at the end of the file
- Existing data is not deleted
- Pointer is at the end

Example:
    f = open("file.txt", "a")
    print(f.tell())   # end position
    f.write("New Data")
    # for reading, reopen or use a+

---------------------------------------------------------------------

4. "x"  (CREATE MODE)
- Creates a new file
- Throws error if file already exists
- Pointer starts at beginning

Example:
    f = open("file.txt", "x")

---------------------------------------------------------------------

5. "r+"  (READ + WRITE)
- Allows both reading and writing
- File must exist
- Pointer starts at beginning

Example:
    f = open("file.txt", "r+")
    print(f.read())
    f.seek(0)
    f.write("Hi")     # overwrite from start

---------------------------------------------------------------------

6. "w+"  (WRITE + READ)
- Allows both writing and reading
- Overwrites existing file
- Pointer starts at beginning

Example:
    f = open("file.txt", "w+")
    f.write("Hello")
    f.seek(0)
    print(f.read())

---------------------------------------------------------------------

7. "a+"  (APPEND + READ)
- Allows both appending and reading
- Pointer starts at end

Example:
    f = open("file.txt", "a+")
    f.write("Hello")
    f.seek(0)         # required before reading
    print(f.read())

---------------------------------------------------------------------

8. "t"  (TEXT MODE) [DEFAULT]
- Used for normal text files

Example:
    f = open("file.txt", "rt")

---------------------------------------------------------------------

9. "b"  (BINARY MODE)
- Used for binary files (images, audio, etc.)

Example:
    f = open("image.jpg", "rb")

---------------------------------------------------------------------

COMMON COMBINATIONS:
- "rb"  → read binary
- "wb"  → write binary
- "ab"  → append binary

---------------------------------------------------------------------

IMPORTANT POINTS:
- "w" → deletes old data (overwrite) ⚠️
- "a" → adds data at end
- "r" → file must exist
- "x" → file must NOT exist
- After read(), pointer moves to end
- Use seek(0) to reset pointer 🔥

---------------------------------------------------------------------

BEST PRACTICE:
    with open("file.txt", "r") as f:
        data = f.read()

        
“Both write and append modes do not require the file to exist;
they create the file if it does not exist, but write mode overwrites while append mode adds data to the end.”
=====================================================================
"""

from random import sample
import os 
#os module is used to interact with the operating system, it provides functions to work with files and directories, it allows us to perform operations like creating, deleting, renaming, moving files and directories, it also provides functions to get the current working directory, list the files in a directory, etc.

f = open("demo.txt", "r")
#content = f.read()
#print(content)
print("end of content")
lineWiseContent = f.readlines()
print(lineWiseContent)
f.close()

'''f.read()        # full content
f.readline()    # one line
f.readlines()   # list of lines '''

#append mode
f = open("sample.txt", "a")
f.write("This is a new line.\n")
f.close()

#write mode (overwrite)
f = open("sample.txt", "w+")
f.write("This is the first line.\n")
f.write("This is the second line.\n")
f.seek(0)  # move cursor to the beginning of the file
print(f.read()) 
f.close()   

#os.remove("sample.txt") # this is used to delete a file from the directory