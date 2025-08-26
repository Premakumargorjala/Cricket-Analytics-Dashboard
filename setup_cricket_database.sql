-- 🏏 Cricket Database Setup Script
-- Run this script in SQL Server Management Studio (SSMS) or any SQL client
-- Make sure you're connected to the 'cricketers_Runs' database

USE cricketers_Runs;
GO

PRINT '🏏 Starting Cricket Database Setup...';
PRINT '=====================================';

-- Drop tables if they already exist to ensure a clean slate
IF OBJECT_ID('MatchStats', 'U') IS NOT NULL
BEGIN
    DROP TABLE MatchStats;
    PRINT '✅ Dropped existing MatchStats table';
END

IF OBJECT_ID('Players', 'U') IS NOT NULL
BEGIN
    DROP TABLE Players;
    PRINT '✅ Dropped existing Players table';
END
GO

-- 1. Create Players Table
PRINT '📋 Creating Players table...';
CREATE TABLE Players (
    PlayerID INT PRIMARY KEY IDENTITY(1,1),
    PlayerName NVARCHAR(100) NOT NULL
);
PRINT '✅ Players table created successfully!';
GO

-- 2. Create MatchStats Table
PRINT '📊 Creating MatchStats table...';
CREATE TABLE MatchStats (
    MatchStatID INT PRIMARY KEY IDENTITY(1,1),
    PlayerID INT NOT NULL,
    MatchNumber INT NOT NULL,
    RunsScored INT NOT NULL DEFAULT 0,
    IsCentury BIT NOT NULL DEFAULT 0,
    Fours INT NOT NULL DEFAULT 0,
    Sixes INT NOT NULL DEFAULT 0,
    CONSTRAINT FK_PlayerMatchStats FOREIGN KEY (PlayerID) REFERENCES Players(PlayerID)
);
PRINT '✅ MatchStats table created successfully!';
GO

-- Create an index on PlayerID in MatchStats for faster lookups
CREATE INDEX IX_MatchStats_PlayerID ON MatchStats (PlayerID);
PRINT '✅ Index created on MatchStats.PlayerID';
GO

-- 3. Insert Sample Data into Players Table (150 Players)
PRINT '👥 Inserting players data...';
SET IDENTITY_INSERT Players ON;

