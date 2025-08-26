import pymssql
import random
from datetime import datetime

# SQL Server connection parameters
SERVER = 'localhost\\SQLEXPRESS'
DATABASE = 'cricketers_Runs'
USER = None  # None for Windows Authentication
PASSWORD = None  # None for Windows Authentication

def create_database_tables():
    """Create the Players and MatchStats tables"""
    
    # SQL script to create tables
    create_tables_sql = """
    -- Drop tables if they already exist to ensure a clean slate
    IF OBJECT_ID('MatchStats', 'U') IS NOT NULL
        DROP TABLE MatchStats;
    IF OBJECT_ID('Players', 'U') IS NOT NULL
        DROP TABLE Players;
    GO

    -- 1. Create Players Table
    CREATE TABLE Players (
        PlayerID INT PRIMARY KEY IDENTITY(1,1),
        PlayerName NVARCHAR(100) NOT NULL
    );
    GO

    -- 2. Create MatchStats Table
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
    GO

    -- Create an index on PlayerID in MatchStats for faster lookups
    CREATE INDEX IX_MatchStats_PlayerID ON MatchStats (PlayerID);
    GO
    """
    
    try:
        conn = pymssql.connect(server=SERVER, database=DATABASE, user=USER, password=PASSWORD)
        cursor = conn.cursor()
        
        # Split the SQL script by GO statements and execute each part
        sql_parts = create_tables_sql.split('GO')
        
        for part in sql_parts:
            if part.strip():
                cursor.execute(part)
        
        conn.commit()
        print("✅ Database tables created successfully!")
        
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()
    
    return True

