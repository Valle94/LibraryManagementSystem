import pyodbc

#region QUERIES
#SQL Queries for use in functions

#region Required Queries
# 1. Retrieve all books borrowed by a specific member.
BORROWED_BY_MEMBER = """
    SELECT Book.BookID, Title, MemFName + ' ' + MemLName AS 'Member_Name'
    FROM Book
    JOIN Borrowing
        ON Book.BookID = Borrowing.BookID
    JOIN Member
        ON Borrowing.MemberID = Member.MemberID
    WHERE
        Member.MemberID = ?
"""

# 2. List overdue books.
OVERDUE_BOOKS = """
    SELECT *
    FROM Borrowing
    JOIN Book
        ON Borrowing.BookID = Book.BookID
    WHERE
        DueDate < GETDATE() AND
        ReturnDate IS NULL
"""

# 3. Update book information.
UPDATE_BOOK = """
    UPDATE Book
    SET AuthID = ?
    WHERE BookID = ?
"""

# 4. Delete a member record.
DELETE_MEMBER = """
    DELETE FROM Member
    WHERE MemberID = ?
"""

# 5. Retrieve all reservations for a specific book.
BOOK_RESERVATIONS = """
    SELECT Title, MemFName + ' ' + MemLName AS 'Member_Name', ResDate
    FROM Reservation
    JOIN Book
        ON Book.BookID = Reservation.ReservationID
    JOIN Member
        ON Member.MemberID = Reservation.MemberID
    WHERE Book.BookID = ?
"""

# 6. Retrieve all books in a specific category.
BOOKS_IN_CATEGORY = """
    SELECT CategoryName, Title, Name AS Author, PubYear, ISBN
    FROM Book
    JOIN BookCategory
        ON Book.BookID = BookCategory.BookID
    JOIN Category
        ON Category.CategoryID = BookCategory.CategoryID
    JOIN Author
        ON Book.AuthID = Author.AuthorID
    WHERE BookCategory.CategoryID = ?
"""

# 7. List all reviews for a specific book.
REVIEWS_FOR_BOOK = """
    SELECT Title, MemFName AS Name, Rating, Comment, ReviewDate
    FROM Review
    JOIN Member
        ON Member.MemberID = Review.MemberID
    JOIN Book
        ON Book.BookID = Review.BookID
    WHERE Book.BookID = ?
"""

# 8. Find the total number of books borrowed by each member.
TOTAL_BORROWED = """
    SELECT
        MemFName + ' ' + MemLName AS 'Member_Name',
        COUNT(Borrowing.BookID) AS 'Books_Borrowed'
    FROM Member
    LEFT JOIN Borrowing ON Member.MemberID = Borrowing.MemberID
    GROUP BY Member.MemberID, MemFName, MemLName
"""

# 9. Identify the most borrowed book in the library.
MOST_BORROWED = """
    SELECT Book.Title, COUNT(*) AS 'Times_Borrowed'
    FROM Book
    JOIN Borrowing ON Book.BookID = Borrowing.BookID
    GROUP BY Book.Title
    HAVING COUNT(*) = (
        SELECT MAX(UsageCount)
        FROM (
            SELECT COUNT(*) AS UsageCount
            FROM Borrowing
            GROUP BY BookID
        ) AS SubCounts
    )
"""

# 10. Find members who have never borrowed a book.
NEVER_BORROWED = """
    SELECT
        MemFName + ' ' + MemLName AS 'Member_Name'
    FROM Member
    LEFT JOIN Borrowing ON Member.MemberID = Borrowing.MemberID
    GROUP BY Member.MemberID, MemFName, MemLName
    HAVING COUNT(Borrowing.BookID) = 0
"""

# 11. Find the top-rated book based on reviews.
TOP_RATED_BOOKS = """
    SELECT TOP 1 WITH TIES
        Title,
        ROUND(AVG(CAST(Rating AS FLOAT)), 2) AS AvgRating,
        COUNT(*) AS ReviewCount
    FROM Review
    JOIN Book
        ON Review.BookID = Book.BookID
    GROUP BY Book.BookID, Title
    ORDER BY AvgRating DESC
"""

