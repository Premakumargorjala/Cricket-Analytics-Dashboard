-- Updated Cricket Database Setup Script for SQL Server
-- Includes BallsFaced column and improved data generation

USE cricketers_Runs;
GO

-- Drop existing tables if they exist
IF OBJECT_ID('MatchStats', 'U') IS NOT NULL
    DROP TABLE MatchStats;
GO

IF OBJECT_ID('Players', 'U') IS NOT NULL
    DROP TABLE Players;
GO

-- Create Players table
CREATE TABLE Players (
    PlayerID INT PRIMARY KEY IDENTITY(1,1),
    PlayerName NVARCHAR(100) NOT NULL
);
GO

-- Create MatchStats table with BallsFaced and Format columns
CREATE TABLE MatchStats (
    MatchStatID INT PRIMARY KEY IDENTITY(1,1),
    PlayerID INT NOT NULL,
    MatchNumber INT NOT NULL,
    RunsScored INT NOT NULL DEFAULT 0,
    BallsFaced INT NOT NULL DEFAULT 0,
    Format NVARCHAR(10) NOT NULL DEFAULT 'ODI',
    StrikeRate AS (
        CASE 
            WHEN BallsFaced = 0 THEN 0 
            ELSE (CAST(RunsScored AS FLOAT) / BallsFaced) * 100 
        END
    ) PERSISTED,
    IsCentury BIT NOT NULL DEFAULT 0,
    Fours INT NOT NULL DEFAULT 0,
    Sixes INT NOT NULL DEFAULT 0,
    CONSTRAINT FK_PlayerMatchStats FOREIGN KEY (PlayerID) REFERENCES Players(PlayerID)
);
GO

-- Insert 150 players
PRINT 'Inserting players...';
INSERT INTO Players (PlayerName) VALUES
('Virat Kohli'), ('Rohit Sharma'), ('KL Rahul'), ('Shikhar Dhawan'), ('Ajinkya Rahane'),
('Cheteshwar Pujara'), ('Rishabh Pant'), ('Hardik Pandya'), ('Ravindra Jadeja'), ('R Ashwin'),
('Jasprit Bumrah'), ('Mohammed Shami'), ('Ishant Sharma'), ('Umesh Yadav'), ('Bhuvneshwar Kumar'),
('Mayank Agarwal'), ('Hanuma Vihari'), ('Shubman Gill'), ('Washington Sundar'), ('Axar Patel'),
('Mohammed Siraj'), ('Shardul Thakur'), ('T Natarajan'), ('Navdeep Saini'), ('Kuldeep Yadav'),
('Yuzvendra Chahal'), ('Rahul Chahar'), ('Varun Chakravarthy'), ('Krishnappa Gowtham'), ('Shahbaz Nadeem'),
('Abhimanyu Easwaran'), ('Priyank Panchal'), ('Devdutt Padikkal'), ('Ruturaj Gaikwad'), ('Ishan Kishan'),
('Suryakumar Yadav'), ('Rahul Tripathi'), ('Nitish Rana'), ('Shivam Dube'), ('Krunal Pandya'),
('Deepak Chahar'), ('Trent Boult'), ('Jofra Archer'), ('Pat Cummins'), ('Mitchell Starc'),
('Josh Hazlewood'), ('Nathan Lyon'), ('Steve Smith'), ('David Warner'), ('Marnus Labuschagne'),
('Travis Head'), ('Cameron Green'), ('Alex Carey'), ('Tim Paine'), ('Joe Root'),
('Ben Stokes'), ('Jonny Bairstow'), ('Jos Buttler'), ('Moeen Ali'), ('Stuart Broad'),
('James Anderson'), ('Mark Wood'), ('Ollie Robinson'), ('Kane Williamson'), ('Ross Taylor'),
('Tom Latham'), ('Henry Nicholls'), ('BJ Watling'), ('Colin de Grandhomme'), ('Kyle Jamieson'),
('Tim Southee'), ('Neil Wagner'), ('Babar Azam'), ('Mohammad Rizwan'), ('Fakhar Zaman'),
('Imam-ul-Haq'), ('Azhar Ali'), ('Fawad Alam'), ('Faheem Ashraf'), ('Hasan Ali'),
('Shaheen Afridi'), ('Haris Rauf'), ('Dimuth Karunaratne'), ('Dinesh Chandimal'), ('Angelo Mathews'),
('Dhananjaya de Silva'), ('Niroshan Dickwella'), ('Dasun Shanaka'), ('Wanindu Hasaranga'), ('Dushmantha Chameera'),
('Lahiru Kumara'), ('Vishwa Fernando'), ('Tamim Iqbal'), ('Mushfiqur Rahim'), ('Mahmudullah'),
('Shakib Al Hasan'), ('Liton Das'), ('Najmul Hossain Shanto'), ('Mehidy Hasan'), ('Taskin Ahmed'),
('Mustafizur Rahman'), ('Ebadot Hossain'), ('Kraigg Brathwaite'), ('Shai Hope'), ('Roston Chase'),
('Jason Holder'), ('Kyle Mayers'), ('Jermaine Blackwood'), ('Joshua Da Silva'), ('Alzarri Joseph'),
('Kemar Roach'), ('Shannon Gabriel'), ('Dean Elgar'), ('Aiden Markram'), ('Rassie van der Dussen'),
('Temba Bavuma'), ('Quinton de Kock'), ('Kyle Verreynne'), ('Marco Jansen'), ('Keshav Maharaj'),
('Kagiso Rabada'), ('Lungi Ngidi'), ('Anrich Nortje'), ('Duanne Olivier'), ('Sarel Erwee'),
('Ryan Rickelton'), ('Heinrich Klaasen'), ('Rassie van der Dussen'), ('Temba Bavuma'), ('Quinton de Kock'),
('Kyle Verreynne'), ('Marco Jansen'), ('Keshav Maharaj'), ('Kagiso Rabada'), ('Lungi Ngidi'),
('Anrich Nortje'), ('Duanne Olivier'), ('Sarel Erwee'), ('Ryan Rickelton'), ('Heinrich Klaasen'),
('Rassie van der Dussen'), ('Temba Bavuma'), ('Quinton de Kock'), ('Kyle Verreynne'), ('Marco Jansen'),
('Keshav Maharaj'), ('Kagiso Rabada'), ('Lungi Ngidi'), ('Anrich Nortje'), ('Duanne Olivier'),
('Sarel Erwee'), ('Ryan Rickelton'), ('Heinrich Klaasen'), ('Rassie van der Dussen'), ('Temba Bavuma'),
('Quinton de Kock'), ('Kyle Verreynne'), ('Marco Jansen'), ('Keshav Maharaj'), ('Kagiso Rabada'),
('Lungi Ngidi'), ('Anrich Nortje'), ('Duanne Olivier'), ('Sarel Erwee'), ('Ryan Rickelton'),
('Heinrich Klaasen'), ('Rassie van der Dussen'), ('Temba Bavuma'), ('Quinton de Kock'), ('Kyle Verreynne'),
('Marco Jansen'), ('Keshav Maharaj'), ('Kagiso Rabada'), ('Lungi Ngidi'), ('Anrich Nortje'),
('Duanne Olivier'), ('Sarel Erwee'), ('Ryan Rickelton'), ('Heinrich Klaasen'), ('Rassie van der Dussen'),
('Temba Bavuma'), ('Quinton de Kock'), ('Kyle Verreynne'), ('Marco Jansen'), ('Keshav Maharaj'),
('Kagiso Rabada'), ('Lungi Ngidi'), ('Anrich Nortje'), ('Duanne Olivier'), ('Sarel Erwee'),
('Ryan Rickelton'), ('Heinrich Klaasen'), ('Rassie van der Dussen'), ('Temba Bavuma'), ('Quinton de Kock');
GO

