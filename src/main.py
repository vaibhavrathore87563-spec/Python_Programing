from Library import add_book, load_books, borrow_book  # library.py se functions import kiye
def main():
 while True:
    print("n\==== LIBRARY MANAGMENT SYSTEM")
    print("1. Add a New Book")
    print("2. View All Books")
    print("3. Exit")

    choice = input("\noption select karein (1-4):")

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
        try :
            b_id = int(input("Enter the Book ID to Borrow:"))   
            borrow_book(b_id)  
        except ValueError:
            print("\n Error: Please Enter Only Number Id")  

    elif choice == '4':
        print("n\Thank you! Library system bnd ho raha ha. Bye!") 

        break
    else:
        print("\n❌ Invalid choice! 1 se 4 tak hi select karein.")          

