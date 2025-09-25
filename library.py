books = {"Harry Potter" : "J.K Rowling", "The Great Gatsby" : "F. Scott Fitzgerald", "Because of Winn-Dixie" : "Kate DiCamillo", "The Magic Tree House" : "Mary Pope Osborne", "Raspberry Pi Beginner's Guide" : "Gareth Halfacree",
"Maxwell Dark" : "Brady Smith"}

#avilable_books = {"Harry Potter" : "J.K Rowling", "The Great Gatsby" : "F. Scott Fitzgerald", "Because of Winn-Dixie" : "Kate DiCamillo", "The Magic Tree House" : "Mary Pope Osborne", "Raspberry Pi Beginner's Guide" : "Gareth Halfacree",
#"Maxwell Dark" : "Brady Smith"}

while True:

    #Menu
    print()
    print("Welcome To the Virtual Library System")
    print("1. View All Books")
    print("2. Return Books")
    print("3. Borrow Books")

    print()
    print("Admin Panel")
    print("4. Update Books")
    print("5. Add New Books")
    print("6. Remove Books")
    print()
    print("7.Exit")
    print()
    choice = int(input("Enter number from options:"))


    #Option 1
    if choice == 1:
        print(books.items())

    #Option 2
    elif choice == 2:
        print(books.items())
        print()
        book_name = input("Enter Book Name:")
        author  = input("Enter Author Name:")
    
        books[book_name] = author
        books[book_name] = author
        print()
        print("Book Returned")
        

    #Option 3
    elif choice == 3:
        print(books.items())
        print()
        book_name = input("Enter Book Name:")

        if book_name in books:
            del(books[book_name])
            print()
            print("Successfully Borrowed Book")
        else:
            print()
            print("Book Unavailable")


    #Option 4
    elif choice == 4:
        print(books.items)
        print()
        book_name = input("Enter Book Name to Update:")
        if book_name in books:
            new_author = input("Enter New Author Name:")
            books[book_name] = new_author
            if book_name in books:
                books[book_name] = new_author
            print("Book Updated")
        else:
            print("Book Not Found")

    #Option 5
    elif choice == 5:
        book_name = input("Enter New Book Name:")
        author = input("Enter Author Name:")
        if book_name not in books:
            books[book_name] = author
            books[book_name] = author
            print("Book Added")
        else:
            print("Book Already Exists")

    #Option 6
    elif choice == 6:
        print(books.items())
        print()
        book_name = input("Enter Book Name to Remove:")
        if book_name in books:
            del book_name
            print("Book Removed")
        else:
            print("Invalid Book Name")
        
    #Option 7
    elif choice == 7:
        print("Thank you for using or library")
        break
