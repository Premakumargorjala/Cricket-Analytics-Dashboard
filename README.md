# 🏏 Cricket Analytics Dashboard

A comprehensive, interactive cricket analytics dashboard built with Flask, SQLite, and modern web technologies. This dashboard provides detailed insights into player performance across different formats with beautiful visualizations.

## ✨ Features

### 📊 **Interactive Dashboard**
- **Real-time Statistics**: Live dashboard with total players, matches, runs, centuries, fours, and sixes
- **Player Selection**: Dropdown menu to select and analyze individual players
- **Top Players List**: Real-time ranking of top performers

### 📈 **Advanced Visualizations**
- **Runs Progression Chart**: Dual-axis chart showing individual match runs and cumulative runs
- **Performance Metrics**: Pie chart displaying boundary analysis (fours vs sixes vs other runs)
- **Scoring Area Analysis**: Fielding position breakdown showing where players score consistently
- **Individual Match Charts**: Detailed breakdown for each player's matches

### 🎯 **Comprehensive Analytics**
- **Format-wise Analysis**: Performance breakdown across T20, ODI, and Test formats
- **Career Statistics**: Total runs, centuries, strike rate, and boundary analysis
- **Match Details**: Complete match-by-match breakdown with format, position, and statistics
- **Performance Summary Table**: Comprehensive overview of all players across formats

### 🎨 **Modern UI/UX**
- **Futuristic Design**: Dark theme with glowing effects and gradients
- **Responsive Layout**: Works seamlessly on desktop, tablet, and mobile
- **Interactive Elements**: Hover effects, animations, and smooth transitions
- **Professional Styling**: Bootstrap 5 with custom CSS animations

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Flask framework

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Premakumargorjala/Cricket-Analytics-Dashboard.git
   cd Cricket-Analytics-Dashboard
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements_demo.txt
   ```

3. **Run the application**
   ```bash
   python app_simple.py
   ```

4. **Access the dashboard**
   - Open your browser and go to `http://localhost:5000`
   - The dashboard will automatically create sample data on first run

## 📁 Project Structure

```
Cricket-Analytics-Dashboard/
├── app_simple.py              # Main Flask application
├── templates/
│   └── index.html            # Dashboard frontend
├── requirements_demo.txt      # Python dependencies
├── README.md                 # Project documentation
├── .gitignore               # Git ignore rules
└── cricket_demo.db          # SQLite database (auto-generated)
```

## 🛠️ Technical Stack

### Backend
- **Flask**: Python web framework
- **SQLite**: Lightweight database for demo data
- **Python 3.13+**: Modern Python features

### Frontend
- **HTML5/CSS3**: Modern web standards
- **JavaScript (ES6+)**: Interactive functionality
- **Bootstrap 5**: Responsive UI framework
- **Chart.js**: Interactive data visualizations
- **Font Awesome**: Icon library

### Database Schema
- **Players Table**: Player information
- **MatchStats Table**: Match-wise statistics with format and fielding position data

## 📊 Dashboard Features

### 1. **Overview Statistics**
- Total players, matches, runs, centuries
- Real-time boundary statistics (fours and sixes)

### 2. **Player Analysis**
- Individual player performance breakdown
- Career statistics and achievements
- Match-by-match analysis

### 3. **Visual Analytics**
- **Runs Progression**: Line chart with dual Y-axes
- **Performance Metrics**: Pie chart with boundary analysis
- **Scoring Areas**: Fielding position analysis
- **Individual Matches**: Mini charts for each match

### 4. **Format-wise Performance**
- T20, ODI, and Test format breakdowns
- Format-specific statistics and trends
- Performance comparison across formats

## 🎨 Design Features

### Visual Elements
- **Dark Theme**: Professional dark background with purple/blue gradients
- **Glowing Effects**: Text shadows and border glows
- **Animated Elements**: Smooth transitions and hover effects
- **Color-coded Formats**: T20 (red), ODI (blue), Test (green)

### Interactive Features
- **Hover Effects**: Enhanced table rows and chart elements
- **Responsive Design**: Adapts to different screen sizes
- **Real-time Updates**: Dynamic data loading and updates

## 🔧 Configuration

### Database Setup
The application automatically creates a demo SQLite database with:
- 150 sample players
- Realistic match statistics
- Format assignments (T20/ODI/Test)
- Fielding position data

### Customization
- Modify `app_simple.py` to change data generation logic
- Update `templates/index.html` for UI changes
- Adjust CSS variables in the HTML for theme customization

## 📈 Sample Data

The dashboard includes realistic cricket data with:
- **Top Players**: Enhanced century chances for star players
- **Format Distribution**: Realistic T20, ODI, and Test assignments
- **Fielding Positions**: 12 different cricket field positions
- **Boundary Analysis**: Realistic fours and sixes distribution

## 🌟 Key Highlights

1. **No External Dependencies**: Self-contained with SQLite database
2. **Python 3.13 Compatible**: Uses modern Python features
3. **Production Ready**: Clean code structure and error handling
4. **Extensible**: Easy to add new features and visualizations
5. **Mobile Friendly**: Responsive design for all devices

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Submitting pull requests
- Improving documentation

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Premakumar Gorjala**
- GitHub: [@Premakumargorjala](https://github.com/Premakumargorjala)
- Project: [Cricket Analytics Dashboard](https://github.com/Premakumargorjala/Cricket-Analytics-Dashboard)

---

⭐ **Star this repository if you find it helpful!**
