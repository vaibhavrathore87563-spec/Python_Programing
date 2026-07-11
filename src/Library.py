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

# Book Borrow karne ke liye
def borrow_book(book_id):
    books = load_books()
    found = False

    for book in books:
        if book['id'] == book_id:
            found = True

            if book['Status']== "Available":
                book['Status'] = "Borrowed"
                print(f"\n Sucess: '{book['title']}' aapko issue kar di gayi hai!")
        else:
                print(f"\n Error: yeh book pehle se hi kisi ni borrow ki hui hai.")
                break
    if not found:
                print("f\n Error ID {book_id} ki koi book Library me available nahi hai. ")

    with open('books.json', 'w') as file:
          json.dump(books, file, indent=4)

 # 5. Book Return karne ke liye
def return_book(book_id):
    books = load_books()
    found = False
    
    for book in books:
        if book['id'] == book_id:
            found = True

            if book['Status'] == "Borrowed":
                book['Status'] = "Available"
                print(f"\n✅ Success: '{book['title']}' wapas jama ho gayi hai!")
        else:
                print(f"\n❌ Error: Yeh book pehle se hi library mein hai.")
                break
            
    if not found:
        print(f"\n❌ Error: ID {book_id} ki koi book nahi mili.")
        
    with open('books.json', 'w') as file:
        json.dump(books, file, indent=4)


# Book Search karne ke liye.
def search_book(keyword):
    books = load_books()
    results = []

# Case-insensitive search karne ke liye .lower() ka use karenge
# Taaki agar user 'PYTHON' ya 'python' likhe, dono match ho jayein
    keyword = keyword.lower()

    for book in books:
      if keyword in book['title'].lower() or keyword in book['author'].lower():
           results.append(book)

    if not results:
          print(f"\n '{keyword}' No book was found by this name.")
    else:
      print(f"\n---Search Result ({len(results)} found) ---")
     #  Sahi aur Bulletproof code (Purani line 90 ko isse badal do):
    for book in results:
            book_status = book.get('status') or book.get('Status') or 'Available'
            print(f"[{book['id']}] {book['title']} by {book['author']} ({book_status})")