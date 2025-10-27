from flask import Flask, render_template, request, redirect, url_for, flash, send_file, jsonify
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
import json
from datetime import datetime, timedelta
from constant import *
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # For flash messages
DATA_FILE = DATA_FILE
BUDGET_FILE = BUDGET_FILE

def set_budget(amount):
    """Set the budget amount in the budget file"""
    try:
        with open(BUDGET_FILE, 'w') as f:
            f.write(str(amount))
        return True
    except Exception as e:
        print(f"Error setting budget: {e}")
        return False

def get_budget():
    """Get the current budget amount"""
    try:
        if os.path.exists(BUDGET_FILE):
            with open(BUDGET_FILE, 'r') as f:
                content = f.read().strip()
                if content:
                    return float(content)
    except Exception as e:
        print(f"Error reading budget: {e}")
    return 0.0



def load_expenses_from_excel():
    """Load expenses from Excel file with error handling"""
    try:
        if os.path.exists(DATA_FILE):
            df = pd.read_excel(DATA_FILE, engine="openpyxl")
            df.columns = df.columns.astype(str).str.lower()
            # Ensure all required columns exist
            required_columns = ['id', 'date', 'name', 'category', 'amount', 'description']
            for col in required_columns:
                if col not in df.columns:
                    df[col] = ''
            return df[required_columns]
    except Exception as e:
        print(f"Error loading expenses: {e}")
    return pd.DataFrame(columns=['id', 'date', 'name', 'category', 'amount', 'description'])

def save_expenses_to_excel(df):
    """Save expenses to Excel file with error handling"""
    try:
        df = df[['id', 'date', 'name', 'category', 'amount', 'description']]
        df.to_excel(DATA_FILE, index=False, engine='openpyxl')
        return True
    except Exception as e:
        print(f"Error saving expenses: {e}")
        return False

@app.route('/')
def homepage():
    """Homepage with dashboard and charts"""
    try:
        df = load_expenses_from_excel()
        expenses = df.to_dict(orient='records')
        generate_charts(expenses)
        
        total_spent = sum(float(e['amount']) for e in expenses)
        budget = get_budget()
        balance = budget - total_spent
        
        # Calculate statistics
        stats = {
            'total_transactions': len(expenses),
            'total_spent': total_spent,
            'budget': budget,
            'balance': balance,
            'budget_percentage': (total_spent / budget * 100) if budget > 0 else 0
        }
        
        # Get recent expenses (last 5)
        recent_expenses = expenses[-5:] if expenses else []
        
        return render_template('index.html', 
                             stats=stats,
                             recent_expenses=recent_expenses,
                             total_balance=total_spent)
    except Exception as e:
        flash(f'Error loading dashboard: {str(e)}', 'danger')
        return render_template('index.html', 
                             stats={'total_transactions': 0, 'total_spent': 0, 'budget': 0, 'balance': 0, 'budget_percentage': 0},
                             recent_expenses=[],
                             total_balance=0)

@app.route('/post')
def transaction():
    """Display all transactions with filtering"""
    try:
        df = load_expenses_from_excel()
        
        # Get filter parameters
        category_filter = request.args.get('category', '')
        date_from = request.args.get('date_from', '')
        date_to = request.args.get('date_to', '')
        
        # Apply filters
        if category_filter and category_filter != 'All':
            df = df[df['category'].str.lower() == category_filter.lower()]
        
        if date_from:
            df = df[pd.to_datetime(df['date']) >= pd.to_datetime(date_from)]
        
        if date_to:
            df = df[pd.to_datetime(df['date']) <= pd.to_datetime(date_to)]
        
        expenses = df.to_dict(orient='records')
        
        # Get unique categories for filter dropdown
        all_df = load_expenses_from_excel()
        categories = sorted(all_df['category'].unique().tolist()) if not all_df.empty else []
        
        return render_template('expenses.html', 
                             expenses=expenses, 
                             categories=categories,
                             selected_category=category_filter)
    except Exception as e:
        flash(f'Error loading transactions: {str(e)}', 'danger')
        return render_template('expenses.html', expenses=[], categories=[])
