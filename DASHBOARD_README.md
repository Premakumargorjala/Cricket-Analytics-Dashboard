# 🏏 Cricket Analytics Dashboard

A beautiful, interactive web dashboard for analyzing cricket player performance data with real-time charts and statistics.

## ✨ Features

### 📊 **Interactive Dashboard**
- **Real-time Statistics**: Live database connection showing total players, matches, runs, centuries, fours, and sixes
- **Player Selection**: Dropdown menu to select any player for detailed analysis
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices

### 📈 **Advanced Visualizations**
- **Runs Progression Chart**: Line chart showing match-by-match runs with century highlights
- **Performance Metrics**: Doughnut chart displaying runs distribution (fours, sixes, other runs)
- **Interactive Charts**: Hover effects, tooltips, and dynamic updates

### 🏆 **Player Analysis**
- **Career Statistics**: Total runs, matches, centuries, average runs
- **Match Details Table**: Complete match-by-match breakdown
- **Top Players Ranking**: Real-time leaderboard of top 10 players

### 🎨 **Modern UI/UX**
- **Glassmorphism Design**: Beautiful glass-like cards with backdrop blur effects
- **Gradient Backgrounds**: Eye-catching color schemes
- **Smooth Animations**: Hover effects and transitions
- **Professional Icons**: Font Awesome icons throughout the interface

## 🚀 Quick Start

### Option 1: Demo Version (Recommended for Python 3.13)

The demo version uses SQLite and works perfectly with Python 3.13:

```bash
# Install Flask
pip install Flask==2.3.3

# Run the demo dashboard
python app_simple.py
```

**Features of Demo Version:**
- ✅ **Python 3.13 Compatible**
- ✅ **No External Dependencies** (except Flask)
- ✅ **Auto-creates Sample Data**
- ✅ **Same Beautiful UI**
- ✅ **All Interactive Features**

### Option 2: Full SQL Server Version

For connecting to your actual SQL Server database:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the dashboard
python app.py
```

## 📱 Dashboard Interface

### **Top Section - Overview Statistics**
- **Total Players**: Number of cricketers in database
- **Total Matches**: All matches played
- **Total Runs**: Combined runs scored
- **Centuries**: Total centuries scored
- **Fours**: Total boundaries hit
- **Sixes**: Total sixes hit

### **Player Selection**
- **Dropdown Menu**: Select any player from the database
- **Player Info**: Shows selected player's career runs and centuries
- **Dynamic Updates**: All charts and tables update instantly

### **Main Charts**
1. **Runs Progression Chart** (Left)
   - Line chart showing runs vs match number
   - Century matches highlighted with special markers
   - Interactive tooltips with match details

2. **Performance Metrics** (Right)
   - Doughnut chart showing runs distribution
   - Fours (4s), Sixes (6s), and Other Runs
   - Percentage breakdown on hover

### **Bottom Section**
1. **Match Details Table** (Left)
   - Complete match-by-match breakdown
   - Runs, fours, sixes for each match
   - Century badges for 100+ scores

2. **Top 10 Players** (Right)
   - Real-time leaderboard
   - Total runs and centuries
   - Match count for each player

## 🔧 Technical Details

### **Frontend Technologies**
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with CSS Grid and Flexbox
- **JavaScript (ES6+)**: Interactive functionality
- **Bootstrap 5**: Responsive framework
- **Chart.js**: Beautiful, interactive charts
- **Font Awesome**: Professional icons

### **Backend Technologies**
- **Flask**: Lightweight Python web framework
- **SQLite/SQL Server**: Database connectivity
- **RESTful APIs**: Clean API endpoints
- **JSON**: Data exchange format

### **API Endpoints**
- `GET /api/players` - Get all players
- `GET /api/player-stats/<id>` - Get player statistics
- `GET /api/top-players` - Get top 10 players
- `GET /api/dashboard-stats` - Get overall statistics

## 🎯 Key Features Explained

### **Interactive Line Chart**
- **X-axis**: Match numbers (1, 2, 3, ...)
- **Y-axis**: Runs scored (0-200)
- **Special Points**: Century matches highlighted with larger, golden markers
- **Tooltips**: Show match details and century notifications

### **Performance Metrics Chart**
- **Fours (4s)**: Green segment showing runs from boundaries
- **Sixes (6s)**: Orange segment showing runs from sixes
- **Other Runs**: Gray segment showing remaining runs
- **Percentages**: Calculated automatically and shown on hover

### **Real-time Updates**
- **Instant Loading**: No page refreshes needed
- **Dynamic Charts**: Charts update when player selection changes
- **Live Data**: All statistics pulled from database in real-time

## 🛠️ Customization

### **Changing Colors**
Edit the CSS variables in `templates/index.html`:

```css
:root {
    --primary-color: #1e3a8a;    /* Main blue */
    --secondary-color: #3b82f6;  /* Light blue */
    --accent-color: #f59e0b;     /* Orange */
    --success-color: #10b981;    /* Green */
    --danger-color: #ef4444;     /* Red */
}
```

### **Adding New Charts**
1. Add new canvas element in HTML
2. Create new Chart.js instance in JavaScript
3. Add corresponding API endpoint in Flask

### **Database Connection**
To connect to your SQL Server database:

1. Update `DB_CONFIG` in `app.py`
2. Ensure SQL Server is running
3. Install pyodbc: `pip install pyodbc`

## 📊 Sample Data

The demo version includes:
- **10 Famous Players**: Virat Kohli, Rohit Sharma, Kane Williamson, etc.
- **8-15 Matches per Player**: Realistic match counts
- **0-180 Runs per Match**: Varied performance data
- **Century Detection**: Automatic century flagging
- **Boundary Statistics**: Fours and sixes data

## 🔍 Troubleshooting

### **Common Issues**

1. **Port Already in Use**
   ```bash
   # Change port in app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Database Connection Error**
   - Check SQL Server is running
   - Verify connection string
   - Ensure database exists

3. **Python 3.13 Compatibility**
   - Use `app_simple.py` for demo version
   - SQLite works with all Python versions

### **Performance Tips**
- **Large Datasets**: Consider pagination for match tables
- **Caching**: Add Redis for frequently accessed data
- **CDN**: Use CDN for static assets in production

## 🚀 Deployment

### **Local Development**
```bash
python app_simple.py
# Visit http://localhost:5000
```

### **Production Deployment**
1. **WSGI Server**: Use Gunicorn or uWSGI
2. **Reverse Proxy**: Nginx for static files
3. **Environment Variables**: Set production config
4. **SSL Certificate**: HTTPS for security

## 📈 Future Enhancements

- **Player Comparison**: Side-by-side player analysis
- **Season Filtering**: Filter by tournament/season
- **Export Features**: PDF/Excel report generation
- **Real-time Updates**: WebSocket for live data
- **Mobile App**: React Native companion app

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Add your improvements
4. Submit pull request

## 📄 License

This project is open source and available under the MIT License.

---

**🎉 Enjoy exploring cricket data with this beautiful, interactive dashboard!**
