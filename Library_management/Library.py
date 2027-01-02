class Book:
    def __init__(self, book_ID, title,author,total_copies):
        self.id=book_ID
        self.title=title
        self.author=author
        self.copies=total_copies # Total copies owned by the library
        self.avl_copies=total_copies # Copies currently available to borrow

    def display_details(self):
        print("book_ID:",self.id,"\nTitle:",self.title,"\nAuthor:",self.author,"\nNo. of Copies:",self.copies,"\nAvailable Copies:",self.avl_copies)

    def borrow_book(self):
        if self.avl_copies>0:
            self.avl_copies-=1
        else:
            return "Book Not Available."

    def return_book(self):
        if self.avl_copies>=self.copies:
            return "All Copies are Already Available"

        else:
            self.avl_copies+=1
            return "Book Returned Successfully"

class Member:
    def __init__(self,member_id,member_name):
        self.__mem_id=member_id
        self.mem_name=member_name
        self.borrowed_books=[]

    def borrow_book(self,book):
        borrowed=book.borrow_book()
        if borrowed!="Book Not Available.":
            self.borrowed_books.append(book)
            return "The Book Was Borrowed Successfully"
        
            
        else:
            return borrowed

    def return_book(self,book):
        if book in self.borrowed_books:
            returned=book.return_book()
            self.borrowed_books.remove(book)
            return returned
            
            
        else:
            return "You Never Borrowed This Book"


    
        
b1=Book(6971,"Love is in Draft","Pearl Ferrao",2)
m1=Member(101,"Naitik")
# print(m1.borrow_book(b1))
print(b1.avl_copies)
print(m1.borrowed_books)

print(m1.return_book(b1))
print(b1.avl_copies)

print(m1.borrowed_books)