@app.route('/add', methods=['POST'])
def add_expense():
    """Add a new expense with validation"""
    try:
        df = load_expenses_from_excel()
        date = request.form.get('date')
        name = request.form.get('name', '').strip()
        category = request.form.get('category', '').strip()
        amount_str = request.form.get('amount', '').strip()
        description = request.form.get('description', 'No description provided').strip()

        # Validation
        if not date or not name or not category or not amount_str:
            flash('❌ All fields except description are required.', 'warning')
            return redirect(url_for('transaction'))

        try:
            amount = float(amount_str)
            if amount <= 0:
                flash('❌ Amount must be greater than zero.', 'warning')
                return redirect(url_for('transaction'))
        except ValueError:
            flash('❌ Please enter a valid amount.', 'warning')
            return redirect(url_for('transaction'))

        # Validate date
        try:
            datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            flash('❌ Please enter a valid date.', 'warning')
            return redirect(url_for('transaction'))

        # Check budget
        budget = get_budget()
        total_spent = df['amount'].sum()

        if budget > 0 and (total_spent + amount) > budget:
            flash("🚨 Warning! This expense will exceed your budget limit.", 'danger')
            return redirect(url_for('transaction'))

        # Add the new entry
        new_id = int(df['id'].max()) + 1 if not df.empty and df['id'].max() > 0 else 1
        new_entry = pd.DataFrame([{
            'id': new_id,
            'date': date,
            'name': name,
            'category': category.title(),
            'amount': amount,
            'description': description
        }])

        df = pd.concat([df, new_entry], ignore_index=True)
        
        if save_expenses_to_excel(df):
            flash(f'✅ Expense "{name}" added successfully!', 'success')
        else:
            flash('❌ Error saving expense. Please try again.', 'danger')
            
    except Exception as e:
        flash(f'❌ Error adding expense: {str(e)}', 'danger')
    
    return redirect(url_for('transaction'))



