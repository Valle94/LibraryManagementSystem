-- 1. AUTHORS
INSERT INTO Author (Name, Nationality, BirthYear) VALUES
('George Orwell', 'British', 1903),
('Jane Austen', 'British', 1775),
('Gabriel Garcia Marquez', 'Colombian', 1927),
('Toni Morrison', 'American', 1931),
('Haruki Murakami', 'Japanese', 1949),
('Chinua Achebe', 'Nigerian', 1930),
('Virginia Woolf', 'British', 1882),
('Leo Tolstoy', 'Russian', 1828);

-- 2. CATEGORIES
INSERT INTO Category (CategoryName) VALUES
('Fiction'),
('Classic'),
('Literary Fiction'),
('Historical'),
('Magical Realism');

-- 3. MEMBERS
INSERT INTO Member (MemFName, MemLName, MemEmail, MemPhone, MemEnrDate) VALUES
('John', 'Smith', 'john.smith@email.com', '2125550198', '2025-11-15'),
('Emma', 'Johnson', 'emma.j@email.com', '3125550147', '2025-12-20'),
('Michael', 'Brown', 'michael.b@email.com', '4155550123', '2025-11-10'),
('Sarah', 'Davis', 'sarah.davis@email.com', '7185550198', '2026-01-05'),
('James', 'Wilson', 'j.wilson@email.com', '2025550175', '2025-12-28'),
('Maria', 'Martinez', 'maria.m@email.com', '3055550129', '2025-11-22'),
('David', 'Anderson', 'david.a@email.com', '6175550134', '2026-01-12'),
('Lisa', 'Taylor', 'lisa.t@email.com', '2065550199', '2025-12-05'),
('Robert', 'Thomas', 'r.thomas@email.com', '3035550167', '2025-11-30'),
('Patricia', 'Jackson', 'patricia.j@email.com', '7025550123', '2026-01-18'),
('Charles', 'White', 'charles.w@email.com', '6025550145', '2025-12-10'),
('Jennifer', 'Harris', 'jen.harris@email.com', '5045550133', '2025-11-05'),
('Max', 'Valle', 'max.valle@email.com', '1234567890', '2026-02-15');  -- New member (zero borrowings)

-- 4. BOOKS
INSERT INTO Book (Title, AuthID, PubYear, ISBN) VALUES
('1984', 1, 1949, '9780451524935'),
('Animal Farm', 1, 1945, '9780451526342'),
('Pride and Prejudice', 2, 1813, '9780141439518'),
('Sense and Sensibility', 2, 1811, '9780141439662'),
('One Hundred Years of Solitude', 3, 1967, '9780060883287'),
('Love in the Time of Cholera', 3, 1985, '9780307389732'),
('Beloved', 4, 1987, '9781400033416'),
('Song of Solomon', 4, 1977, '9781400033423'),
('Norwegian Wood', 5, 1987, '9780375704024'),
('Kafka on the Shore', 5, 2002, '9781400079278'),
('Things Fall Apart', 6, 1958, '9780385474542'),
('No Longer at Ease', 6, 1960, '9780385474559'),
('Mrs. Dalloway', 7, 1925, '9780156628709'),
('To the Lighthouse', 7, 1927, '9780156907392'),
('War and Peace', 8, 1869, '9781400079988'),
('Anna Karenina', 8, 1877, '9780143035008'),
('The Handmaids Tale', 1, 1985, '9780385490818'),
('Persuasion', 2, 1817, '9780141439686'),
('Chronicle of a Death Foretold', 3, 1981, '9781400034710'),
('Jazz', 4, 1992, '9781400076215'),
('South of the Border, West of the Sun', 5, 1992, '9780679767398'),
('A Man of the People', 6, 1966, '9780385474566'),
('Orlando', 7, 1928, '9780156701600'),
('The Death of Ivan Ilyich', 8, 1886, '9780553210354'),
('The Brothers Karamazov', 8, 1880, '9780374528379');

-- 5. BOOKCATEGORY
INSERT INTO BookCategory (BookID, CategoryID) VALUES
(1, 1), (1, 3), (2, 1), (2, 3), (3, 2), (3, 4), (4, 2), (4, 4),
(5, 1), (5, 5), (6, 1), (6, 5), (7, 1), (7, 3), (8, 1), (8, 3),
(9, 1), (9, 3), (10, 1), (10, 5), (11, 1), (11, 4), (12, 1), (12, 4),
(13, 1), (13, 3), (14, 1), (14, 3), (15, 1), (15, 4), (16, 1), (16, 4),
(17, 1), (17, 3), (18, 2), (18, 4), (19, 1), (19, 5), (20, 1), (20, 3),
(21, 1), (21, 3), (22, 1), (22, 4), (23, 1), (23, 3), (24, 2), (24, 3),
(25, 2), (25, 4);

