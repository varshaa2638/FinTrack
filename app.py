from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)

# Initialize the database
def init_db():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            category TEXT,
            amount REAL
        )
    ''')
    conn.commit()
    conn.close()

# Home route – display all expenses
@app.route('/')
def index():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('SELECT * FROM expenses ORDER BY date DESC')
    expenses = c.fetchall()
    conn.close()
    return render_template('index.html', expenses=expenses)

# Add expense
@app.route('/add', methods=['POST'])
def add_expense():
    date = request.form['date']
    category = request.form['category']
    amount = float(request.form['amount'])

    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)',
              (date, category, amount))
    conn.commit()
    conn.close()
    return redirect('/')

# Delete expense
@app.route('/delete/<int:id>', methods=['POST'])
def delete_expense(id):
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('DELETE FROM expenses WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Chart.js data – total by date
@app.route('/data')
def chart_data():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('SELECT date, SUM(amount) FROM expenses GROUP BY date')
    result = c.fetchall()
    conn.close()
    return jsonify(result)

# Pie chart data – total by category
@app.route('/category-data')
def category_data():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('SELECT category, SUM(amount) FROM expenses GROUP BY category')
    result = c.fetchall()
    conn.close()
    return jsonify(result)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
