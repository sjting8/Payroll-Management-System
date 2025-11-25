# Tableau Integration Instructions

To visualize the Payroll Management System data in Tableau, follow these steps:

## Prerequisites
- **Tableau Desktop** installed on your machine.
- The **SQLite ODBC Driver** installed (if not already present). You can download it from [ch-werner.de/sqliteodbc](http://www.ch-werner.de/sqliteodbc/).

## Connecting to the Database
1. Open Tableau Desktop.
2. In the **Connect** pane on the left, look under **To a Server**.
3. Click **More...** at the bottom of the list.
4. Select **Other Databases (ODBC)**. 
   - *Note: If you don't see this option, ensure you are using Tableau Desktop and not Tableau Public (which has limited connectors).*
5. In the ODBC Connection dialog:
   - Select **Driver** radio button.
   - In the dropdown, choose **SQLite3 ODBC Driver**.
   - Click **Connect**.
6. In the SQLite Connector dialog:
   - **Database Name**: Browse to the location of your `payroll.db` file (e.g., `C:\Users\sjtin\Documents\Projects\Payroll Mangement System\payroll.db`).
   - Click **OK**.
7. Click **Sign In** in Tableau.

## Troubleshooting
- **Option Missing?**: "Other Databases (ODBC)" is hidden under the "More..." menu.
- **Driver Not Listed?**: 
  - Restart Tableau after installing the driver.
  - Ensure you installed the **64-bit version** of the SQLite ODBC driver if you have 64-bit Tableau (most likely). The installer usually has `x64` in the name (e.g., `sqliteodbc_w64.exe`).
- **Tableau Public**: Does not support generic ODBC connections. You would need to export to CSV/Excel instead.

## Tableau Public Users
**Tableau Public does NOT support the SQLite/ODBC connection method described above.**

To use this data with Tableau Public:
1. Run the export script included in the project:
   ```bash
   python export_for_tableau.py
   ```
   This will create a file named `tableau_public_data.csv`.
2. Open Tableau Public.
3. Under **Connect**, select **Text file**.
4. Select the generated `tableau_public_data.csv`.
5. You can now build and publish your visualizations to Tableau Public.

## Analyzing Data
1. Once connected, you will see the `nyc_payroll` table (or CSV data) on the left side.
2. Drag the table to the canvas area.
3. Go to **Sheet 1** to start building visualizations.

### Recommended Visualizations
- **Salary Distribution**: Histogram of `Base Salary`.
- **Overtime by Agency**: Bar chart of `Agency Name` vs `Total Ot Paid`.
- **Headcount by Borough**: Map or Pie Chart using `Work Location Borough`.
