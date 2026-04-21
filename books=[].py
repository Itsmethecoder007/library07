books=[]
issued_books=[]
def book():
    name=input ("it is my book")
    books.append(name)
    print("{books} is added !!")

def show_books():
    if len(books)== 0:
        print("there is no books available in the library")
    else:
        print("available books")
    for book in books:
        print(book)
        
def borrow_book():
    name= input("enter the name of the book you want to borrow")
    if name in books:
        issued_books.append(name)
        books.remove(name) 
        print("{name} is issued !!")
    else:
        print(name,'book is not available')
def return_book():
    name= input("enter the book name you want to return")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print(name,"is return")
    else:
        print(f"{name} is not issued")
def library():
    while True:
        print("1 add book")
        print("2 add book")  
        print("3 add book")
        print("4 add book") 
        print("5 exit")

        choice = int(input("enter the choice"))
        if choice ==1:
            book()
        elif choice ==2:
            show_books()
        elif choice ==3:
            borrow_book()
        elif choice ==4:
            return_book()
        elif choice ==5:
            print("thankypu visit again")
        else:
            print("invalid choice")

            
library()