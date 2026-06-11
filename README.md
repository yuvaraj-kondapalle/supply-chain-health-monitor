# Supply Chain Health Monitor

An interactive supply chain analytics dashboard built with Python, DuckDB, 
Streamlit, and Plotly to monitor key performance indicators across delivery, 
sales, and profitability.

## Overview

This dashboard analyzes the DataCo Smart Supply Chain dataset, providing 
real-time visibility into supply chain health metrics used by operations 
and procurement teams to drive data-informed decisions.

## Features

- **KPI Metrics** — on-time delivery rate, average shipping delay, total 
  sales, total profit, and profit margin
- **Delivery Status Breakdown** — distribution of delivery outcomes across 
  the order base
- **Sales by Region** — regional revenue performance comparison
- **Profit by Category** — top 10 product categories ranked by profitability
- **Shipping Delay Distribution** — histogram of actual vs scheduled 
  shipping variance
- **Sales by Customer Segment** — revenue split across consumer, corporate, 
  and home office segments
- **Interactive Filters** — filter by region and customer segment in real time

## Tech Stack

- Python
- DuckDB
- Streamlit
- Plotly Express
- Pandas

## Dataset

DataCo Smart Supply Chain Dataset — available on Kaggle:
kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis

Download the CSV and place it in the project root before running.

## How to Run

1. Clone the repository
   git clone https://github.com/yuvaraj-kondapalle/supply-chain-health-monitor.git

2. Install dependencies
   pip install -r requirements.txt

3. Download the dataset from Kaggle and place DataCoSupplyChainDataset.csv 
   in the project root

4. Run the app
   streamlit run app.py

5. Open your browser at http://localhost:8501

## KPIs Tracked

- On-Time Delivery Rate
- Average Shipping Delay (days)
- Total Sales ($)
- Total Profit ($)
- Profit Margin (%)

## Author

Yuvaraj Kondapalle
MS Business Analytics, UMass Boston
linkedin.com/in/yuvaraj-kondapalle