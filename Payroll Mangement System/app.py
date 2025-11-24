from flask import Flask, render_template, request, jsonify
import db_utils
import sqlite3
import os

app = Flask(__name__)

# Initialize DB on start
if not os.path.exists(db_utils.DB_NAME):
    db_utils.init_db()
    # Auto-import if CSV exists and DB was just created
    if os.path.exists('k397-673e.csv'):
        print("Initializing database with CSV data...")
        db_utils.import_csv_to_db('k397-673e.csv')

@app.route('/')
def index():
    conn = db_utils.get_db_connection()
    
    # Summary Stats
    total_employees = conn.execute('SELECT COUNT(*) FROM nyc_payroll').fetchone()[0]
    total_salary = conn.execute('SELECT SUM(base_salary) FROM nyc_payroll').fetchone()[0]
    avg_salary = conn.execute('SELECT AVG(base_salary) FROM nyc_payroll').fetchone()[0]
    
    conn.close()
    
    return render_template('index.html', 
                           total_employees=total_employees, 
                           total_salary=total_salary, 
                           avg_salary=avg_salary)

@app.route('/employees')
def employees():
    conn = db_utils.get_db_connection()
    search = request.args.get('search', '')
    
    if search:
        query = "SELECT * FROM nyc_payroll WHERE last_name LIKE ? OR first_name LIKE ? LIMIT 100"
        employees = conn.execute(query, (f'%{search}%', f'%{search}%')).fetchall()
    else:
        employees = conn.execute('SELECT * FROM nyc_payroll LIMIT 50').fetchall()
    
    conn.close()
    return render_template('employees.html', employees=employees, search=search)

@app.route('/analysis')
def analysis():
    conn = db_utils.get_db_connection()
    
    # Example Analysis: Top 5 Agencies by Total Payroll
    agency_payroll = conn.execute('''
        SELECT agency_name, SUM(base_salary) as total_payroll 
        FROM nyc_payroll 
        GROUP BY agency_name 
        ORDER BY total_payroll DESC 
        LIMIT 5
    ''').fetchall()
    
    # Example Analysis: Overtime Analysis
    ot_analysis = conn.execute('''
        SELECT agency_name, SUM(total_ot_paid) as total_ot
        FROM nyc_payroll
        GROUP BY agency_name
        ORDER BY total_ot DESC
        LIMIT 5
    ''').fetchall()
    
    conn.close()
    return render_template('analysis.html', agency_payroll=agency_payroll, ot_analysis=ot_analysis)

if __name__ == '__main__':
    import os
    # Ensure DB is initialized
    if not os.path.exists(db_utils.DB_NAME):
        db_utils.init_db()
        if os.path.exists('k397-673e.csv'):
            db_utils.import_csv_to_db('k397-673e.csv')
            
    app.run(debug=True)