PRINT 'Inserting data into MatchStats table...';
DECLARE @PlayerCount INT = 150;
DECLARE @MinMatches INT = 10;
DECLARE @MaxMatches INT = 30;
DECLARE @CurrentPlayerID INT = 1;
DECLARE @MatchCounter INT;
DECLARE @Runs INT;
DECLARE @BallsFaced INT;
DECLARE @Fours INT;
DECLARE @Sixes INT;
DECLARE @IsCentury BIT;
DECLARE @RunChance FLOAT;

WHILE @CurrentPlayerID <= @PlayerCount
BEGIN
    SET @MatchCounter = 1;
    DECLARE @NumMatches INT = FLOOR(RAND() * (@MaxMatches - @MinMatches + 1)) + @MinMatches;

    WHILE @MatchCounter <= @NumMatches
    BEGIN
        -- Better run distribution with realistic century chances
        SET @RunChance = RAND();
        
        -- For top players (first 20), give higher century chances
        IF @CurrentPlayerID <= 20
        BEGIN
            IF @RunChance < 0.08  -- 8% chance of big century (150-199)
                SET @Runs = FLOOR(RAND() * 50) + 150;
            ELSE IF @RunChance < 0.20  -- 12% chance of century (100-149)
                SET @Runs = FLOOR(RAND() * 50) + 100;
            ELSE IF @RunChance < 0.40  -- 20% chance of good score (50-99)
                SET @Runs = FLOOR(RAND() * 50) + 50;
            ELSE IF @RunChance < 0.70  -- 30% chance of decent score (20-49)
                SET @Runs = FLOOR(RAND() * 30) + 20;
            ELSE IF @RunChance < 0.90  -- 20% chance of low score (1-19)
                SET @Runs = FLOOR(RAND() * 19) + 1;
            ELSE  -- 10% chance of duck (0)
                SET @Runs = 0;
        END
        ELSE
        BEGIN
            -- For other players, normal distribution
            IF @RunChance < 0.03  -- 3% chance of big century (150-199)
                SET @Runs = FLOOR(RAND() * 50) + 150;
            ELSE IF @RunChance < 0.08  -- 5% chance of century (100-149)
                SET @Runs = FLOOR(RAND() * 50) + 100;
            ELSE IF @RunChance < 0.25  -- 17% chance of good score (50-99)
                SET @Runs = FLOOR(RAND() * 50) + 50;
            ELSE IF @RunChance < 0.60  -- 35% chance of decent score (20-49)
                SET @Runs = FLOOR(RAND() * 30) + 20;
            ELSE IF @RunChance < 0.85  -- 25% chance of low score (1-19)
                SET @Runs = FLOOR(RAND() * 19) + 1;
            ELSE  -- 15% chance of duck (0)
                SET @Runs = 0;
        END
        
        -- Generate BallsFaced: should generally be >= RunsScored / 6 (min. 1 ball per 6 runs for 6s), but also realistic
        IF @Runs = 0
            SET @BallsFaced = FLOOR(RAND() * 3); -- 0 to 2 balls for a duck
        ELSE
            -- Balls Faced is roughly (RunsScored / avg_strike_rate) * 100
            -- Let's assume a reasonable strike rate range (e.g., 50 to 200) for generating balls faced.
            DECLARE @MinBalls INT = @Runs / 2;
            DECLARE @MaxBalls INT = @Runs * 2;
            SET @BallsFaced = FLOOR(RAND() * (@MaxBalls - @MinBalls + 1)) + @MinBalls;
            -- Ensure BallsFaced is at least 1 if RunsScored > 0
            SET @BallsFaced = IIF(@BallsFaced < 1 AND @Runs > 0, 1, @BallsFaced);
            -- Ensure balls faced is not ridiculously low compared to runs
            SET @BallsFaced = IIF(@BallsFaced * 6 < @Runs, CEILING(CAST(@Runs AS FLOAT) / 6), @BallsFaced);

        SET @IsCentury = CASE WHEN @Runs >= 100 THEN 1 ELSE 0 END;
        
        -- Distribute Fours and Sixes based on runs
        SET @Fours = FLOOR(RAND() * (@Runs / 8)); -- Roughly 1 four for every 8 runs
        SET @Sixes = FLOOR(RAND() * (@Runs / 15)); -- Roughly 1 six for every 15 runs

        -- Ensure Fours and Sixes don't exceed runs and are non-negative
        SET @Fours = IIF(@Fours * 4 > @Runs, FLOOR(@Runs / 4), @Fours);
        SET @Sixes = IIF(@Sixes * 6 > @Runs - (@Fours * 4), FLOOR((@Runs - (@Fours * 4)) / 6), @Sixes);
        SET @Fours = IIF(@Fours < 0, 0, @Fours);
        SET @Sixes = IIF(@Sixes < 0, 0, @Sixes);

        -- Assign cricket format based on balls faced and match characteristics
        -- T20: Max 120 balls (20 overs), typically 20-80 balls faced
        -- ODI: 50 overs max, typically 30-150 balls faced  
        -- Test: Unlimited overs, typically 50-300+ balls faced
        DECLARE @Format NVARCHAR(10);
        
        IF @BallsFaced <= 80 AND @Runs <= 120  -- Realistic T20 scenario
            SET @Format = 'T20';
        ELSE IF @BallsFaced <= 150 AND @Runs <= 200  -- Realistic ODI scenario
            SET @Format = 'ODI';
        ELSE  -- Long innings, likely Test match
            SET @Format = 'Test';
        
        -- Additional format adjustment based on run distribution
        IF @Runs > 150  -- Very high scores are more likely in Tests
            SET @Format = 'Test';
        ELSE IF @Runs > 100 AND @BallsFaced > 100  -- Centuries with high ball count = Test
            SET @Format = 'Test';

        INSERT INTO MatchStats (PlayerID, MatchNumber, RunsScored, BallsFaced, Format, IsCentury, Fours, Sixes)
        VALUES (@CurrentPlayerID, @MatchCounter, @Runs, @BallsFaced, @Format, @IsCentury, @Fours, @Sixes);

        SET @MatchCounter = @MatchCounter + 1;
    END
    SET @CurrentPlayerID = @CurrentPlayerID + 1;
END;
GO

PRINT 'Data insertion complete. You can now query your tables and see the StrikeRate.';

-- Optional: Basic queries to verify data
-- SELECT PlayerID, MatchNumber, RunsScored, BallsFaced, StrikeRate, IsCentury, Fours, Sixes FROM MatchStats WHERE PlayerID = 1 ORDER BY MatchNumber;
-- SELECT p.PlayerName, COUNT(*) as TotalMatches, SUM(ms.RunsScored) as TotalRuns, COUNT(CASE WHEN ms.IsCentury = 1 THEN 1 END) as Centuries FROM Players p JOIN MatchStats ms ON p.PlayerID = ms.PlayerID GROUP BY p.PlayerID, p.PlayerName ORDER BY TotalRuns DESC;
