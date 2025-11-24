import sqlite3
import pandas as pd
import os

DB_NAME = 'payroll.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    with conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS nyc_payroll (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fiscal_year INTEGER,
                payroll_number INTEGER,
                agency_name TEXT,
                last_name TEXT,
                first_name TEXT,
                mid_init TEXT,
                agency_start_date TEXT,
                work_location_borough TEXT,
                title_description TEXT,
                leave_status_as_of_july_31 TEXT,
                base_salary REAL,
                pay_basis TEXT,
                regular_hours REAL,
                regular_gross_paid REAL,
                ot_hours REAL,
                total_ot_paid REAL,
                total_other_pay REAL
            )
        ''')
    conn.close()

def import_csv_to_db(csv_path):
    if not os.path.exists(csv_path):
        print(f"Error: File {csv_path} not found.")
        return

    conn = get_db_connection()
    
    # Read CSV using pandas for easier handling of types and headers
    # The CSV headers match our schema mostly, but we need to map them or ensure they align
    # CSV headers: fiscal_year,payroll_number,agency_name,last_name,first_name,mid_init,agency_start_date,work_location_borough,title_description,leave_status_as_of_july_31,base_salary,pay_basis,regular_hours,regular_gross_paid,ot_hours,total_ot_paid,total_other_pay
    
    try:
        df = pd.read_csv(csv_path)
        
        # Clean up column names to match our DB schema (lowercase, underscores)
        # The CSV headers seem to be already in snake_case based on the view_file output, but let's be safe.
        # Actually, looking at view_file output: "fiscal_year","payroll_number", ... they are already perfect.
        
        # Write to SQL
        df.to_sql('nyc_payroll', conn, if_exists='append', index=False)
        print(f"Successfully imported {len(df)} rows from {csv_path}")
        
    except Exception as e:
        print(f"Error importing CSV: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    init_db()
    # For testing purposes, you can uncomment the line below to import data immediately
    # import_csv_to_db('k397-673e.csv')
