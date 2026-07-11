from Library import(add_book, load_books,borrow_book, return_book,search_book)  # library.py se functions import kiye
def main():
  while True:
    print("\n==== LIBRARY MANAGMENT SYSTEM")
    print("1. Add a New Book")
    print("2. View All Books")
    print("3. Borrow Book")
    print("4. Retuen Book")
    print("5. search_book")
    print("6. Exit")

    choice = input("\noption select karein (1-6):")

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
                print(f"[{book['id']}] {book['title']} by {book['author']}) ({book['status']})")

    elif choice == '3':
        try :
            b_id = int(input("Enter the Book ID to Borrow:"))   
            borrow_book(b_id)  
        except ValueError:
            print("\n Error: Please Enter Only Number Id")  

    elif choice == '4':
        try: 
            r_id = int(input("Return karne ke liye Book ID Daalein:"))
            return_book(r_id)
        except ValueError:
            print("\n Error: Please Enter Only Numbers!")

  
    elif choice == '5':
           keyword = input("Book ka Title ya Author ka naam daalein: ")
           search_book(keyword)


    elif choice == '6': 
            print("\nThank you! Library system bnd ho raha ha. Bye!")
            break
    else:
            print ("\n❌ Invalid choice! 1 se 6 tak hi select karein.")

if __name__ == "__main__":
    main()