# 12. List members who have reserved more than two books in the last month.
RECENT_RESERVATIONS = """
    SELECT MemFName + ' ' + MemLName AS 'Member_Name', COUNT(*) AS 'Reservations'
    FROM Member
    JOIN Reservation
        ON Member.MemberID = Reservation.MemberID
    WHERE ResDate >= DATEADD(month, -1, GETDATE())
    GROUP BY Member.MemberID, MemFName, MemLName
    HAVING COUNT(*) > 2
"""
#endregion Required Queries

#region Other Queries
# These

ALL_MEMBERS = """
    SELECT MemberID, 
           MemFName + ' ' + MemLName AS 'MemberName'
    FROM Member
"""

ALL_BOOKS = """
    SELECT BookID, Title, Name AS Author
    FROM Book
    JOIN Author
        ON Book.AuthID = Author.AuthorID
"""

ALL_AUTHORS = """
    SELECT AuthorID, Name
    FROM AUTHOR
"""

ALL_CATEGORIES = """
    SELECT *
    FROM CATEGORY
"""
#endregion Other Queries

#endregion

def main():
    connectToServer()
    print("\nCITA 345 Library Management System")
    print("Enter the number that corresponds to your selection.")
    menu()

#region Functions

# Connection protocols and cursor creation
def connectToServer():
    global conn     # Set conn and cursor to global so they can be
    global cursor   # accessed outside of this function. 

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=345LMS;"
        "Trusted_Connection=yes;"
    )
    cursor = conn.cursor()

def menu():
    while True:     # Menu loop that runs at start and after each query. 
        print("\n   MAIN MENU\n"
            "1. Retrieve all books borrowed by a specific member\n"
            "2. List overdue books\n"
            "3. Update book information\n"
            "4. Delete a member record\n"
            "5. Retrieve all reservations for a specific book\n"
            "6. Retrieve all books in a specific category\n"
            "7. List all reviews for a specific book\n"
            "8. Find the total number of books borrowed by each member\n"
            "9. Identify the most borrowed book in the library\n"
            "10. Find members who have never borrowed a book\n"
            "11. Find the top-rated book based on reviews\n"
            "12. List members who have reserved more than two books in the last month\n"
            "13. Close Program\n")
        num = int(input("Pick an Option: "))

        # Python match case for option selection
        match num:
            case 1: borrowed_by_member()
            case 2: overdue_books()
            case 3: update_book()
            case 4: delete_member()
            case 5: book_reservations()
            case 6: books_in_category()
            case 7: book_reviews()
            case 8: num_borrowed()
            case 9: most_borrowed()
            case 10: inactive_members()
            case 11: top_rated_books()
            case 12: recent_reservations()
            case 13: endProgram()
            case _: print("\n**INVALID INPUT**") # _ is used to represent the default case

#region Menu Functions
# All of these functions follow roughly the same format:
# If the query requires input, it first shows the options
# in a table and prompts the user to make a selection. 
# It then runs the query (with arguments if required).
# Finally, it prints a new table with the results. 

# This function shows all books borrowed by a specific member.
def borrowed_by_member():
    id = member_select()
    try: 
        cursor.execute(BORROWED_BY_MEMBER, id)
        results = cursor.fetchall()
        print(f"\nBOOKS BORROWED BY {results[0][2]}:")
        print("-" * 49)
        print(f"| {cursor.description[0][0]:^6} | {cursor.description[1][0]:^36} |")
        print("-" * 49)
        for book in results:
            print(f"| {book.BookID:^6} | {book.Title:^36} |")
        print("-" * 49)
    except:
        print(f"\nMember #{id} has borrowed zero books.")
    
# This function shows all currently overdue books. 
def overdue_books():
    cursor.execute(OVERDUE_BOOKS)
    overdueBooks = cursor.fetchall()
    try:
        print(f"\n{'OVERDUE BOOKS':^64}")
        print("-" * 66)
        print(f"| {cursor.description[2][0]:^8} | {cursor.description[1][0]:^6} |"
            f" {'Title':^29} | {cursor.description[4][0]:^10} |")
        print("-" * 66)
        for book in overdueBooks:
            print(f"| {book.MemberID:<8} | {book.BookID:<6} | "
                f"{book.Title:^29} | {str(book.DueDate):^10} |")
        print("-" * 66)
    except: 
        print("\nThere are no overdue books!")