INSERT INTO Players (PlayerID, PlayerName) VALUES
(1, 'Virat Kohli'), (2, 'Rohit Sharma'), (3, 'Kane Williamson'), (4, 'Steve Smith'), (5, 'Joe Root'),
(6, 'Babar Azam'), (7, 'Ben Stokes'), (8, 'Quinton de Kock'), (9, 'David Warner'), (10, 'Shikhar Dhawan'),
(11, 'KL Rahul'), (12, 'Rishabh Pant'), (13, 'Jasprit Bumrah'), (14, 'Trent Boult'), (15, 'Pat Cummins'),
(16, 'Mitchell Starc'), (17, 'Rashid Khan'), (18, 'Shaheen Afridi'), (19, 'Mohammad Rizwan'), (20, 'Jonny Bairstow'),
(21, 'Jos Buttler'), (22, 'Chris Gayle'), (23, 'Faf du Plessis'), (24, 'Glenn Maxwell'), (25, 'Andre Russell'),
(26, 'Jason Roy'), (27, 'Aaron Finch'), (28, 'Devon Conway'), (29, 'Martin Guptill'), (30, 'Nicholas Pooran'),
(31, 'Shimron Hetmyer'), (32, 'Daryl Mitchell'), (33, 'Lockie Ferguson'), (34, 'Adam Zampa'), (35, 'Shadab Khan'),
(36, 'Wanindu Hasaranga'), (37, 'Kagiso Rabada'), (38, 'Anrich Nortje'), (39, 'Lungi Ngidi'), (40, 'Mujeeb Ur Rahman'),
(41, 'Aiden Markram'), (42, 'Rassie van der Dussen'), (43, 'Temba Bavuma'), (44, 'Imam-ul-Haq'), (45, 'Fakhar Zaman'),
(46, 'Haris Rauf'), (47, 'Mark Wood'), (48, 'Jofra Archer'), (49, 'Sam Curran'), (50, 'Liam Livingstone'),
(51, 'Moeen Ali'), (52, 'Adil Rashid'), (53, 'Dhananjaya de Silva'), (54, 'Kusal Mendis'), (55, 'Pathum Nissanka'),
(56, 'Maheesh Theekshana'), (57, 'Charith Asalanka'), (58, 'Dushmantha Chameera'), (59, 'Lahiru Kumara'), (60, 'Avishka Fernando'),
(61, 'Andy Balbirnie'), (62, 'Paul Stirling'), (63, 'Harry Tector'), (64, 'George Dockrell'), (65, 'Mark Adair'),
(66, 'Joshua Little'), (67, 'Curtis Campher'), (68, 'Lorcan Tucker'), (69, 'Gareth Delany'), (70, 'Simi Singh'),
(71, 'Gerhard Erasmus'), (72, 'David Wiese'), (73, 'Ruben Trumpelmann'), (74, 'JJ Smit'), (75, 'Bernard Scholtz'),
(76, 'Jan Frylinck'), (77, 'Zane Green'), (78, 'Craig Williams'), (79, 'Stephen Baard'), (80, 'Michael Van Lingen'),
(81, 'Kyle Coetzer'), (82, 'Richie Berrington'), (83, 'George Munsey'), (84, 'Calum MacLeod'), (85, 'Mark Watt'),
(86, 'Safyaan Sharif'), (87, 'Chris Greaves'), (88, 'Matthew Cross'), (89, 'Brad Wheal'), (90, 'Alasdair Evans'),
(91, 'Scott Edwards'), (92, 'Max O''Dowd'), (93, 'Bas de Leede'), (94, 'Fred Klaassen'), (95, 'Paul van Meekeren'),
(96, 'Logan van Beek'), (97, 'Tim Pringle'), (98, 'Vikramjit Singh'), (99, 'Aryan Dutt'), (100, 'Colin Ackermann'),
(101, 'Rashid Khan Jr.'), (102, 'Hazratullah Zazai'), (103, 'Rahmanullah Gurbaz'), (104, 'Najibullah Zadran'), (105, 'Mohammad Nabi'),
(106, 'Gulbadin Naib'), (107, 'Naveen-ul-Haq'), (108, 'Fareed Ahmad Malik'), (109, 'Qais Ahmad'), (110, 'Karim Janat'),
(111, 'Evin Lewis'), (112, 'Kyle Mayers'), (113, 'Rovman Powell'), (114, 'Odean Smith'), (115, 'Romario Shepherd'),
(116, 'Akeal Hosein'), (117, 'Alzarri Joseph'), (118, 'Sheldon Cottrell'), (119, 'Hayden Walsh'), (120, 'Fabian Allen'),
(121, 'Jason Holder'), (122, 'Kemar Roach'), (123, 'Shai Hope'), (124, 'Brendan King'), (125, 'Oshane Thomas'),
(126, 'Eoin Morgan'), (127, 'Liam Dawson'), (128, 'Tymal Mills'), (129, 'Phil Salt'), (130, 'Harry Brook'),
(131, 'Reece Topley'), (132, 'Dawid Malan'), (133, 'Chris Woakes'), (134, 'Adil Rashid'), (135, 'Jonny Bairstow'),
(136, 'Tom Curran'), (137, 'Ben Duckett'), (138, 'David Willey'), (139, 'Matt Parkinson'), (140, 'Craig Overton'),
(141, 'Josh Hazlewood'), (142, 'Marcus Stoinis'), (143, 'Matthew Wade'), (144, 'Aaron Finch'), (145, 'Mitch Marsh'),
(146, 'Ashton Agar'), (147, 'Steve Smith'), (148, 'David Warner'), (149, 'Glenn Maxwell'), (150, 'Pat Cummins');

SET IDENTITY_INSERT Players OFF;
PRINT '✅ Successfully inserted 150 players!';
GO

-- 4. Insert Sample Data into MatchStats Table
PRINT '🏏 Generating match statistics data...';

-- Generate data for 150 players, each playing between 5 to 15 matches
DECLARE @PlayerCount INT = 150;
DECLARE @MinMatches INT = 5;
DECLARE @MaxMatches INT = 15;
DECLARE @CurrentPlayerID INT = 1;
DECLARE @MatchCounter INT;
DECLARE @Runs INT;
DECLARE @Fours INT;
DECLARE @Sixes INT;
DECLARE @IsCentury BIT;
DECLARE @TotalMatches INT = 0;

