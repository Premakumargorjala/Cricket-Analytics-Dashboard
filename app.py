from flask import Flask, render_template, jsonify, request
import pyodbc
import json
from datetime import datetime

app = Flask(__name__)

# Database connection configuration
DB_CONFIG = {
    'driver': '{SQL Server}',
    'server': 'localhost\\SQLEXPRESS',
    'database': 'cricketers_Runs',
    'trusted_connection': 'yes'
}

def get_db_connection():
    """Create and return a database connection"""
    conn_str = (
        f"DRIVER={DB_CONFIG['driver']};"
        f"SERVER={DB_CONFIG['server']};"
        f"DATABASE={DB_CONFIG['database']};"
        f"Trusted_Connection={DB_CONFIG['trusted_connection']};"
    )
    return pyodbc.connect(conn_str)

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/players')
def get_players():
    """API endpoint to get all players"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT PlayerID, PlayerName FROM Players ORDER BY PlayerName")
        players = [{'id': row[0], 'name': row[1]} for row in cursor.fetchall()]
        
        conn.close()
        return jsonify(players)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/player-stats/<int:player_id>')
def get_player_stats(player_id):
    """API endpoint to get match statistics for a specific player"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get player name
        cursor.execute("SELECT PlayerName FROM Players WHERE PlayerID = ?", (player_id,))
        player_name = cursor.fetchone()[0]
        
        # Get match statistics
        cursor.execute("""
            SELECT MatchNumber, RunsScored, IsCentury, Fours, Sixes
            FROM MatchStats 
            WHERE PlayerID = ?
            ORDER BY MatchNumber
        """, (player_id,))
        
        matches = []
        for row in cursor.fetchall():
            matches.append({
                'match_number': row[0],
                'runs': row[1],
                'is_century': bool(row[2]),
                'fours': row[3],
                'sixes': row[4]
            })
        
        # Get career totals
        cursor.execute("""
            SELECT 
                COUNT(*) as total_matches,
                SUM(RunsScored) as total_runs,
                COUNT(CASE WHEN IsCentury = 1 THEN 1 END) as centuries,
                SUM(Fours) as total_fours,
                SUM(Sixes) as total_sixes,
                AVG(CAST(RunsScored AS FLOAT)) as average_runs
            FROM MatchStats 
            WHERE PlayerID = ?
        """, (player_id,))
        
        career_stats = cursor.fetchone()
        
        conn.close()
        
        return jsonify({
            'player_name': player_name,
            'matches': matches,
            'career_stats': {
                'total_matches': career_stats[0],
                'total_runs': career_stats[1],
                'centuries': career_stats[2],
                'total_fours': career_stats[3],
                'total_sixes': career_stats[4],
                'average_runs': round(career_stats[5], 2) if career_stats[5] else 0
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/top-players')
def get_top_players():
    """API endpoint to get top players by total runs"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT TOP 10
                P.PlayerName,
                SUM(MS.RunsScored) AS TotalRuns,
                COUNT(CASE WHEN MS.IsCentury = 1 THEN 1 END) AS Centuries,
                COUNT(*) AS TotalMatches,
                AVG(CAST(MS.RunsScored AS FLOAT)) AS AverageRuns
            FROM Players P
            JOIN MatchStats MS ON P.PlayerID = MS.PlayerID
            GROUP BY P.PlayerName
            ORDER BY TotalRuns DESC
        """)
        
        top_players = []
        for row in cursor.fetchall():
            top_players.append({
                'name': row[0],
                'total_runs': row[1],
                'centuries': row[2],
                'total_matches': row[3],
                'average_runs': round(row[4], 2) if row[4] else 0
            })
        
        conn.close()
        return jsonify(top_players)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard-stats')
def get_dashboard_stats():
    """API endpoint to get overall dashboard statistics"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Total players
        cursor.execute("SELECT COUNT(*) FROM Players")
        total_players = cursor.fetchone()[0]
        
        # Total matches
        cursor.execute("SELECT COUNT(*) FROM MatchStats")
        total_matches = cursor.fetchone()[0]
        
        # Total runs
        cursor.execute("SELECT SUM(RunsScored) FROM MatchStats")
        total_runs = cursor.fetchone()[0] or 0
        
        # Total centuries
        cursor.execute("SELECT COUNT(*) FROM MatchStats WHERE IsCentury = 1")
        total_centuries = cursor.fetchone()[0]
        
        # Total fours and sixes
        cursor.execute("SELECT SUM(Fours), SUM(Sixes) FROM MatchStats")
        fours_sixes = cursor.fetchone()
        total_fours = fours_sixes[0] or 0
        total_sixes = fours_sixes[1] or 0
        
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

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