# This function allows the user to change the author 
# of one book in the system to the author of another. 
def update_book():
    book = book_select()
    author = author_select()
    try:
        cursor.execute(UPDATE_BOOK, author, book)
        print("\n***Book Author Updated***")
        # conn.commit()
        book_view()
    except: 
        conn.rollback()
        print("\nAn error occured, try again.")

# This function allows the user to choose a member by ID
# and delete them. 
def delete_member():
    id = member_select()
    confirm = input(f"\nAre you sure (y/n)? ")
    if confirm == 'y':
        try:
            cursor.execute(DELETE_MEMBER, id)
            print(f"***MEMBER #{id} DELETED***")
            member_view()
            # cursor.commit()
        except:
            print("\nAn error occured, try again.")
    else:
        return
            
# This function shows all reservations for a specific book.
def book_reservations():
    id = book_select()
    try:
        cursor.execute(BOOK_RESERVATIONS, id)
        reservations = cursor.fetchall()
        print("\nRESERVATIONS FOR: " + f"{reservations[0].Title}")
        print("-" * 41)
        print(f"| {cursor.description[1][0]:^24} | {cursor.description[2][0]:^10} |")
        print("-" * 41)
        for reservation in reservations:
            print(f"| {reservation.Member_Name:^24} | {reservation.ResDate} |")
        print("-" * 41)
    except:
        print(f"\nThere are no reservations for BookID #{id}.")

# This function shows all books that are in a chosen category. 
def books_in_category():
    id = category_select()
    cursor.execute(BOOKS_IN_CATEGORY, id)
    books = cursor.fetchall()
    try:
        print("\nBOOKS IN CATEGORY: " + f"{books[0].CategoryName}")
        print("-" * 91)
        print(f"| {cursor.description[1][0]:^36} | {cursor.description[2][0]:^22} "
            f"| {cursor.description[3][0]:^7} | {cursor.description[4][0]:^13} |")
        print("-" * 91)
        for book in books:
            print(f"| {book.Title:^36} | {book.Author:^22} | {book.PubYear:^7} | {book.ISBN:^13} |")
        print("-" * 91)
    except:
        print("\nAn error occured, try again.")

# This functions shows all reviews for a chosen book. 
def book_reviews():
    id = book_select()
    cursor.execute(REVIEWS_FOR_BOOK, id)
    reviews = cursor.fetchall()
    try:
        print("\nREVIEWS FOR: " + f"{reviews[0].Title}")
        print("-" * 33)
        print(f"| {cursor.description[1][0]:^10} | {cursor.description[2][0]:^6} "
                f"| {cursor.description[3][0]:^} |")
        print("-" * 33)
        for review in reviews:
            print(f"| {review.Name:^10} | {review.Rating:^6} | {review.Comment:<}")
        print("-" * 33)
    except:
        print("\nAn error as occured, try again.")

# This function shows the total number of times each
# member has borrowed a book. 
def num_borrowed():
    cursor.execute(TOTAL_BORROWED)
    rows = cursor.fetchall()
    try:
        print(f"\n{'TOTAL BOOKS BORROWED':^37}")
        print("-" * 37)
        print(f"| {cursor.description[0][0]:^16} | {cursor.description[1][0]} |")
        print("-" * 37)
        for row in rows:
            print(f"| {row.Member_Name:16} | {row.Books_Borrowed:<14} |")
        print("-" * 37)
    except:
        print("\nAn error as occured, try again.")

# This function shows the most borrowed book or books.
def most_borrowed():
    cursor.execute(MOST_BORROWED)
    books = cursor.fetchall()
    try:
        print(f"\n{'MOST BORROWED BOOK(S)':^57}")
        print("-" * 57)
        print(f"| {cursor.description[0][0]:^36} | {cursor.description[1][0]:^14} |")
        print("-" * 57)
        for book in books:
            print(f"| {book.Title:^36} | {book.Times_Borrowed:^14} |")
        print("-" * 57)
    except:
        print("\nAn error as occured, try again.")