def insert_players_data():
    """Insert sample data into Players table"""
    
    players_data = [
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
        (146, 'Ashton Agar'), (147, 'Steve Smith'), (148, 'David Warner'), (149, 'Glenn Maxwell'), (150, 'Pat Cummins')
    ]
    
    try:
        conn = pymssql.connect(server=SERVER, database=DATABASE, user=USER, password=PASSWORD)
        cursor = conn.cursor()
        
        # Enable identity insert for Players table
        cursor.execute("SET IDENTITY_INSERT Players ON")
        
        # Insert players data
        for player_id, player_name in players_data:
            cursor.execute(
                "INSERT INTO Players (PlayerID, PlayerName) VALUES (%s, %s)",
                (player_id, player_name)
            )
        
        # Disable identity insert
        cursor.execute("SET IDENTITY_INSERT Players OFF")
        
        conn.commit()
        print(f"✅ Successfully inserted {len(players_data)} players!")
        
    except Exception as e:
        print(f"❌ Error inserting players data: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()
    
    return True

def insert_match_stats_data():
    """Insert sample match statistics data"""
    
    try:
        conn = pymssql.connect(server=SERVER, database=DATABASE, user=USER, password=PASSWORD)
        cursor = conn.cursor()
        
        total_matches = 0
        
        # Generate data for 150 players, each playing between 5 to 15 matches
        for player_id in range(1, 151):
            # Random number of matches between 5 and 15
            num_matches = random.randint(5, 15)
            
            for match_number in range(1, num_matches + 1):
                # Generate random runs between 0 and 199
                runs = random.randint(0, 199)
                is_century = 1 if runs >= 100 else 0
                
                # Distribute Fours and Sixes based on runs
                fours = random.randint(0, max(0, runs // 8))  # Roughly 1 four for every 8 runs
                sixes = random.randint(0, max(0, (runs - (fours * 4)) // 6))  # Roughly 1 six for every 15 runs
                
                # Ensure Fours and Sixes don't exceed runs and are non-negative
                fours = min(fours, runs // 4) if runs > 0 else 0
                sixes = min(sixes, (runs - (fours * 4)) // 6) if (runs - (fours * 4)) > 0 else 0
                
                cursor.execute(
                    """INSERT INTO MatchStats 
                       (PlayerID, MatchNumber, RunsScored, IsCentury, Fours, Sixes) 
                       VALUES (%s, %s, %s, %s, %s, %s)""",
                    (player_id, match_number, runs, is_century, fours, sixes)
                )
                
                total_matches += 1
        
        conn.commit()
        print(f"✅ Successfully inserted {total_matches} match statistics!")
        
    except Exception as e:
        print(f"❌ Error inserting match stats data: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()
    
    return True

def verify_data():
    """Verify the inserted data with some sample queries"""
    
    try:
        conn = pymssql.connect(server=SERVER, database=DATABASE, user=USER, password=PASSWORD)
        cursor = conn.cursor()
        
        print("\n📊 Data Verification:")
        print("-" * 50)
        
        # Count total players
        cursor.execute("SELECT COUNT(*) FROM Players")
        player_count = cursor.fetchone()[0]
        print(f"Total Players: {player_count}")
        
        # Count total matches
        cursor.execute("SELECT COUNT(*) FROM MatchStats")
        match_count = cursor.fetchone()[0]
        print(f"Total Matches: {match_count}")
        
        # Show top 5 players by total runs
        cursor.execute("""
            SELECT TOP 5 
                P.PlayerName, 
                SUM(MS.RunsScored) AS TotalRuns, 
                COUNT(CASE WHEN MS.IsCentury = 1 THEN 1 END) AS Centuries
            FROM Players P
            JOIN MatchStats MS ON P.PlayerID = MS.PlayerID
            GROUP BY P.PlayerName
            ORDER BY TotalRuns DESC
        """)
        
        print("\n🏆 Top 5 Players by Total Runs:")
        print("Player Name".ljust(20) + "Total Runs".ljust(15) + "Centuries")
        print("-" * 50)
        
        for row in cursor.fetchall():
            player_name, total_runs, centuries = row
            print(f"{player_name[:19].ljust(20)}{str(total_runs).ljust(15)}{centuries}")
        
        # Show sample data for first player
        cursor.execute("""
            SELECT TOP 5 MatchNumber, RunsScored, IsCentury, Fours, Sixes
            FROM MatchStats 
            WHERE PlayerID = 1 
            ORDER BY MatchNumber
        """)
        
        print(f"\n📈 Sample matches for {cursor.execute('SELECT PlayerName FROM Players WHERE PlayerID = 1').fetchone()[0]}:")
        print("Match".ljust(8) + "Runs".ljust(8) + "Century".ljust(10) + "Fours".ljust(8) + "Sixes")
        print("-" * 45)
        
        for row in cursor.fetchall():
            match_num, runs, century, fours, sixes = row
            century_flag = "Yes" if century else "No"
            print(f"{str(match_num).ljust(8)}{str(runs).ljust(8)}{century_flag.ljust(10)}{str(fours).ljust(8)}{sixes}")
        
    except Exception as e:
        print(f"❌ Error verifying data: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()
    
    return True

def main():
    """Main function to set up the cricket database"""
    
    print("🏏 Cricket Database Setup (pymssql version)")
    print("=" * 50)
    print(f"Database: {DATABASE}")
    print(f"Server: {SERVER}")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    # Step 1: Create tables
    print("\n1️⃣ Creating database tables...")
    if not create_database_tables():
        print("❌ Failed to create tables. Exiting.")
        return
    
    # Step 2: Insert players data
    print("\n2️⃣ Inserting players data...")
    if not insert_players_data():
        print("❌ Failed to insert players data. Exiting.")
        return
    
    # Step 3: Insert match statistics data
    print("\n3️⃣ Inserting match statistics data...")
    if not insert_match_stats_data():
        print("❌ Failed to insert match statistics data. Exiting.")
        return
    
    # Step 4: Verify data
    print("\n4️⃣ Verifying data...")
    verify_data()
    
    print("\n🎉 Database setup completed successfully!")
    print("\nYou can now use the following connection parameters in your applications:")
    print(f"Server: {SERVER}")
    print(f"Database: {DATABASE}")
    print("Authentication: Windows Authentication")

if __name__ == "__main__":
    main()
