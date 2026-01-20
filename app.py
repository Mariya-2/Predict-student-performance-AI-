from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import joblib
import numpy as np

app = Flask(__name__)
app.secret_key = 'secret123'

model = joblib.load('student_performance_model.pkl')

# Database connection helper
def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cur.fetchone()
        conn.close()

        if user and user['password'] == password:
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid username or password!")
    return render_template('login.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        marks = [float(request.form[f'unit{i}']) for i in range(1, 6)]

        prediction = model.predict([marks])[0]
        feedback = []
        for i, mark in enumerate(marks, 1):
            if mark < 30:
                feedback.append(f"Unit-{i}: Needs extra time and practice.")
            else:
                feedback.append(f"Unit-{i}: Good performance! Keep it up.")

        return render_template('dashboard.html', feedback=feedback, prediction=round(prediction, 2), marks=marks)

    return render_template('dashboard.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)