# This function shows all members who have never borrowed a book.
def inactive_members():
    cursor.execute(NEVER_BORROWED)
    members = cursor.fetchall()
    try:
        print(f"\n{'INACTIVE MEMBERS':^20}")
        print("-" * 20)
        print(f"| {cursor.description[0][0]:^16} |")
        print("-" * 20)
        for member in members:
            print(f"| {member.Member_Name:^16} |")
        print("-" * 20)
    except:
        print("\nAn error as occured, try again.")

# This function shows the top rated book or books. 
def top_rated_books():
    cursor.execute(TOP_RATED_BOOKS)
    books = cursor.fetchall()
    try:
        print(f"\n{'TOP RATED BOOK(S)':^66}")
        print("-" * 66)
        print(f"| {cursor.description[0][0]:^36} | {cursor.description[1][0]:^9} "
                f"| {cursor.description[2][0]:^11} |")
        print("-" * 66)
        for book in books:
            print(f"| {book.Title:^36} | {book.AvgRating:^9} | {book.ReviewCount:^11} |")
        print("-" * 66)
    except:
        print("\nAn error as occured, try again.")

# This function shows all members who have made 3
# or more reservations in the last month. 
def recent_reservations():
    cursor.execute(RECENT_RESERVATIONS)
    members = cursor.fetchall()
    try:
        print(f"\n{'MEMBERS WITH >2 RESERVATIONS':^35}")
        print("-" * 35)
        print(f"| {cursor.description[0][0]:^16} | {cursor.description[1][0]:^12} |")
        print("-" * 35)
        for member in members:
            print(f"| {member.Member_Name:^16} | {member.Reservations:^12} |")
        print("-" * 35)
    except:
        print("\nAn error as occured, try again.")

# This program closes the connections to the SQL 
# database and quits the python script. 
def endProgram():

    # Close connections
    cursor.close()
    conn.close()
    print("\nThe program will now end.\n")
    quit()

#endregion Menu Functions

#region Utility Functions
# These functions are used to display menu options for
# queries that require user input. 

def member_select():
    member_view()
    return int(input("\nSelect a Member ID: "))

def member_view():
    cursor.execute(ALL_MEMBERS)
    members = cursor.fetchall()
    print(f"\n{'MEMBERS':^30}")
    print("-" * 31)
    print(f"| {cursor.description[0][0]:^8} | {cursor.description[1][0]:^16} |")
    print("-" * 31)
    for member in members:
        print(f"| {member.MemberID:<8} | {member.MemberName:^16} |")
    print("-" * 31)

def book_select():
    book_view()
    return int(input("\nSelect a Book ID: "))

def book_view():
    cursor.execute(ALL_BOOKS)
    books = cursor.fetchall()
    print(f"\n{'BOOKS & AUTHORS':^74}")
    print("-" * 74)
    print(f"| {cursor.description[0][0]:^6} | {cursor.description[1][0]:^36} " \
          f"| {cursor.description[2][0]:^22}")
    print("-" * 74)
    for book in books:
        print(f"| {book.BookID:<6} | {book.Title:^36} | {book.Author:^22} |")
    print("-" * 74)

def author_select():
    cursor.execute(ALL_AUTHORS)
    authors = cursor.fetchall()
    print("-" * 37)
    print(f"| {cursor.description[0][0]:^8} | {cursor.description[1][0]:^22} |")
    print("-" * 37)
    for author in authors:
        print(f"| {author.AuthorID:<8} | {author.Name:^22} |")
    print("-" * 37)
    return int(input("\nSelect an Author ID: "))

def category_select():
    category_view()
    return int(input("\nSelect a Category ID: "))

def category_view():
    cursor.execute(ALL_CATEGORIES)
    categories = cursor.fetchall()
    print(f"\n{'CATEGORIES':^33}")
    print("-" * 33)
    print(f"| {cursor.description[0][0]:^} | {cursor.description[0][0]:^16} |")
    print("-" * 33)
    for category in categories:
        print(f"| {category.CategoryID:<10} | {category.CategoryName:<16} |")
    print("-" * 33)

#endregion Utility Functions

if __name__ == "__main__":
    main()