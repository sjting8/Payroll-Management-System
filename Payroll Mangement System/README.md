# NYC Payroll Management System

A comprehensive Payroll Management System leveraging a NYC Payroll dataset to facilitate efficient tracking, analysis, and reporting of employee salary and related information. Built with Flask and SQLite.

## Features

- **Dashboard**: Real-time overview of total employees, total payroll, and average salary.
- **Employee Directory**: Searchable interface to view and filter employee records.
- **Payroll Analysis**: Pre-built reports for top agencies by payroll and overtime costs.
- **Tableau Integration**: Ready-to-use SQLite database for advanced visualization in Tableau.

## Prerequisites

- Python 3.x
- pip (Python package manager)

## Installation

1. Navigate to the project directory:
   ```bash
   cd "c:/Users/sjtin/Documents/Projects/Payroll Mangement System"
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the application:
   ```bash
   python app.py
   ```
2. Open your web browser and go to:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Data

The system automatically loads data from `k397-673e.csv` into a SQLite database (`payroll.db`) upon first launch.

## Tableau Integration

To visualize the data in Tableau:
1. Open Tableau.
2. Connect to the `payroll.db` SQLite file in the project directory.
3. See [Tableau Instructions](tableau_instructions.md) for more details.

