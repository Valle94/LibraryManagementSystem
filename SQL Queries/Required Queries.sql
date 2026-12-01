-- 1. Retrieve all books borrowed by a specific member.
SELECT Book.BookID, Title, MemFName + ' ' + MemLName AS 'Member_Name'
FROM Book
JOIN Borrowing
    ON Book.BookID = Borrowing.BookID
JOIN Member
    ON Borrowing.MemberID = Member.MemberID
WHERE
    Member.MemberID = ?

-- 2. List overdue books.
SELECT *
FROM Borrowing
JOIN Book
    ON Borrowing.BookID = Book.BookID
WHERE
    DueDate < GETDATE() AND -- We are past the due date and
    ReturnDate IS NULL      -- hasn't been returned

-- 3. Update book information.
UPDATE Book
SET AuthID = ?
WHERE BookID = ?

-- 4. Delete a member record.
DELETE FROM Member
WHERE MemberID = ?

-- 5. Retrieve all reservations for a specific book.
SELECT Title, MemFName + ' ' + MemLName AS 'Member_Name', ResDate
FROM Reservation
JOIN Book
    ON Book.BookID = Reservation.ReservationID
JOIN Member
    ON Member.MemberID = Reservation.MemberID
WHERE Book.BookID = ?

-- 6. Retrieve all books in a specific category.
SELECT CategoryName, Title, Name AS Author, PubYear, ISBN
FROM Book
JOIN BookCategory
    ON Book.BookID = BookCategory.BookID
JOIN Category
    ON Category.CategoryID = BookCategory.CategoryID
JOIN Author
    ON Book.AuthID = Author.AuthorID
WHERE BookCategory.CategoryID = ?

-- 7. List all reviews for a specific book.
SELECT Title, MemFName AS Name, Rating, Comment, ReviewDate
FROM Review
JOIN Member
    ON Member.MemberID = Review.MemberID
JOIN Book
    ON Book.BookID = Review.BookID
WHERE Book.BookID = ?

-- 8. Find the total number of books borrowed by each member.
SELECT
    MemFName + ' ' + MemLName AS 'Member_Name',
    COUNT(Borrowing.BookID) AS 'Books_Borrowed'
FROM Member
LEFT JOIN Borrowing ON Member.MemberID = Borrowing.MemberID
GROUP BY Member.MemberID, MemFName, MemLName

-- 9. Identify the most borrowed book in the library.
SELECT Book.Title, COUNT(*) AS 'Times_Borrowed' 
FROM Book
JOIN Borrowing ON Book.BookID = Borrowing.BookID
GROUP BY Book.Title
HAVING COUNT(*) = ( -- Top layer nested query finds all books borrowed the same number as max borrows
    SELECT MAX(UsageCount) -- One layer up takes the MAX (highest) of those value
    FROM (
        SELECT COUNT(*) AS UsageCount -- Nested query shows how many times
        FROM Borrowing                -- a book has been borrowed.
        GROUP BY BookID
    ) AS SubCounts
)

-- 10. Find members who have never borrowed a book.
SELECT
    MemFName + ' ' + MemLName AS 'Member_Name'
FROM Member
LEFT JOIN Borrowing ON Member.MemberID = Borrowing.MemberID
GROUP BY Member.MemberID, MemFName, MemLName
HAVING COUNT(Borrowing.BookID) = 0 

-- 11. Find the top-rated book based on reviews.
SELECT TOP 1 WITH TIES -- Finds all top results and any others tied for the same result
    Title,
    ROUND(AVG(CAST(Rating AS FLOAT)), 2) AS AvgRating, -- Rounded rating
    COUNT(*) AS ReviewCount
FROM Review
JOIN Book
    ON Review.BookID = Book.BookID
GROUP BY Book.BookID, Title
ORDER BY AvgRating DESC

-- 12. List members who have reserved more than two books in the last month.
SELECT MemFName + ' ' + MemLName AS 'Member_Name', COUNT(*) AS 'Reservations'
FROM Member
JOIN Reservation
    ON Member.MemberID = Reservation.MemberID
WHERE ResDate >= DATEADD(month, -1, GETDATE()) -- Where reservation date is within 1 month of current date
GROUP BY Member.MemberID, MemFName, MemLName
HAVING COUNT(*) > 2 -- Members with >2 of these reservations