from flask import Flask, render_template, jsonify, request
import sqlite3
import random
import os

app = Flask(__name__)

def create_demo_data():
    """Create demo data in SQLite for demonstration purposes"""
    conn = sqlite3.connect('cricket_demo.db')
    cursor = conn.cursor()
    
    # Create Players table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Players (
            PlayerID INTEGER PRIMARY KEY AUTOINCREMENT,
            PlayerName TEXT NOT NULL
        )
    ''')
    
    # Create MatchStats table with BallsFaced, Format, and FieldingPosition columns (SQLite compatible)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS MatchStats (
            MatchStatID INTEGER PRIMARY KEY AUTOINCREMENT,
            PlayerID INTEGER NOT NULL,
            MatchNumber INTEGER NOT NULL,
            RunsScored INTEGER NOT NULL DEFAULT 0,
            BallsFaced INTEGER NOT NULL DEFAULT 0,
            Format TEXT NOT NULL DEFAULT 'ODI',
            FieldingPosition TEXT NOT NULL DEFAULT 'Offside',
            IsCentury INTEGER NOT NULL DEFAULT 0,
            Fours INTEGER NOT NULL DEFAULT 0,
            Sixes INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (PlayerID) REFERENCES Players(PlayerID)
        )
    ''')
    
    # Clear existing data
    cursor.execute('DELETE FROM MatchStats')
    cursor.execute('DELETE FROM Players')
    
    # Insert 150 players
    player_names = [
        "Virat Kohli", "Rohit Sharma", "KL Rahul", "Shikhar Dhawan", "Ajinkya Rahane",
        "Cheteshwar Pujara", "Rishabh Pant", "Hardik Pandya", "Ravindra Jadeja", "R Ashwin",
        "Jasprit Bumrah", "Mohammed Shami", "Ishant Sharma", "Umesh Yadav", "Bhuvneshwar Kumar",
        "Mayank Agarwal", "Hanuma Vihari", "Shubman Gill", "Washington Sundar", "Axar Patel",
        "Mohammed Siraj", "Shardul Thakur", "T Natarajan", "Navdeep Saini", "Kuldeep Yadav",
        "Yuzvendra Chahal", "Rahul Chahar", "Varun Chakravarthy", "T Natarajan", "Krishnappa Gowtham",
        "Shahbaz Nadeem", "Abhimanyu Easwaran", "Priyank Panchal", "Devdutt Padikkal", "Ruturaj Gaikwad",
        "Ishan Kishan", "Suryakumar Yadav", "Rahul Tripathi", "Nitish Rana", "Shivam Dube",
        "Krunal Pandya", "Deepak Chahar", "Trent Boult", "Jofra Archer", "Pat Cummins",
        "Mitchell Starc", "Josh Hazlewood", "Nathan Lyon", "Steve Smith", "David Warner",
        "Marnus Labuschagne", "Travis Head", "Cameron Green", "Alex Carey", "Tim Paine",
        "Joe Root", "Ben Stokes", "Jonny Bairstow", "Jos Buttler", "Moeen Ali",
        "Stuart Broad", "James Anderson", "Jofra Archer", "Mark Wood", "Ollie Robinson",
        "Kane Williamson", "Ross Taylor", "Tom Latham", "Henry Nicholls", "BJ Watling",
        "Colin de Grandhomme", "Kyle Jamieson", "Trent Boult", "Tim Southee", "Neil Wagner",
        "Babar Azam", "Mohammad Rizwan", "Fakhar Zaman", "Imam-ul-Haq", "Azhar Ali",
        "Fawad Alam", "Faheem Ashraf", "Hasan Ali", "Shaheen Afridi", "Haris Rauf",
        "Dimuth Karunaratne", "Dinesh Chandimal", "Angelo Mathews", "Dhananjaya de Silva", "Niroshan Dickwella",
        "Dasun Shanaka", "Wanindu Hasaranga", "Dushmantha Chameera", "Lahiru Kumara", "Vishwa Fernando",
        "Tamim Iqbal", "Mushfiqur Rahim", "Mahmudullah", "Shakib Al Hasan", "Liton Das",
        "Najmul Hossain Shanto", "Mehidy Hasan", "Taskin Ahmed", "Mustafizur Rahman", "Ebadot Hossain",
        "Kraigg Brathwaite", "Shai Hope", "Roston Chase", "Jason Holder", "Kyle Mayers",
        "Jermaine Blackwood", "Joshua Da Silva", "Alzarri Joseph", "Kemar Roach", "Shannon Gabriel",
        "Dean Elgar", "Aiden Markram", "Rassie van der Dussen", "Temba Bavuma", "Quinton de Kock",
        "Kyle Verreynne", "Marco Jansen", "Keshav Maharaj", "Kagiso Rabada", "Lungi Ngidi",
        "Anrich Nortje", "Duanne Olivier", "Sarel Erwee", "Ryan Rickelton", "Heinrich Klaasen",
        "Rassie van der Dussen", "Temba Bavuma", "Quinton de Kock", "Kyle Verreynne", "Marco Jansen",
        "Keshav Maharaj", "Kagiso Rabada", "Lungi Ngidi", "Anrich Nortje", "Duanne Olivier",
        "Sarel Erwee", "Ryan Rickelton", "Heinrich Klaasen", "Rassie van der Dussen", "Temba Bavuma",
        "Quinton de Kock", "Kyle Verreynne", "Marco Jansen", "Keshav Maharaj", "Kagiso Rabada",
        "Lungi Ngidi", "Anrich Nortje", "Duanne Olivier", "Sarel Erwee", "Ryan Rickelton",
        "Heinrich Klaasen", "Rassie van der Dussen", "Temba Bavuma", "Quinton de Kock", "Kyle Verreynne",
        "Marco Jansen", "Keshav Maharaj", "Kagiso Rabada", "Lungi Ngidi", "Anrich Nortje",
        "Duanne Olivier", "Sarel Erwee", "Ryan Rickelton", "Heinrich Klaasen", "Rassie van der Dussen",
        "Temba Bavuma", "Quinton de Kock", "Kyle Verreynne", "Marco Jansen", "Keshav Maharaj",
        "Kagiso Rabada", "Lungi Ngidi", "Anrich Nortje", "Duanne Olivier", "Sarel Erwee",
        "Ryan Rickelton", "Heinrich Klaasen", "Rassie van der Dussen", "Temba Bavuma", "Quinton de Kock"
    ]
    
    for i, name in enumerate(player_names[:150], 1):
        cursor.execute('INSERT INTO Players (PlayerID, PlayerName) VALUES (?, ?)', (i, name))
    
    # Insert match statistics with realistic data generation
    for player_id in range(1, 151):
        num_matches = random.randint(10, 30)  # 10-30 matches per player for more data
        
        for match_num in range(1, num_matches + 1):
            # Better run distribution with realistic century chances
            run_chance = random.random()
            
            # For top players (first 20), give higher century chances
            if player_id <= 20:
                if run_chance < 0.08:  # 8% chance of big century (150-199)
                    runs = random.randint(150, 199)
                elif run_chance < 0.20:  # 12% chance of century (100-149)
                    runs = random.randint(100, 149)
                elif run_chance < 0.40:  # 20% chance of good score (50-99)
                    runs = random.randint(50, 99)
                elif run_chance < 0.70:  # 30% chance of decent score (20-49)
                    runs = random.randint(20, 49)
                elif run_chance < 0.90:  # 20% chance of low score (1-19)
                    runs = random.randint(1, 19)
                else:  # 10% chance of duck (0)
                    runs = 0
            else:
                # For other players, normal distribution
                if run_chance < 0.03:  # 3% chance of big century (150-199)
                    runs = random.randint(150, 199)
                elif run_chance < 0.08:  # 5% chance of century (100-149)
                    runs = random.randint(100, 149)
                elif run_chance < 0.25:  # 17% chance of good score (50-99)
                    runs = random.randint(50, 99)
                elif run_chance < 0.60:  # 35% chance of decent score (20-49)
                    runs = random.randint(20, 49)
                elif run_chance < 0.85:  # 25% chance of low score (1-19)
                    runs = random.randint(1, 19)
                else:  # 15% chance of duck (0)
                    runs = 0
            
            # Generate realistic BallsFaced based on runs (following your SQL logic)
            if runs == 0:
                balls_faced = random.randint(0, 2)  # 0 to 2 balls for a duck
            else:
                # Balls Faced is roughly (RunsScored / avg_strike_rate) * 100
                # Aim for SR between 50 and 200, so balls faced is between Runs*0.5 and Runs*2
                min_balls = max(1, runs // 2)
                max_balls = runs * 2
                balls_faced = random.randint(min_balls, max_balls)
                
                # Ensure balls faced is not ridiculously low compared to runs
                if balls_faced * 6 < runs:
                    balls_faced = (runs + 5) // 6  # At least 1 ball per 6 runs approximately
            
            is_century = 1 if runs >= 100 else 0
            
            # Distribute Fours and Sixes based on runs (following your SQL logic)
            fours = random.randint(0, runs // 8)  # Roughly 1 four for every 8 runs
            sixes = random.randint(0, runs // 15)  # Roughly 1 six for every 15 runs
            
            # Ensure Fours and Sixes don't exceed runs and are non-negative
            if fours * 4 > runs:
                fours = runs // 4
            if sixes * 6 > (runs - (fours * 4)):
                sixes = (runs - (fours * 4)) // 6
            fours = max(0, fours)
            sixes = max(0, sixes)
            
            # Assign cricket format based on balls faced and match characteristics
            # T20: Max 80 balls faced, typically 20-80 balls
            # ODI: 50-150 balls faced  
            # Test: 150+ balls faced or high scores
            if balls_faced <= 80 and runs <= 120:  # Realistic T20 scenario
                match_format = 'T20'
            elif balls_faced <= 150 and runs <= 200:  # Realistic ODI scenario
                match_format = 'ODI'
            else:  # Long innings, likely Test match
                match_format = 'Test'
            
            # Additional format adjustment based on run distribution
            if runs > 150:  # Very high scores are more likely in Tests
                match_format = 'Test'
            elif runs > 100 and balls_faced > 100:  # Centuries with high ball count = Test
                match_format = 'Test'
            
            # Assign realistic fielding position based on actual cricket field positions
            fielding_positions = [
                'Wicket Keeper', 'Slip', 'Gully', 'Third man', 'Point', 'Cover', 
                'Extra cover', 'Mid off', 'Fine leg', 'Square leg', 'Mid-wicket', 'Mid on'
            ]
            fielding_position = random.choice(fielding_positions)
            
            cursor.execute('''
                INSERT INTO MatchStats (PlayerID, MatchNumber, RunsScored, BallsFaced, Format, FieldingPosition, IsCentury, Fours, Sixes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (player_id, match_num, runs, balls_faced, match_format, fielding_position, is_century, fours, sixes))
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Create and return a database connection"""
    return sqlite3.connect('cricket_demo.db')

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/dashboard-stats')
def dashboard_stats():
    """API endpoint to get overall dashboard statistics"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM Players')
        total_players = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM MatchStats')
        total_matches = cursor.fetchone()[0]
        
        cursor.execute('SELECT SUM(RunsScored) FROM MatchStats')
        total_runs = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT COUNT(*) FROM MatchStats WHERE IsCentury = 1')
        total_centuries = cursor.fetchone()[0]
        
        cursor.execute('SELECT SUM(Fours) FROM MatchStats')
        total_fours = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT SUM(Sixes) FROM MatchStats')
        total_sixes = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return jsonify({
            'total_players': total_players,
            'total_matches': total_matches,
            'total_runs': total_runs,
            'total_centuries': total_centuries,
            'total_fours': total_fours,
            'total_sixes': total_sixes
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/players')
def get_players():
    """API endpoint to get all players"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT PlayerID, PlayerName FROM Players ORDER BY PlayerName')
        players = [{'id': row[0], 'name': row[1]} for row in cursor.fetchall()]
        
        conn.close()
        return jsonify(players)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/player-stats/<int:player_id>')
def player_stats(player_id):
    """API endpoint to get match statistics for a specific player"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get player name
        cursor.execute('SELECT PlayerName FROM Players WHERE PlayerID = ?', (player_id,))
        player_name = cursor.fetchone()[0]
        
        # Get match statistics
        cursor.execute('''
            SELECT MatchNumber, RunsScored, BallsFaced, Format, FieldingPosition, IsCentury, Fours, Sixes 
            FROM MatchStats 
            WHERE PlayerID = ? 
            ORDER BY MatchNumber
        ''', (player_id,))
        
        matches = []
        for row in cursor.fetchall():
            # Calculate strike rate for each match
            strike_rate = 0
            if row[2] > 0:  # BallsFaced > 0
                strike_rate = (row[1] / row[2]) * 100  # (RunsScored / BallsFaced) * 100
            
            matches.append({
                'match_number': row[0],
                'runs': row[1],
                'balls_faced': row[2],
                'strike_rate': round(strike_rate, 2),
                'format': row[3],
                'fielding_position': row[4],
                'is_century': bool(row[5]),
                'fours': row[6],
                'sixes': row[7]
            })
        
        # Calculate career statistics
        cursor.execute('''
            SELECT 
                SUM(RunsScored) as total_runs,
                SUM(BallsFaced) as total_balls,
                COUNT(CASE WHEN IsCentury = 1 THEN 1 END) as centuries,
                SUM(Fours) as total_fours,
                SUM(Sixes) as total_sixes,
                COUNT(*) as total_matches
            FROM MatchStats 
            WHERE PlayerID = ?
        ''', (player_id,))
        
        stats = cursor.fetchone()
        career_stats = {
            'total_runs': stats[0] or 0,
            'total_balls': stats[1] or 0,
            'centuries': stats[2] or 0,
            'total_fours': stats[3] or 0,
            'total_sixes': stats[4] or 0,
            'total_matches': stats[5] or 0
        }
        
        # Calculate career strike rate
        if career_stats['total_balls'] > 0:
            career_stats['career_strike_rate'] = round((career_stats['total_runs'] / career_stats['total_balls']) * 100, 2)
        else:
            career_stats['career_strike_rate'] = 0
        
        # Calculate fielding position statistics
        cursor.execute('''
            SELECT 
                FieldingPosition,
                SUM(RunsScored) as position_runs,
                COUNT(*) as position_matches
            FROM MatchStats 
            WHERE PlayerID = ?
            GROUP BY FieldingPosition
            ORDER BY position_runs DESC
        ''', (player_id,))
        
        fielding_stats = []
        for row in cursor.fetchall():
            fielding_stats.append({
                'position': row[0],
                'runs': row[1],
                'matches': row[2]
            })
        
        career_stats['fielding_positions'] = fielding_stats
        
        conn.close()
        
        return jsonify({
            'player_name': player_name,
            'matches': matches,
            'career_stats': career_stats
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/top-players')
def top_players():
    """API endpoint to get top players by total runs"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                p.PlayerName,
                SUM(ms.RunsScored) as total_runs,
                COUNT(*) as total_matches,
                COUNT(CASE WHEN ms.IsCentury = 1 THEN 1 END) as centuries
            FROM Players p
            JOIN MatchStats ms ON p.PlayerID = ms.PlayerID
            GROUP BY p.PlayerID, p.PlayerName
            ORDER BY total_runs DESC
            LIMIT 10
        ''')
        
        players = []
        for row in cursor.fetchall():
            players.append({
                'name': row[0],
                'total_runs': row[1],
                'total_matches': row[2],
                'centuries': row[3]
            })
        
        conn.close()
        return jsonify(players)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/performance-summary')
def get_performance_summary():
    """API endpoint to get player performance summary by format"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Simpler query that works with existing data structure
        cursor.execute('''
            SELECT 
                p.PlayerName,
                ms.Format,
                COUNT(*) as matches,
                SUM(ms.RunsScored) as total_runs,
                ROUND(AVG(ms.RunsScored), 2) as avg_runs,
                MAX(ms.RunsScored) as highest_score,
                COUNT(CASE WHEN ms.IsCentury = 1 THEN 1 END) as centuries,
                SUM(ms.Fours) as total_fours,
                SUM(ms.Sixes) as total_sixes,
                SUM(ms.BallsFaced) as total_balls
            FROM Players p
            JOIN MatchStats ms ON p.PlayerID = ms.PlayerID
            GROUP BY p.PlayerName, ms.Format
            ORDER BY p.PlayerName, ms.Format
        ''')
        
        summary_data = []
        for row in cursor.fetchall():
            # Calculate average strike rate manually
            total_runs = row[3] or 0
            total_balls = row[9] or 0
            avg_strike_rate = 0
            if total_balls > 0:
                avg_strike_rate = round((total_runs / total_balls) * 100, 2)
            
            summary_data.append({
                'player_name': row[0],
                'format': row[1],
                'matches': row[2],
                'total_runs': total_runs,
                'avg_runs': row[4] or 0,
                'highest_score': row[5] or 0,
                'centuries': row[6] or 0,
                'total_fours': row[7] or 0,
                'total_sixes': row[8] or 0,
                'avg_strike_rate': avg_strike_rate,
                'total_balls': total_balls
            })
        
        conn.close()
        return jsonify(summary_data)
    except Exception as e:
        print(f"Error in performance summary: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Create demo data if database doesn't exist
    if not os.path.exists('cricket_demo.db'):
        create_demo_data()
        print("✅ Demo database created with sample data!")
    
    print("🏏 Starting Cricket Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🔗 Database: cricket_demo.db (SQLite)")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
