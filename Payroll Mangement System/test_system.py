import unittest
import os
import sqlite3
import app
import db_utils

class TestPayrollSystem(unittest.TestCase):
    def setUp(self):
        app.app.testing = True
        self.client = app.app.test_client()
        
        # Ensure we are using the correct DB
        self.db_path = db_utils.DB_NAME
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        db_utils.init_db()
        
        # Import sample data for testing
        # We will manually insert a few rows to test queries
        conn = db_utils.get_db_connection()
        conn.execute('''
            INSERT INTO nyc_payroll (fiscal_year, agency_name, last_name, first_name, base_salary, total_ot_paid)
            VALUES 
            (2020, 'TEST AGENCY A', 'Doe', 'John', 50000, 1000),
            (2020, 'TEST AGENCY B', 'Smith', 'Jane', 60000, 2000),
            (2020, 'TEST AGENCY A', 'Brown', 'Bob', 55000, 500)
        ''')
        conn.commit()
        conn.close()

    def test_index_route(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Dashboard', response.data)
        # Dashboard shows stats, let's check if stats are calculated
        # Total salary = 50000+60000+55000 = 165000
        self.assertIn(b'165,000.00', response.data)

    def test_employees_route(self):
        response = self.client.get('/employees')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Doe', response.data)
        self.assertIn(b'Smith', response.data)

    def test_search(self):
        response = self.client.get('/employees?search=Smith')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Smith', response.data)
        self.assertNotIn(b'Doe', response.data)

    def test_analysis_route(self):
        response = self.client.get('/analysis')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'TEST AGENCY A', response.data)
        self.assertIn(b'TEST AGENCY B', response.data)

if __name__ == '__main__':
    unittest.main()
