# Expense Tracker

## Project Overview
A lightweight, web‑based expense tracking application that allows users to upload
transaction data (CSV or PDF), automatically categorise expenses, visualise
spending trends and generate downloadable reports. The app is built with
Python Flask and a collection of utility modules that handle data parsing,
categorisation, chart generation and PDF report creation.

## Features
- **Upload & Parse** – Supports CSV and PDF statements.
- **Automatic Categorisation** – Uses simple rule‑based logic (extendable to ML).
- **Interactive Dashboard** – Visualises expenses by category, month and
  custom date ranges.
- **Report Generation** – Export summary reports as PDF files.
- **Responsive UI** – Clean, minimal interface built with Bootstrap.
- **Test Suite** – Basic unit tests covering core utilities.

## Tech Stack
| Layer | Technology |
|-------|------------|
| Backend | Python 3.11, Flask |
| Data Processing | pandas, PyPDF2 |
| Visualisation | matplotlib, seaborn |
| PDF Generation | reportlab |
| Front‑end | HTML5, CSS3, Bootstrap |
| Testing | pytest |

## Folder Structure
```
expense-tracker/
├─ app.py                     # Flask entry point
├─ config/
│   └─ settings.py            # Configuration variables
├─ pages/                     # Flask view modules
│   ├─ upload.py
│   ├─ dashboard.py
│   └─ reports.py
├─ utils/                     # Helper utilities
│   ├─ csv_handler.py
│   ├─ pdf_handler.py
│   ├─ categorizer.py
│   ├─ charts.py
│   └─ report_generator.py
├─ data/                      # Sample data files (git‑ignored)
├─ reports/generated_reports/ # Generated PDF reports
├─ screenshots/               # Screenshots for the README
├─ tests/                     # Test suite
│   └─ test_basic.py
├─ requirements.txt           # Python dependencies
└─ README.md                  # **You are here**
```

## Installation Steps
1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/expense-tracker.git
   cd expense-tracker
   ```
2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   # source venv/bin/activate   # macOS/Linux
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Set up configuration** – edit `config/settings.py` if you need to change
   the upload folder path or other settings.

## Local Setup Guide
Run the Flask development server:
```bash
python app.py
```
The application will be available at `http://127.0.0.1:5000`. You can now:

* Navigate to **Upload** to add a CSV or PDF statement.
* Visit **Dashboard** to explore interactive charts.
* Go to **Reports** to generate and download a PDF summary.

## Screenshots
*(Add screenshots to the `screenshots/` folder and reference them below)*

| Page | Screenshot |
|------|------------|
| Upload | ![Upload Page](screenshots/upload.png) |
| Dashboard | ![Dashboard](screenshots/dashboard.png) |
| Reports | ![Reports](screenshots/reports.png) |

## Future Improvements
- **Machine‑learning categorisation** – Replace rule‑based logic with an ML model.
- **User authentication** – Secure multi‑user support.
- **Mobile‑friendly UI** – Responsive design for smartphones.
- **Export formats** – Add CSV/Excel export options.
- **Dockerisation** – Containerise the app for easy deployment.
- **Continuous Integration** – GitHub Actions for automated testing and linting.

---
*This README is crafted for a GitHub portfolio showcase, highlighting the
project’s purpose, architecture and how to get it running locally.*
