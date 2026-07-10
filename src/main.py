from Library import add_book, load_books  # library.py se functions import kiye
while True:
    print("n\==== LIBRARY MANAGMENT SYSTEM")
    print("1. Add a New Book")
    print("2. View All Books")
    print("3. Exit")

    choice = input("\noption select karein (1-3)")

    if choice == '1':
        title = input ("Enter a Book Name:")        
        author = input ("Enter a Book Author Name:")        
        add_book(title, author)
    elif choice == '2':
        books = load_books()
        if not books:
            print("\nLibrary is empty! please add some books")
        else:
            print("\n--- Available Books ---")
            for book in books:
                print(f"[{book['id']}] {book['title']} by {book['author']}) ({book['Status']})")

    elif choice == '3':
        print("n\Thank you! Library system bnd ho raha ha. Bye!")  

    else:
        print("\n Invalid choice! 1 , 2 ya 3 mein se hi select karein.")          

