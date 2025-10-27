# 💸 Enhanced Expense Tracker Web App

A comprehensive personal expense tracker built with Flask, Pandas, and Matplotlib. Track your daily expenses, categorize them, visualize spending patterns, and manage budgets efficiently.

## 🚀 Features

### Core Features

✅ **Expense Management**

- Add, Edit, and Delete expenses with full validation
- Rich form interface with category selection
- Date-based tracking with validation
- Detailed descriptions for each transaction

### 📊 **Data Visualization**

- Interactive charts (Donut, Line, Bar)
- Category-wise spending breakdown
- Cumulative spending trends over time
- Last 7 days spending analysis
- Improved chart styling with modern colors

### 💰 **Budget Management**

- Set and enforce monthly budget limits
- Real-time budget tracking
- Balance calculations
- Budget warning notifications
- Category-wise spending insights

### 📈 **Analytics Dashboard** _(NEW)_

- Comprehensive spending statistics
- Total spent, average expense, max expense
- Category-wise breakdown with visual bars
- Top 5 highest expenses
- Monthly spending trends
- Transaction count and insights

### 🔍 **Search & Filter** _(NEW)_

- Search expenses by name, category, or description
- Filter by category
- Date range filtering
- Real-time filtering results

### 📁 **Data Export** _(NEW)_

- Export all expenses to Excel format
- Timestamped file names
- One-click download

### 💅 **Enhanced UI/UX**

- Modern, responsive design
- Flash messages for user feedback
- Form validation with helpful error messages
- Empty states with helpful prompts
- Dark mode support (toggle)
- Mobile-friendly interface
- Custom CSS styling with animations
- Loading states and transitions

## 🛠️ Technical Improvements

### Backend Enhancements

- **Error Handling**: Comprehensive try-catch blocks for all operations
- **Input Validation**: Server-side validation for all form inputs
- **Flash Messages**: User-friendly notifications using Flask flash
- **Secret Key**: Secure session management
- **Modular Functions**: Separated save/load functions
- **Better Error Messages**: Descriptive error messages for debugging

### Code Quality

- **Type Safety**: Better data type handling
- **Null Checks**: Validation for missing/empty data
- **Edge Cases**: Handling of empty dataframes and missing files
- **Documentation**: Docstrings for all functions
- **Constants**: Centralized configuration in constant.py

### Chart Improvements

- **Better Styling**: Modern color schemes
- **Enhanced Labels**: Value labels on bar charts
- **Empty State Handling**: Placeholder charts when no data
- **Higher DPI**: Clearer, sharper chart images
- **Grid Lines**: Better readability
- **Custom Colors**: Consistent brand colors

## 📦 Installation

### Prerequisites

- Python 3.13.3 or higher
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**

```bash
git clone https://github.com/Lamkhadevishal/Expense-tracker.git
cd Expense-tracker
```

2. **Create virtual environment**

```bash
python -m venv venv
```

3. **Activate virtual environment**

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows CMD
.\venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

4. **Install dependencies**

```bash
pip install -r requirements.txt
```

## 🎮 Usage

### Start the Application

```bash
python app.py
```

The app will be available at: `http://127.0.0.1:5000`

### Navigation

- **Dashboard** (`/`): View overview, statistics, and charts
- **Transactions** (`/post`): View, add, edit, delete expenses
- **Analytics** (`/analytics`): Detailed spending insights
- **Budget** (`/budget`): Set and manage budget
- **Export** (`/export`): Download expenses as Excel

## 📁 Project Structure

```
Expense-tracker/
├── app.py                  # Main Flask application (Enhanced)
├── constant.py            # Configuration constants (Enhanced)
├── requirements.txt       # Python dependencies (Updated)
├── budget.txt            # Budget storage
├── Data.xlsx             # Expenses database
├── README.md             # This file (Enhanced)
├── static/
│   ├── css/
│   │   └── style.css    # Custom CSS (NEW)
│   └── images/          # Generated charts
│       ├── donut.png
│       ├── line.png
│       └── bar.png
├── templates/
│   ├── index.html       # Dashboard (Enhanced)
│   ├── expenses.html    # Transaction management (Enhanced)
│   ├── edit_expense.html # Edit form (Enhanced)
│   ├── budget.html      # Budget management
│   ├── analytics.html   # Analytics dashboard (NEW)
│   └── calendar.html    # Calendar view
└── venv/                # Virtual environment
```

## 🆕 New Features Summary

1. **Analytics Dashboard**: Complete spending analysis with charts and statistics
2. **Search Functionality**: Find expenses quickly by keyword
3. **Category Filtering**: Filter expenses by category
4. **Data Export**: Download all expenses in Excel format
5. **Flash Messages**: Instant feedback for all actions
6. **Form Validation**: Client and server-side validation
7. **Better Error Handling**: Graceful error messages
8. **Enhanced Charts**: Modern, professional visualizations
9. **Responsive Design**: Works on all devices
10. **Custom CSS**: Professional styling with animations

## 🎨 Color Scheme

- Primary: `#007bff` (Blue)
- Secondary: `#00bcd4` (Cyan)
- Success: `#28a745` (Green)
- Danger: `#dc3545` (Red)
- Warning: `#ffc107` (Yellow)

## 🔧 Configuration

Edit `constant.py` to customize:

- Data file location
- Budget file location
- Default categories
- Currency symbol
- Chart colors

## 📊 Technologies Used

- **Backend**: Flask 2.3.3
- **Data Processing**: Pandas 2.3.3
- **Visualization**: Matplotlib 3.10.7
- **Excel Support**: openpyxl 3.1.2
- **Frontend**: Bootstrap 5.3.0, Font Awesome 6.5.0
- **Charts**: Matplotlib with custom styling

## 🐛 Bug Fixes

- Fixed budget calculation logic
- Improved date validation
- Fixed chart generation for empty data
- Better handling of missing files
- Corrected form submission errors
- Fixed category capitalization

## 🚀 Performance Improvements

- Optimized data loading
- Efficient chart generation
- Reduced redundant operations
- Better memory management
- Faster page load times

## 📝 Future Enhancements

- [ ] User authentication
- [ ] Multiple user support
- [ ] Recurring expenses
- [ ] Budget alerts via email
- [ ] Mobile app
- [ ] Import from CSV/Excel
- [ ] Receipt photo uploads
- [ ] Multi-currency support
- [ ] API endpoints
- [ ] Scheduled reports

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## � License

This project is open source and available under the MIT License.

## 👨‍💻 Developer

**Rohan Chougule**

- GitHub: [@Lamkhadevishal](https://github.com/Lamkhadevishal)

## 🙏 Acknowledgments

- Flask documentation
- Bootstrap team
- Font Awesome icons
- Matplotlib community
- Pandas development team

---

**Version**: 2.0 (Enhanced)  
**Last Updated**: October 27, 2025  
**Status**: ✅ Production Ready
