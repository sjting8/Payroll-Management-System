import sqlite3
import pandas as pd
import db_utils

conn = db_utils.get_db_connection()
try:
    count = conn.execute('SELECT COUNT(*) FROM nyc_payroll').fetchone()[0]
    print(f"Row count: {count}")
    
    rows = conn.execute('SELECT * FROM nyc_payroll LIMIT 1').fetchall()
    if rows:
        print(f"First row agency: {rows[0]['agency_name']}")
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()
