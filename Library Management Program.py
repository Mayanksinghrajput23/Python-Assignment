# Library Management Program

class Book:
    def _init_(self, title, author, isbn, status='Available'):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status
        
    #1. Display Book Details
        def display_details(self):
            print("\n--- Book Details ---")
            print(f"Title       : {self.title}")
            print(f"Author      : {self.author}")
            print(f"ISBN        : {self.isbn}")
            print(f"Status      : {self.status}")
            print("---------------------\n")
            
    #2. Issue a Book
        def issue_book(self):
            if self.status == "Issued":
                print("This Book is Already Issued")
            else:
                self.status = "Issued"
                print("Book Issued Successfully!")
                
    #2. Return a Book
        def return_book(self):
            if self.status == "Available":
                print("This Book is Already Available")
            else:
                print("Book Returned Successfully!")
                
    #3. Save Book Details To a File
        def save_to_file(self):
            try:
                with open("library.txt", "a") as file:
                    file.write(f"{self.title},{self.author},{self.isbn},{self.status}\n")
                print("Book Details Saved to library.txt")
            except Exception as e:
                print("Error writing to file:", e)
            
#Main Menu Driven Program
def main():
    books = []
    
    while True:
        print("\n===== Library Menu =====")
        print("1. Add a New Book")
        print("2. Display All Books")
        print("3. Issue a Book")
        print("4. Return a Book")
        print("5. Save All Books to File")
        print("6. Exit")
        
        try:
            choice = int(input("Enter your choice: "))
        except:
            print("Invalid input! Please Enter a Number.")
            continue
        
        # --- Menu Options ---
        if choice == 1:
            # Add a New Book
            try:
                title = input("Enter a Book Title: ")
                author = input("Enter Author Name: ")
                isbn = input("Enter ISBN: ")
                book = Book(title, author, isbn)
                books.append(book)
                print("Book Added Successfully!")
            except Exception as e:
                print("Error Adding Book:", e)
                
        elif choice == 2:
            #Display All Books
            if not books:
                print("No Books Available!")
            else:
                for b in books:
                    b.display_details()
                    
        elif choice == 3:
            #Issue a Book
            isbn = input("Enter ISBN of Book to Issue: ")
            found = False
            for b in books:
                if b.isbn == isbn:
                    b.issue_book()
                    found = True
            if not found:
                print("Book Not Found!")
                
        elif choice == 4:
            #Return a Book
            isbn = input("Enter ISBN of Book to Return: ")
            found = False
            for b in books:
                if b.isbn == isbn:
                    b.return_book()
                    found = True
            if not found:
                print("Book Not Found!")
                
        elif choice == 5:
            #Save All Books to Text File
            try:
                with open("library.txt", "w") as file:
                    for b in books:
                        file.write(f"{b.title},{b.author},{b.isbn},{b.status}\n")
                print("All Books Saved to library.txt")
            except Exception as e:
                print("Error Saving File:", e)
                
        elif choice == 6:
            print("Exiting Program.... Goodbye!")
            break
        
        else:
            print("Invalid Choice! Please Try Again")
            

#Run the Program
if __name__ == "__main__":
    main()           