# Blinkit AI Operations Intelligence

**AI-Powered Dark Store Operations & Delivery Analytics**

## Project Overview

Blinkit AI Operations Intelligence is a data analytics project focused on analyzing quick-commerce operations, delivery performance, SLA breaches and operational bottlenecks using synthetic data.

The project combines Python, SQL, Power BI and Generative AI to convert operational data into meaningful business insights.

## Tech Stack

- **Programming:** Python, SQL
- **Data Analysis:** Pandas, NumPy
- **Database:** MySQL
- **Visualization:** Power BI, DAX
- **Application:** Streamlit
- **Generative AI:** Groq API
- **Tools:** VS Code, Git, GitHub

## Key Features

- Operational KPI tracking and analysis.
- Store-level performance comparison.
- Delivery time and SLA breach analysis.
- Evening peak vs. other hours comparison.
- Hourly delivery performance visualization.
- Data quality checks and validation.
- AI-generated operational insights using Groq.
- AI-assisted recommendations based on calculated KPIs.

## GenAI Integration

The project uses Groq API to interpret pre-calculated operational KPIs and generate:

- Executive summaries.
- Key operational observations.
- Potential delivery bottlenecks.
- Practical recommendations for further investigation.

**Note:** AI explains calculated metrics; it does not independently calculate or modify them.

## Project Structure

```text
blinkit-dark-store-sales-analytics/
│
├── ai_modules/
│   └── ai_insights.py
│
├── modules/
│   ├── data_loader.py
│   └── kpi_calculations.py
│
├── assets/
│   └── blinkit_logo.png
│
├── data/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/SadiqITrmlau/blinkit-dark-store-sales-analytics.git

cd blinkit-dark-store-sales-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 5. Run the application

```bash
streamlit run app.py
```

## Future Enhancements

- AI-assisted root cause investigation.
- Automated daily and weekly operations reports.
- Advanced store-level benchmarking.
- Inventory and stockout analysis.

## Author

**Sadiq Khan**

B.Tech Information Technology | Aspiring Data Analyst

- [GitHub](https://github.com/SadiqITrmlau)
- [LinkedIn](https://www.linkedin.com/in/sadiq-khan-it/)

---

**Disclaimer:** This is an independent portfolio project based on synthetic data. It is not affiliated with Blinkit and does not represent actual company-wide operational performance.
