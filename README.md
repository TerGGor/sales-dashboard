Sales Dashboard (Python, pandas, matplotlib)

This project is a small sales analytics dashboard built with Python.

It simulates a flower business that receives orders from three different sources:
	•	Website
	•	Amazon
	•	Instagram

The script:
	1.	Loads sales data from CSV files (data/ folder)
	2.	Cleans and enriches the data (date parsing, numeric types, revenue column)
	3.	Calculates KPIs:
	•	total revenue
	•	revenue by source
	•	top products by revenue
	4.	Generates visual charts (PNG) into the reports/ folder:
	•	revenue by date (line chart)
	•	revenue by source (bar chart)
	•	top products by revenue (bar chart)

This project can be used as a standalone analytics tool or as a dashboard module for a larger Sales Automation / Reporting system.

⸻

Tech stack
	•	Python 3
	•	pandas — data loading & aggregation
	•	matplotlib — charts (visualization)
	•	CSV files as data source

⸻

Project structure

Sales_Dashboard/
├── data/
│   ├── sales_amazon.csv
│   ├── sales_instagram.csv
│   └── sales_website.csv
├── reports/
│   ├── revenue_by_date.png        # generated chart
│   ├── revenue_by_source.png      # generated chart
│   └── top_products.png           # generated chart
├── dashboard.py                   # main script: KPIs + charts
├── requirements.txt
└── README.md

How it works

1. Data loading

The script reads three CSV files from the data/ folder:
	•	sales_website.csv
	•	sales_amazon.csv
	•	sales_instagram.csv

Then it:
	•	adds a source column (website / amazon / instagram)
	•	parses date as datetime
	•	converts quantity and price to numeric
	•	creates a new revenue column: quantity * price

2. KPI calculation

Using pandas, the script calculates:
	•	total_revenue — total revenue across all sources
	•	revenue_by_source — grouped by sales channel
	•	revenue_by_date — grouped by date
	•	top_products — top products by revenue

These KPIs are printed to the console when you run the script.

3. Visualization

Using matplotlib, the script generates:
	•	reports/revenue_by_date.png — time series of daily revenue
	•	reports/revenue_by_source.png — bar chart per sales channel
	•	reports/top_products.png — bar chart of top products

You can open these PNG files in any image viewer or attach them to reports.

⸻

How to run

1. Clone the repository

git clone https://github.com/<your-username>/sales-dashboard.git
cd sales-dashboard

(If the project is already on your computer, just open this folder in VS Code / terminal.)

2. Create and activate a virtual environment

python3 -m venv venv
source venv/bin/activate

On Windows:

python -m venv venv
venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Run the dashboard script

python dashboard.py

After running, you should see:
	•	console output with KPIs (total revenue, revenue by source, top products)
	•	generated charts in reports/:
	•	revenue_by_date.png
	•	revenue_by_source.png
	•	top_products.png

You can now use this project as a simple analytics dashboard or as part of a bigger reporting system.