import json
# 1. Purana data load karne ke liye
def load_books():
    try:
        with open('books.json', 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    # 2. Nayi book ko file mein save karne ke liye
def add_book(title, author):
    Books = load_books()

#New Data of Book
    new_book = {
        "id": len(Books) +1,
        "title": title,
        "author": author,
        "Status": "Available"
    }

    Books.append(new_book)

    with open('books.json' , 'w') as file:
        json.dump(Books ,file,indent = 4)

    print(f"\n'{title}' successfully add ho gayi hai!")