-- 6. BORROWINGS
INSERT INTO Borrowing (BookID, MemberID, BorrowDate, DueDate, ReturnDate) VALUES
(1, 1, '2026-02-01', '2026-03-03', NULL),
(5, 2, '2026-02-05', '2026-03-07', NULL),
(9, 3, '2026-02-10', '2026-03-12', NULL),
(13, 4, '2026-02-12', '2026-03-14', NULL),
(17, 5, '2026-02-15', '2026-03-17', NULL),
(21, 6, '2026-02-18', '2026-03-20', NULL),
(3, 7, '2026-02-20', '2026-03-22', NULL),
(7, 8, '2026-02-22', '2026-03-24', NULL),
(2, 9, '2026-02-01', '2026-03-03', NULL),  
(6, 10, '2026-02-05', '2026-03-07', NULL), 
(10, 11, '2026-02-10', '2026-03-12', NULL),
(14, 12, '2026-02-15', '2026-03-17', NULL),
(18, 1, '2026-02-18', '2026-03-20', NULL),
(4, 2, '2026-01-05', '2026-02-04', '2026-01-28'),
(8, 3, '2026-01-08', '2026-02-07', '2026-02-01'),
(11, 4, '2026-01-10', '2026-02-09', '2026-01-30'),
(15, 5, '2026-01-12', '2026-02-11', '2026-02-05'),
(19, 6, '2026-01-15', '2026-02-14', '2026-02-10'),
(22, 7, '2026-01-18', '2026-02-17', '2026-02-12'),
(24, 8, '2026-01-20', '2026-02-19', '2026-02-15'),
(12, 9, '2026-01-22', '2026-02-21', '2026-02-18'),
(16, 10, '2026-01-25', '2026-02-24', '2026-02-20'),
(20, 11, '2026-01-28', '2026-02-27', '2026-02-22'),
(23, 12, '2026-02-01', '2026-03-03', '2026-02-25'),
(25, 1, '2026-02-05', '2026-03-07', '2026-02-28'),
(1, 2, '2026-02-08', '2026-03-10', '2026-03-01'),
(5, 3, '2026-02-10', '2026-03-12', '2026-03-03'),
(9, 4, '2026-02-12', '2026-03-14', '2026-03-05'),
(13, 5, '2026-02-15', '2026-03-17', '2026-03-07'),
(17, 6, '2026-02-18', '2026-03-20', '2026-03-10'),
(21, 7, '2026-02-20', '2026-03-22', '2026-03-12');

-- 7. RESERVATIONS
INSERT INTO Reservation (BookID, MemberID, ResDate) VALUES
(3, 9, '2026-02-15'),  
(7, 10, '2026-02-16'), 
(11, 11, '2026-02-17'),
(15, 12, '2026-02-18'),
(19, 1, '2026-02-19'), 
(23, 2, '2026-02-20'), 
(2, 3, '2026-02-21'),  
(6, 4, '2026-02-22'),
(8, 9, '2026-02-25'), 
(12, 9, '2026-02-28'),
(16, 2, '2026-03-01'),
(20, 2, '2026-03-03');

-- 8. REVIEWS
INSERT INTO Review (BookID, MemberID, Rating, Comment, ReviewDate) VALUES
(1, 2, 5, 'A chilling masterpiece that remains relevant today.', '2026-01-15'),
(1, 5, 4, 'Essential reading, though quite dark.', '2026-01-20'),
(3, 7, 5, 'The perfect romance. Elizabeth Bennet is iconic.', '2026-01-10'),
(3, 4, 4, 'Witty and charming, a bit slow in places.', '2026-01-25'),
(5, 1, 5, 'Magical and sweeping. A true classic.', '2026-01-05'),
(5, 8, 5, 'Changed how I see literature.', '2026-01-12'),
(5, 11, 4, 'Beautiful prose, complex narrative.', '2026-01-18'),
(7, 3, 5, 'Heartbreaking and essential.', '2026-01-22'),
(9, 6, 4, 'Melancholic and beautiful.', '2026-01-28'),
(11, 9, 5, 'Powerful story about colonialism.', '2026-01-14'),
(13, 10, 4, 'Stream of consciousness at its best.', '2026-01-16'),
(15, 12, 5, 'Epic in every sense.', '2026-01-19'),
(15, 2, 5, 'Worth the time commitment.', '2026-01-23'),
(16, 4, 5, 'The best novel about love and society.', '2026-01-26'),
(16, 7, 4, 'Tolstoy at his finest.', '2026-02-01'),
(17, 5, 5, 'Disturbing and brilliant.', '2026-02-03'),
(21, 8, 4, 'Quietly powerful.', '2026-02-05'),
(24, 1, 5, 'Profound meditation on mortality.', '2026-02-07');