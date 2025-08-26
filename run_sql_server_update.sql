-- Simple SQL Server Format Column Update
-- Run this in SQL Server Management Studio

USE cricketers_Runs;
GO

-- Step 1: Add Format column if it doesn't exist
IF NOT EXISTS (SELECT * FROM INFORMATION_SCHEMA.COLUMNS 
               WHERE TABLE_NAME = 'MatchStats' AND COLUMN_NAME = 'Format')
BEGIN
    PRINT 'Step 1: Adding Format column...';
    ALTER TABLE MatchStats ADD Format NVARCHAR(10) NOT NULL DEFAULT 'ODI';
    PRINT 'Format column added successfully!';
END
ELSE
BEGIN
    PRINT 'Format column already exists.';
END
GO

-- Step 2: Update existing data with format assignments
PRINT 'Step 2: Updating format assignments...';
UPDATE MatchStats 
SET Format = CASE 
    WHEN BallsFaced <= 80 AND RunsScored <= 120 THEN 'T20'
    WHEN BallsFaced <= 150 AND RunsScored <= 200 THEN 'ODI'
    WHEN RunsScored > 150 THEN 'Test'
    WHEN RunsScored > 100 AND BallsFaced > 100 THEN 'Test'
    ELSE 'ODI'
END;
PRINT 'Format assignments completed!';
GO

-- Step 3: Show table structure
PRINT 'Step 3: Current table structure:';
SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE, COLUMN_DEFAULT
FROM INFORMATION_SCHEMA.COLUMNS 
WHERE TABLE_NAME = 'MatchStats'
ORDER BY ORDINAL_POSITION;
GO

-- Step 4: Show sample data
PRINT 'Step 4: Sample data with Format:';
SELECT TOP 10 
    p.PlayerName,
    ms.MatchNumber,
    ms.Format,
    ms.RunsScored,
    ms.BallsFaced,
    ms.StrikeRate,
    ms.IsCentury,
    ms.Fours,
    ms.Sixes
FROM Players p
JOIN MatchStats ms ON p.PlayerID = ms.PlayerID
ORDER BY p.PlayerID, ms.MatchNumber;
GO

-- Step 5: Show format distribution
PRINT 'Step 5: Format distribution:';
SELECT 
    Format,
    COUNT(*) as MatchCount,
    AVG(RunsScored) as AvgRuns,
    AVG(BallsFaced) as AvgBalls
FROM MatchStats
GROUP BY Format
ORDER BY MatchCount DESC;
GO

PRINT 'All steps completed successfully!';
