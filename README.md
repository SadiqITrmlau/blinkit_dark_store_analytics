<div align="center">

<!-- Animated Typing Title (Blinkit Green Color) -->
<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.herokuapp.com?font=Segoe+UI&weight=700&size=36&duration=2500&pause=500&color=0C831F&center=true&vCenter=true&width=800&lines=Blinkit+Dark+Store+Analytics;Solving+10-Minute+Delivery+Delays;End-to-End+Data+Project" alt="Typing SVG" /></a>

**A Data Analysis Project to track Service Level Agreement (SLA) breaches and operational delays in quick commerce.**

<!-- Blinkit Theme Colored Tech Badges -->
![Python](https://img.shields.io/badge/Python-0C831F?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-F8CD15?style=for-the-badge&logo=mysql&logoColor=black)
![Power BI](https://img.shields.io/badge/Power_BI-0C831F?style=for-the-badge&logo=powerbi&logoColor=white)

</div>

---

### 📦 About This Project
Blinkit promises to deliver groceries in 10 minutes. However, during busy evening hours, some orders take too long. 

The goal of this project is to act as a **Data Analyst** to find out *why* these delays happen. I created a fake dataset of 10,000+ orders, put it into a MySQL database, and built a Power BI dashboard to find the main problem. 

Does the delivery rider take too much time on the road? Or does the store team take too long to pack the bag? This project finds the answer.

---

### 🛠️ Tools & Skills Used
* **Data Generation:** Python (`Faker` library) to create realistic store data.
* **Database Management:** MySQL (Used CTEs, Window Functions, and Joins).
* **Data Visualization:** Power BI (Data Modeling, DAX measures, and Conditional Formatting).

---

### 💡 Key Discoveries (The "Aha!" Moment)
After analyzing the data, I found three main things:
1. 🔴 **The Problem Time:** Most SLA breaches (delays over 10 minutes) happen between **7:00 PM and 9:00 PM**.
2. 🔍 **Operational Pattern:** In the generated dataset, average pick time and transit time both increase during 7 PM–9:59 PM, while pack/handoff time remains approximately unchanged.
3. ✅ **Next Step:** Investigate store picking capacity and rider/transit conditions during the evening peak. These patterns are correlations in simulated data, not verified real-world causes.

---

### 📊 Dashboard Preview
*(A complete view of the Power BI Dashboard showing the Matrix Heatmap and KPIs)*

<div align="center">
  
  <!-- NOTE: Replace the link below with your actual dashboard image link or a GIF of you clicking the dashboard! -->
  <img src="blinkit_dashboard_page.jpg" alt="Blinkit Power BI Dashboard" width="850"/>

</div>

> **Pro Tip:** Want to make this even better? Record a 10-second GIF of your screen clicking the filters on your Power BI dashboard and replace the image above with that GIF!

---

### 🤖 GenAI Operations Insights (New)
The Streamlit application calculates operational KPIs with Python and can use the Groq API to explain those results. The LLM receives aggregated KPI values only; it does not calculate or change the metrics. The dataset is synthetic and should not be presented as actual Blinkit company performance.

### 🚀 Run the Streamlit Application
1. Install Python 3.10 or later.
2. Open a terminal in the project folder and create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate it on Windows PowerShell:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and add your Groq API key to `GROQ_API_KEY`. Keep `.env` private; it is excluded by `.gitignore`.
6. Start the app:
   ```bash
   streamlit run app.py
   ```

The KPI dashboard works without a Groq key. The **Generate AI Operations Insights** button requires a valid key. You can still open `blinkit_dashboard.pbix` in Power BI Desktop to explore the original dashboard.

<br>

<div align="center">
  <p><b>Built with 💛 and 💚 for Data Analytics</b></p>
  <a href="https://www.linkedin.com/in/sadiq-khan-it/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0C831F?style=for-the-badge&logo=linkedin"/></a>
</div>