@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    """Edit an existing expense"""
    try:
        df = load_expenses_from_excel()
        
        if request.method == 'POST':
            # Get form data
            date = request.form.get('date')
            name = request.form.get('name', '').strip()
            category = request.form.get('category', '').strip()
            amount_str = request.form.get('amount', '').strip()
            description = request.form.get('description', '').strip()
            
            # Validation
            if not all([date, name, category, amount_str]):
                flash('❌ All fields are required.', 'warning')
                return redirect(url_for('edit_expense', id=id))
            
            try:
                amount = float(amount_str)
                if amount <= 0:
                    flash('❌ Amount must be greater than zero.', 'warning')
                    return redirect(url_for('edit_expense', id=id))
            except ValueError:
                flash('❌ Please enter a valid amount.', 'warning')
                return redirect(url_for('edit_expense', id=id))
            
            # Update the record
            df.loc[df['id'] == id, ['date', 'name', 'category', 'amount', 'description']] = [
                date, name, category.title(), amount, description
            ]
            
            if save_expenses_to_excel(df):
                flash(f'✅ Expense "{name}" updated successfully!', 'success')
            else:
                flash('❌ Error updating expense.', 'danger')
            
            return redirect(url_for('transaction'))
        else:
            # GET request - show edit form
            expense = df.loc[df['id'] == id].to_dict('records')
            if not expense:
                flash('❌ Expense not found.', 'danger')
                return redirect(url_for('transaction'))
            return render_template('edit_expense.html', expense=expense[0])
    except Exception as e:
        flash(f'❌ Error editing expense: {str(e)}', 'danger')
        return redirect(url_for('transaction'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete_expense(id):
    """Delete an expense"""
    try:
        df = load_expenses_from_excel()
        expense_name = df.loc[df['id'] == id, 'name'].values[0] if id in df['id'].values else 'Item'
        df = df[df['id'] != id]
        
        if save_expenses_to_excel(df):
            flash(f'✅ "{expense_name}" deleted successfully!', 'success')
        else:
            flash('❌ Error deleting expense.', 'danger')
    except Exception as e:
        flash(f'❌ Error: {str(e)}', 'danger')
    
    return redirect(url_for('transaction'))
@app.route('/budget')
def budget_page():
    """Budget management page"""
    try:
        df = load_expenses_from_excel()
        expenses = df.to_dict(orient='records')
        total_spent = sum(float(e['amount']) for e in expenses)
        budget = get_budget()
        balance = budget - total_spent
        
        # Calculate category-wise spending
        category_spending = {}
        if not df.empty:
            category_spending = df.groupby('category')['amount'].sum().to_dict()
        
        return render_template(
            'budget.html',
            budget=budget,
            balance=balance,
            total_spent=total_spent,
            expenses=expenses,
            category_spending=category_spending
        )
    except Exception as e:
        flash(f'Error loading budget page: {str(e)}', 'danger')
        return render_template('budget.html', budget=0, balance=0, total_spent=0, expenses=[], category_spending={})
    
@app.route('/set_budget', methods=['POST'])
def set_budget_route():
    """Set or update budget"""
    try:
        amount_str = request.form.get('budget', '').strip()

        if not amount_str:
            flash("❌ Budget amount cannot be empty.", 'warning')
            return redirect(url_for('budget_page'))

        try:
            amount = float(amount_str)
            if amount < 0:
                flash("❌ Budget amount cannot be negative.", 'warning')
                return redirect(url_for('budget_page'))
                
            if set_budget(amount):
                flash(f"✅ Budget set to ₹{amount:.2f} successfully!", 'success')
            else:
                flash("❌ Error setting budget. Please try again.", 'danger')
        except ValueError:
            flash("❌ Invalid budget amount. Please enter a number.", 'warning')
    except Exception as e:
        flash(f"❌ Error: {str(e)}", 'danger')
    
    return redirect(url_for('budget_page'))

@app.route('/analytics')
def analytics():
    """Analytics page with detailed insights"""
    try:
        df = load_expenses_from_excel()
        
        if df.empty:
            return render_template('analytics.html', 
                                 has_data=False,
                                 analytics_data={})
        
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')
        
        # Calculate analytics
        analytics_data = {
            'total_spent': df['amount'].sum(),
            'average_expense': df['amount'].mean(),
            'max_expense': df['amount'].max(),
            'min_expense': df['amount'].min(),
            'total_transactions': len(df),
            'category_breakdown': df.groupby('category')['amount'].sum().to_dict(),
            'monthly_spending': df.groupby('month')['amount'].sum().to_dict(),
            'top_expenses': df.nlargest(5, 'amount').to_dict('records'),
            'avg_by_category': df.groupby('category')['amount'].mean().to_dict()
        }
        
        # Convert Period to string for JSON serialization
        analytics_data['monthly_spending'] = {str(k): v for k, v in analytics_data['monthly_spending'].items()}
        
        return render_template('analytics.html', 
                             has_data=True,
                             analytics_data=analytics_data)
    except Exception as e:
        flash(f'Error loading analytics: {str(e)}', 'danger')
        return render_template('analytics.html', has_data=False, analytics_data={})

@app.route('/export')
def export_data():
    """Export expenses to Excel"""
    try:
        if os.path.exists(DATA_FILE):
            return send_file(DATA_FILE, 
                           as_attachment=True,
                           download_name=f'expenses_export_{datetime.now().strftime("%Y%m%d")}.xlsx')
        else:
            flash('❌ No data to export.', 'warning')
            return redirect(url_for('transaction'))
    except Exception as e:
        flash(f'❌ Error exporting data: {str(e)}', 'danger')
        return redirect(url_for('transaction'))

@app.route('/search')
def search():
    """Search expenses"""
    try:
        query = request.args.get('q', '').strip().lower()
        df = load_expenses_from_excel()
        
        if query:
            mask = (df['name'].str.lower().str.contains(query, na=False) |
                   df['description'].str.lower().str.contains(query, na=False) |
                   df['category'].str.lower().str.contains(query, na=False))
            df = df[mask]
        
        expenses = df.to_dict(orient='records')
        categories = sorted(load_expenses_from_excel()['category'].unique().tolist()) if not load_expenses_from_excel().empty else []
        
        return render_template('expenses.html', 
                             expenses=expenses, 
                             categories=categories,
                             search_query=query)
    except Exception as e:
        flash(f'Error searching: {str(e)}', 'danger')
        return redirect(url_for('transaction'))


def generate_charts(expenses):
    """Generate visualization charts with improved styling"""
    try:
        os.makedirs("static/images", exist_ok=True)
        df = pd.DataFrame(expenses)

        if df.empty:
            # Create placeholder charts
            for chart_name in ['donut.png', 'line.png', 'bar.png']:
                plt.figure(figsize=(6, 4))
                plt.text(0.5, 0.5, 'No data available', 
                        ha='center', va='center', fontsize=14)
                plt.axis('off')
                plt.savefig(f'static/images/{chart_name}', bbox_inches='tight', dpi=100)
                plt.close()
            return

        df.columns = df.columns.astype(str).str.lower()
        df['date'] = pd.to_datetime(df['date'])

        # Set style
        plt.style.use('seaborn-v0_8-darkgrid')
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F']

        # Donut Chart - Category Distribution
        plt.figure(figsize=(6, 6))
        category_data = df.groupby('category')['amount'].sum()
        wedges, texts, autotexts = plt.pie(category_data, 
                                           labels=category_data.index,
                                           autopct='%1.1f%%', 
                                           startangle=90, 
                                           colors=colors,
                                           wedgeprops=dict(width=0.4, edgecolor='white'))
        plt.title('Expenses by Category', fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig('static/images/donut.png', bbox_inches='tight', dpi=100)
        plt.close()

        # Line Chart - Cumulative Expenses
        df_sorted = df.sort_values('date')
        df_sorted['cumulative'] = df_sorted['amount'].cumsum()
        plt.figure(figsize=(8, 5))
        plt.plot(df_sorted['date'], df_sorted['cumulative'], 
                marker='o', linestyle='-', color='#45B7D1', linewidth=2, markersize=6)
        plt.title('Cumulative Expenses Over Time', fontsize=14, fontweight='bold', pad=15)
        plt.xlabel('Date', fontsize=11)
        plt.ylabel('Total Spent (₹)', fontsize=11)
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('static/images/line.png', bbox_inches='tight', dpi=100)
        plt.close()

        # Bar Chart - Last 7 Days
        recent = df[df['date'] >= df['date'].max() - pd.Timedelta(days=6)]
        if not recent.empty:
            bar_data = recent.groupby(recent['date'].dt.strftime('%b %d'))['amount'].sum()
            plt.figure(figsize=(8, 5))
            bars = plt.bar(range(len(bar_data)), bar_data.values, color='#4ECDC4', edgecolor='white', linewidth=1.5)
            plt.xticks(range(len(bar_data)), bar_data.index, rotation=45, ha='right')
            plt.title('Expenses in Last 7 Days', fontsize=14, fontweight='bold', pad=15)
            plt.ylabel('Amount (₹)', fontsize=11)
            plt.grid(True, alpha=0.3, axis='y')
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'₹{height:.0f}',
                        ha='center', va='bottom', fontsize=9)
            
            plt.tight_layout()
            plt.savefig('static/images/bar.png', bbox_inches='tight', dpi=100)
            plt.close()
    except Exception as e:
        print(f"Error generating charts: {e}")

if __name__ == '__main__':
    app.run(debug=True)
