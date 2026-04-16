# Heart Disease Analytics Dashboard 🫀

A comprehensive, interactively designed web platform dedicated to analyzing, visualizing, and identifying critical risk factors associated with heart disease.

This project merges a robust programmatic backend with powerful visual analytics to deliver clinical and demographic insights. 

---

## ✨ Features
- **Interactive Data Analytics:** A fully embedded, interactive Tableau dashboard available natively within the site.
- **Premium User Interface:** A sleek, glassmorphism-inspired dark mode frontend enriched with responsive micro-animations and modern typography (`Outfit` font).
- **Real-Time KPIs:** Immediate visibility into critical metrics such as total records examined, confirmed heart disease cases, and demographic averages.
- **Data-Driven Insights:** Deep dive into age, cholesterol, BMI, blood pressure, and related correlations directly tied to cardiac health.

## 💻 Tech Stack
- **Backend:** Python (Flask web application framework)
- **Frontend:** HTML5, Modern Vanilla CSS3
- **Data Visualization:** Tableau Public
- **Database / Data Processing:** MySQL

---

## 🚀 Run Locally

### Prerequisites
- Python 3.x installed
- `pip` package manager

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd Heart-Disease
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application:**
   ```bash
   python app.py
   ```

4. **Access the Web App:**
   Open your preferred web browser and navigate to:
   ```text
   http://127.0.0.1:5000
   ```
   To view the embedded Tableau analytics map, click "View Dashboard" or visit the `/dashboard` route.

---

## 📂 Project Structure
- `app.py`: Main Flask application routing server.
- `requirements.txt`: Python package dependencies.
- `static/style.css`: Contains all custom CSS tokens, animations, and the premium gradient/glassmorphism design system.
- `templates/`: HTML template files (`index.html`, `dashboard.html`).
- `generate_report.py`: Utility Python script used to automatically generate an editable project report in `.docx` format.

---

*Disclaimer: This project is intended for educational data analytics purposes. It does not replace professional medical diagnosis or advice.*