# 📚 Library Management System (LMS)

A modular, terminal-based application engineered in Python to manage library operations efficiently. This project demonstrates core programming fundamentals, including file handling (JSON), modular code architecture, and structured data flow.

---

## 🛠️ System Architecture & Folder Structure

The project follows a clean and separated directory layout to maintain high readability and decouple data storage from business logic:

```text
Library_Management_System/
│
├── data/
│   └── library.json      # Permanent JSON database containing book records
│
├── src/
│   ├── main.py           # Application entry point & interactive CLI menu
│   └── library.py        # Core engine handles data load/save and book operations
│
├── README.md             # Project documentation (You are here!)
└── Requirements.txt      # Dependency tracker file

✨ Features
Add New Books: Seamlessly append new titles along with author specifications to the database.

Auto-Increment ID: Dynamic, system-driven unique ID generation for every record.

State Tracking: Every book is initialized with an Available status tag.

Persistent Storage: Data is read from and saved directly into a structured JSON database format to prevent data loss upon exit.

🚀 Getting Started
Prerequisites
Make sure you have Python installed on your local machine.

1. Setup the Project
Clone the repository and navigate into the root directory:

Bash
git clone [https://github.com/vaibhavrathore87563-spec/Library_Management_System.git](https://github.com/vaibhavrathore87563-spec/Library_Management_System.git)
cd Library_Management_System
2. Running the Application
To launch the terminal interface, move into the source (src) directory and run the main entry file:

Bash
cd src
python main.py
💾 Data Schema (library.json)
The books data is maintained sequentially using the following object blueprint:

JSON
[
    {
        "id": 1,
        "title": "Python Programming",
        "author": "John Doe",
        "status": "Available"
    }
]
📈 Roadmap (Upcoming Features)
[ ] Borrow Engine: Introduce user validation to lease a book and toggle state to Borrowed.

[ ] Return Management: System logic to restore states back to Available.

[ ] Search Layer: Instantly filter book list by Title, Author, or unique Book ID.

Developed with 💻 using Python. Feel free to fork and enhance!
```