WHILE @CurrentPlayerID <= @PlayerCount
BEGIN
    SET @MatchCounter = 1;
    DECLARE @NumMatches INT = FLOOR(RAND(CHECKSUM(NEWID())) * (@MaxMatches - @MinMatches + 1)) + @MinMatches;

    WHILE @MatchCounter <= @NumMatches
    BEGIN
        SET @Runs = FLOOR(RAND(CHECKSUM(NEWID())) * 200); -- Runs between 0 and 199
        SET @IsCentury = CASE WHEN @Runs >= 100 THEN 1 ELSE 0 END;
        
        -- Distribute Fours and Sixes based on runs
        SET @Fours = FLOOR(RAND(CHECKSUM(NEWID())) * (@Runs / 8)); -- Roughly 1 four for every 8 runs
        SET @Sixes = FLOOR(RAND(CHECKSUM(NEWID())) * (@Runs / 15)); -- Roughly 1 six for every 15 runs

        -- Ensure Fours and Sixes don't exceed runs and are non-negative
        SET @Fours = IIF(@Fours * 4 > @Runs, FLOOR(@Runs / 4), @Fours);
        SET @Sixes = IIF(@Sixes * 6 > @Runs - (@Fours * 4), FLOOR((@Runs - (@Fours * 4)) / 6), @Sixes);
        SET @Fours = IIF(@Fours < 0, 0, @Fours);
        SET @Sixes = IIF(@Sixes < 0, 0, @Sixes);

        INSERT INTO MatchStats (PlayerID, MatchNumber, RunsScored, IsCentury, Fours, Sixes)
        VALUES (@CurrentPlayerID, @MatchCounter, @Runs, @IsCentury, @Fours, @Sixes);

        SET @MatchCounter = @MatchCounter + 1;
        SET @TotalMatches = @TotalMatches + 1;
    END
    SET @CurrentPlayerID = @CurrentPlayerID + 1;
END;

PRINT '✅ Successfully inserted ' + CAST(@TotalMatches AS VARCHAR(10)) + ' match statistics!';
GO

-- 5. Verification Queries
PRINT '';
PRINT '📊 Data Verification:';
PRINT '====================';

-- Count total players
DECLARE @PlayerCount INT = (SELECT COUNT(*) FROM Players);
PRINT 'Total Players: ' + CAST(@PlayerCount AS VARCHAR(10));

-- Count total matches
DECLARE @MatchCount INT = (SELECT COUNT(*) FROM MatchStats);
PRINT 'Total Matches: ' + CAST(@MatchCount AS VARCHAR(10));

-- Show top 5 players by total runs
PRINT '';
PRINT '🏆 Top 5 Players by Total Runs:';
PRINT 'Player Name'.ljust(20) + 'Total Runs'.ljust(15) + 'Centuries';
PRINT '--------------------------------------------------';

SELECT TOP 5 
    P.PlayerName, 
    SUM(MS.RunsScored) AS TotalRuns, 
    COUNT(CASE WHEN MS.IsCentury = 1 THEN 1 END) AS Centuries
FROM Players P
JOIN MatchStats MS ON P.PlayerID = MS.PlayerID
GROUP BY P.PlayerName
ORDER BY TotalRuns DESC;

-- Show sample data for first player
PRINT '';
PRINT '📈 Sample matches for Virat Kohli:';
PRINT 'Match'.ljust(8) + 'Runs'.ljust(8) + 'Century'.ljust(10) + 'Fours'.ljust(8) + 'Sixes';
PRINT '---------------------------------------------';

SELECT TOP 5 
    MatchNumber, 
    RunsScored, 
    CASE WHEN IsCentury = 1 THEN 'Yes' ELSE 'No' END AS Century,
    Fours, 
    Sixes
FROM MatchStats 
WHERE PlayerID = 1 
ORDER BY MatchNumber;

PRINT '';
PRINT '🎉 Database setup completed successfully!';
PRINT '';
PRINT 'You can now use the following connection string in your applications:';
PRINT 'DRIVER={SQL Server};SERVER=localhost\SQLEXPRESS;DATABASE=cricketers_Runs;Trusted_Connection=yes;';
PRINT '';
PRINT 'Sample queries to explore your data:';
PRINT 'SELECT * FROM Players;';
PRINT 'SELECT * FROM MatchStats WHERE PlayerID = 1;';
PRINT 'SELECT P.PlayerName, SUM(MS.RunsScored) AS TotalRuns FROM Players P JOIN MatchStats MS ON P.PlayerID = MS.PlayerID GROUP BY P.PlayerName ORDER BY TotalRuns DESC;';
