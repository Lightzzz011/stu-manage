from flask import Flask, render_template, request, redirect
import sqlite3
import database  

app = Flask(__name__)  
database.create_table()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        marks = request.form['marks']

        conn = sqlite3.connect('students.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO students (name, roll, marks) VALUES (?, ?, ?)',
                       (name, roll, marks))
        conn.commit()
        conn.close()

        return redirect('/view')
    return render_template('add.html')

@app.route('/view')
def view_students():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM students')
    data = cursor.fetchall()
    conn.close()
    return render_template('view.html', students=data)

if __name__ == "__main__":  
    app.run(debug=True, host="0.0.0.0", port=8000)
