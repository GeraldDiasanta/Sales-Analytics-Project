# 📊 End-to-End Sales Analytics Pipeline & Executive Dashboard

## 📝 Project Overview
This project is a full-stack data analytics pipeline designed to ingest, clean, and visualize regional sales data. The objective was to transition from flat transactional CSV files into a scalable, automated architecture using **Python**, a local **MySQL** database, and a live-connected **Power BI** dashboard. 

The resulting visualization features a minimalist, high-contrast UI designed for executive stakeholders to quickly identify margin bottlenecks and track key performance indicators (KPIs).

## 💡 Key Business Insights
* **The Central Region Margin Bottleneck:** Identified a severe profitability issue in the Central region, which generated high gross volume (around $500K) but yielded disproportionately low net profit (around $40K), indicating excessive discounting or high localized logistics costs.
* **Q4 Seasonality Risk:** Time-series analysis revealed flat revenue from January–August, followed by a massive dependency on Q4 holiday spikes (peaking at $350K/month), exposing the business to Q4 supply chain risks.
* **Balanced Product Portfolio:** Sales distribution remains healthy across main categories (Technology 36%, Furniture 32%, Office Supplies 31%).

## 🛠️ Technology Stack
* **Data Ingestion & Cleaning:** Python (Pandas), Jupyter Notebooks
* **Database Architecture:** MySQL (Local server hosting)
* **Data Visualization & UI/UX:** Power BI (Direct Query, DAX, Custom Aggregations)

## 📂 Repository Structure
This repository is structured for production-grade reproducibility:

```text
├── dashboard/               # Contains the final Power BI (.pbix) file
├── data/                    # Raw and cleaned CSV datasets
├── image/                   # UI icons and high-res dashboard screenshots
├── notebooks/               # Jupyter Notebooks containing exploratory data analysis (EDA)
├── reports/                 # Executive summaries and narrative business insights (.md)
├── scripts/                 # Executable Python scripts for automated data cleaning
└── sql/                     # SQL scripts for database schema creation and integrity checks