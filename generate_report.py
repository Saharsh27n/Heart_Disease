import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = Document()

    # --- Title Page ---
    for _ in range(5):
        doc.add_paragraph()

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.add_run("Project Report: Heart Disease Analytics Dashboard")
    title_run.bold = True
    title_run.font.size = Pt(28)

    doc.add_paragraph()
    
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.add_run("Data-Driven Insights for Heart Disease Risk Factors")
    subtitle_run.font.size = Pt(18)
    
    for _ in range(8):
        doc.add_paragraph()

    team_label = doc.add_paragraph()
    team_label.alignment = WD_ALIGN_PARAGRAPH.CENTER
    team_run = team_label.add_run("Prepared by:")
    team_run.bold = True
    team_run.font.size = Pt(16)

    team_names = doc.add_paragraph()
    team_names.alignment = WD_ALIGN_PARAGRAPH.CENTER
    names_run = team_names.add_run("[Team Member 1 Name]\n[Team Member 2 Name]\n[Team Member 3 Name]")
    names_run.font.size = Pt(14)
    
    doc.add_paragraph()

    date_p = doc.add_paragraph()
    date_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    date_p.add_run("[Insert Date Here]")

    doc.add_page_break()

    # --- Introduction ---
    doc.add_heading("1. Introduction", level=1)
    doc.add_paragraph("The Heart Disease Analytics Dashboard is a comprehensive web-based platform designed to visualize and analyze risk factors associated with heart disease. Heart disease remains one of the leading causes of global mortality, and early identification of risk factors is critical for prevention. This project leverages data analytics and visualization tools to provide actionable insights into various health metrics such as age, cholesterol, BMI, blood pressure, and their correlations with heart disease.")

    doc.add_heading("2. Project Objectives", level=1)
    doc.add_paragraph(
        "1. Analyze key metrics and risk factors linked to heart disease.\n"
        "2. Build an interactive visualization dashboard using Tableau to explore trends.\n"
        "3. Develop a web interface using Flask to host the analytics dashboard and present key performance indicators (KPIs)."
    )

    # --- Technologies Used ---
    doc.add_heading("3. Technologies Used", level=1)
    tech_p = doc.add_paragraph()
    tech_p.add_run("Backend Framework: ").bold = True
    tech_p.add_run("Python (Flask)\n")
    tech_p.add_run("Frontend: ").bold = True
    tech_p.add_run("HTML5, Custom CSS3 (Modern Glassmorphism Design)\n")
    tech_p.add_run("Data Visualization: ").bold = True
    tech_p.add_run("Tableau\n")
    tech_p.add_run("Database: ").bold = True
    tech_p.add_run("MySQL (for querying and data storage)")

    # --- System Architecture ---
    doc.add_heading("4. System Architecture", level=1)
    doc.add_paragraph("The system relies on a Flask backend acting as the central server. The backend serves HTML/CSS templates to the user. The application consists of two primary views:\n"
                      "- Home Page: Displays overarching project details and Key Performance Indicators (e.g., Total Records, Heart Disease Cases, Average BMI).\n"
                      "- Dashboard Page: Embeds a live, interactive Tableau dashboard where users can filter and analyze complex relationships in the data.")

    # --- Screenshots Section ---
    doc.add_page_break()
    doc.add_heading("5. Web Application Interface", level=1)
    doc.add_paragraph("This section showcases the frontend web application, featuring a dark-mode, animated interface with glassmorphism design elements.")
    
    screenshot_placeholder = doc.add_paragraph()
    screenshot_placeholder.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sp_run = screenshot_placeholder.add_run("\n\n\n[ INSERT SCREENSHOT OF FLASK WEBSITE HOMEPAGE HERE ]\n\n\n")
    sp_run.font.color.rgb = RGBColor(255, 0, 0)
    sp_run.bold = True

    doc.add_page_break()
    doc.add_heading("6. Tableau Analytics Dashboard", level=1)
    doc.add_paragraph("The interactive Tableau dashboard embedded in the web application. This visualization allows users to drill down into specific demographic and health indicators.")

    tableau_placeholder = doc.add_paragraph()
    tableau_placeholder.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp_run = tableau_placeholder.add_run("\n\n\n[ INSERT SCREENSHOT OF TABLEAU DASHBOARD HERE ]\n\n\n")
    tp_run.font.color.rgb = RGBColor(255, 0, 0)
    tp_run.bold = True

    # --- Conclusion ---
    doc.add_page_break()
    doc.add_heading("7. Conclusion", level=1)
    doc.add_paragraph("The Heart Disease Analytics Project successfully integrates modern web development technologies with powerful data visualization tools. By combining a Flask web server, an aesthetically pleasing custom frontend, and an embedded Tableau dashboard, the project offers a seamless and insightful experience for users seeking to explore heart disease statistics.")

    doc.save("Project_Report.docx")
    print("Report generated successfully as Project_Report.docx")

if __name__ == "__main__":
    main()
