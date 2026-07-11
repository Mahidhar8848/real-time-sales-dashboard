# Real-Time Sales Dashboard 📊

A real-time sales monitoring dashboard built with **Streamlit** and **PostgreSQL** that automatically refreshes every 60 seconds and provides advanced analytics.

## ✨ Features

- **Real-time Data Refresh** - Auto-updates every 60 seconds
- **KPI Metrics** - Total sales, average order value, transaction count, top products & regions
- **Interactive Charts** - Plotly visualizations for product & regional analysis
- **Advanced Analytics** - Daily summaries, product performance, regional breakdown
- **SQL-driven** - Complex queries for deep insights
- **Manual Refresh** - Click button for instant data updates

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Backend** | Python 3.8+ |
| **Database** | PostgreSQL 15+ |
| **Data Processing** | Pandas |
| **Visualization** | Plotly |
| **Database ORM** | SQLAlchemy |

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- PostgreSQL 15 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone/Download the project**
```bash
   cd dashboard_live
```

2. **Create virtual environment (optional but recommended)**
```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
```

3. **Install required packages**
```bash
   pip install streamlit pandas plotly sqlalchemy psycopg2-binary
```

4. **Configure database connection**
   
   Open `dashboard_app.py` and update line 9:
```python
   engine = create_engine('postgresql://postgres:YOUR_PASSWORD@localhost:5432/sales_dashboard')
```

5. **Run the dashboard**
```bash
   python -m streamlit run dashboard_app.py
```

6. **Open in browser**
   - Dashboard will open at `http://localhost:8501`

## 📁 Project Structure