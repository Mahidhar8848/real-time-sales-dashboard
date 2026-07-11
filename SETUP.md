# Setup & Installation Guide

## Prerequisites
- Python 3.8+
- PostgreSQL 15+
- Git

## Installation Steps

### 1. Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/real-time-sales-dashboard.git
cd real-time-sales-dashboard
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create Database
Open pgAdmin and create database: `sales_dashboard`

### 4. Configure Connection
Edit `dashboard_app.py` line 9:
```python
engine = create_engine('postgresql://postgres:PASSWORD@localhost:5432/sales_dashboard')
```

### 5. Run Data Simulator
```bash
python simulate_sales.py
```

### 6. Run Dashboard
```bash
python -m streamlit run dashboard_app.py
```

Dashboard opens at: http://localhost:8501

## Features
- Real-time sales monitoring
- Multi-dimensional filtering
- 8 KPI metrics
- Interactive visualizations
- CSV data export

## Technologies
- Python
- Streamlit
- PostgreSQL
- Plotly
- Pandas
- SQL

## Author
[Your Name]

## License
Open Source
