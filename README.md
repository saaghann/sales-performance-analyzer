# Sales Performance Analyzer 📊

A beginner-friendly Python Data Analytics project that analyzes 10,000 synthetic sales records to discover business performance, product trends, regional revenue, and monthly sales patterns.

## Features

- Generates a synthetic sales dataset with 10,000 records.   
- Calculates total revenue, orders, units sold, and average order value.    
- Performs product-wise sales analysis.
- Performs region-wise revenue analysis. 
- Analyzes monthly sales trends.   
- Generates visualizations using Matplotlib.
- Produces automatic business insights and recommendations.
- Exports analysis reports into CSV files.

## Technologies Used

- Python
- Pandas   
- Matplotlib
- CSV
- Data Analysis
- Data Visualization

## Project Structure

```text
sales-performance-analyzer/
│
├── data/
│   └── sales.csv
│
├── reports/
│   ├── product_report.csv
│   ├── region_report.csv
│   ├── category_report.csv
│   ├── monthly_report.csv
│   └── overall_summary.csv
│
├── analysis.py
├── insights.py
├── export_reports.py
├── generate_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd sales-performance-analyzer
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Generate the dataset:

```bash
python generate_data.py
```

Run the sales analysis:

```bash
python analysis.py
```

Generate business insights:

```bash
python insights.py
```

Export CSV reports:

```bash
python export_reports.py
```

## Dataset Information

The project uses 10,000 synthetically generated sales records.

Dataset columns:

- Order_ID
- Date
- Product
- Category
- Quantity
- Unit_Price
- Region
- Sales

**Note:** The dataset is synthetic and does not represent actual company transactions.
 
## Learning Outcomes

- Data cleaning and exploration using Pandas.
- Grouping and aggregation.
- Product and regional performance analysis.
- Monthly trend analysis.
- Data visualization.
- Automated reporting.
- Extracting business insights from data.

## Author

Created as part of my Python and Data Analytics learning journey.
