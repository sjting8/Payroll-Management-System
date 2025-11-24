# Tableau Integration Instructions

To visualize the Payroll Management System data in Tableau, follow these steps:

## Prerequisites
- **Tableau Desktop** installed on your machine.
- The **SQLite ODBC Driver** installed (if not already present). You can download it from [ch-werner.de/sqliteodbc](http://www.ch-werner.de/sqliteodbc/).

## Connecting to the Database
1. Open Tableau Desktop.
2. Under **Connect**, select **To a Server** > **More...** > **Other Databases (ODBC)**.
3. In the ODBC Connection dialog:
   - Select **Driver** and choose **SQLite3 ODBC Driver**.
   - Click **Connect**.
4. In the SQLite Connector dialog:
   - **Database Name**: Browse to the location of your `payroll.db` file (e.g., `C:\Users\sjtin\Documents\Projects\Payroll Mangement System\payroll.db`).
   - Click **OK**.
5. Click **Sign In** in Tableau.

## Analyzing Data
1. Once connected, you will see the `nyc_payroll` table on the left side.
2. Drag `nyc_payroll` to the canvas area.
3. Go to **Sheet 1** to start building visualizations.

### Recommended Visualizations
- **Salary Distribution**: Histogram of `Base Salary`.
- **Overtime by Agency**: Bar chart of `Agency Name` vs `Total Ot Paid`.
- **Headcount by Borough**: Map or Pie Chart using `Work Location Borough`.
