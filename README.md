# 📊 Online Feedback Collector with Admin Dashboard

A robust, full-stack web application designed to collect user feedback (surveys, product reviews, etc.) and provide an interactive administrative dashboard for data analysis.

Built with **FastAPI**, **SQLite**, and **Chart.js**, this project features a modern responsive UI and secure admin access.

## 🚀 Features

### Frontend (User Interface)

- **Interactive Feedback Form:** Captures Name, Email, Rating (1-5 stars), and detailed Comments.
- **AJAX Submissions:** Seamless form submission using JavaScript `fetch` API (no page reloads).
- **Responsive Design:** Fully optimized for mobile and desktop using **Bootstrap 5**.

### Backend & Database

- **FastAPI Engine:** High-performance Python backend managing all routing and logic.
- **SQLite Persistence:** Relational database storage for all feedback entries with timestamps.
- **Secure Admin Suite:**
  - **Authentication:** Cookie-based login system to protect sensitive data.
  - **Live Analytics:** Displays total feedback count and average ratings.
  - **Data Visualization:** Dynamic bar charts representing rating distributions.
  - **CSV Export:** Download all feedback data as a spreadsheet with one click.
  - **REST API:** Dedicated `/api/feedback` endpoint for JSON data retrieval.

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **Frontend:** HTML5, CSS3, JavaScript (ES6)
- **Styling:** Bootstrap 5
- **Database:** SQLite3
- **Visualization:** Chart.js
- **Templating:** Jinja2

## 📂 Project Structure

```
OnlineFeedbackCollector/
├── static/
│   ├── css/
│   │   └── style.css      # Custom styling
│   └── js/
│       └── script.js     # AJAX form logic
├── templates/
│   ├── layout.html       # Base template (Navbar/Footer)
│   ├── index.html        # Home page (Feedback form)
│   ├── admin.html        # Admin dashboard
│   └── login.html        # Admin login page
├── app.py                # Main FastAPI application logic
├── setup_db.py           # Database initialization script
├── database.db           # SQLite database file
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

⚙️ Installation & Setup

1. Clone the Repository

   ```git clone [https://github.com/your-username/online-feedback-collector.git](https://github.com/  your-username/online-feedback-collector.git)
       cd online-feedback-collector
   ```

2. Install Dependencies
   It is recommended to use a virtual environment.

```

pip install fastapi uvicorn jinja2 python-multipart

```

3. Initialize the Database
   Run the setup script to create the required tables.

```
python setup_db.py
```

4. Run the Application

```
uvicorn app:app --reload
```

5. Access the App

   User Interface: http://127.0.0.1:8000

   Admin Dashboard: http://127.0.0.1:8000/admin-dashboard

Access the App

    User Interface: http://127.0.0.1:8000

    Admin Dashboard: http://127.0.0.1:8000/admin-dashboard
