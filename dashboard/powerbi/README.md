# Power BI Dashboard Setup

This directory is intended to store your `.pbix` (Power BI Project) files.

## Connecting Power BI to PostgreSQL

To build your dashboards based on the AI Analytics Database, follow these steps:

1. **Install Npgsql**
   Power BI requires the Npgsql driver to connect to PostgreSQL databases. If you haven't already, download and install the Npgsql provider for Windows. Make sure to choose the option to install it in the GAC (Global Assembly Cache) during installation.
   - [Download Npgsql](https://github.com/npgsql/npgsql/releases) (Look for the `.msi` installer)

2. **Open Power BI Desktop**
   Open a blank report in Power BI Desktop.

3. **Get Data**
   - Click on **Get Data** -> **More...**
   - Search for **PostgreSQL database** and select it, then click **Connect**.

4. **Enter Connection Details**
   - **Server:** `localhost:5432` (or your Docker container's IP/port)
   - **Database:** `analytics_db`
   - **Data Connectivity mode:** Select **DirectQuery** for real-time data or **Import** to load a snapshot (Import is generally faster for complex dashboards).
   - Click **OK**.

5. **Credentials**
   - Select the **Database** tab on the left.
   - **User name:** `analytics_user` (from your `.env` file)
   - **Password:** `analytics_password` (from your `.env` file)
   - Click **Connect**.

6. **Select Tables**
   You will see the database tables. Check the following tables to load them into your model:
   - `stock_prices` (Raw data)
   - `company_analytics` (Processed data/metrics)
   - `ai_insights` (AI generated summaries)

7. **Create Visualizations**
   - **Line Charts:** Use `date` for the X-axis and `close_price` or `moving_average_30d` for the Y-axis to show trends.
   - **KPI Cards:** Show `daily_return_pct` for the latest date.
   - **Slicers:** Add a slicer for the `ticker` column to filter data by company (AAPL, MSFT, etc.).
   - **Text Box/Cards:** Display the `summary` from `ai_insights` for the selected date/ticker.

Once you create your dashboard, save the `.pbix` file in this directory!
