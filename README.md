# SmartSpend AI - Ultimate Edition

A sophisticated financial intelligence platform for personal wealth management and predictive analytics.

## Features

- **Real-time Financial Analysis**: Monitor your income and expenses with dynamic visualizations
- **AI-Powered Predictions**: Advanced machine learning models for financial forecasting
- **3D Transaction Mapping**: Interactive 3D visualization of your financial data
- **Customizable Dashboards**: Track metrics that matter to you
- **Professional Analytics**: Category-based spending analysis and trends

## Tech Stack

- **Backend**: Python with Pandas, NumPy, Scikit-learn
- **Frontend**: Streamlit for interactive web interface
- **Visualization**: Plotly for interactive charts and graphs
- **Data**: CSV-based transaction storage

## Installation

1. Clone the repository:
```bash
git clone https://github.com/LancineDev/SmartSpend-AI.git
cd SmartSpend-AI
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
pip install matplotlib
```

## Usage

Run the Streamlit application:
```bash
streamlit run app_web.py
```

The app will be available at `http://localhost:8503`

## Files

- `app_web.py` - Main Streamlit web application
- `app_data.py` - Data generation and management
- `app_stats.py` - Statistical analysis module
- `app_ai.py` - AI and machine learning models
- `transactions.csv` - Transaction database

## Author

Developed by Lancine Keita

© 2025 SmartSpend AI. All rights reserved.
