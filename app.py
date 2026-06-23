# BUBT Smart Cafe Operation Manager
### CSE 328: Software Engineering Lab | Spring 2026

A full-featured web-based cafe management system built with Python (Flask).

---

## Team Members
| ID | Name | Role |
|----|------|------|
| 20234103166 | Medha Chaki | Team Leader, System Design & Backend |
| 20234103178 | Sadia Jahan Anudh | Frontend Development |
| 20234103162 | Tasnia Hossain | Database Design |
| 20234103066 | Md. Turag | Testing & QA |
| 20234103302 | Al Shahriar Rashid | Business Logic |

---

## Features
- **Student**: Register, browse menu, add to cart, place orders, get QR code, view order history, leave feedback
- **Staff**: View & manage orders, update order status, verify orders via QR code / order code
- **Admin**: Full dashboard, menu & inventory management, categories, reports (daily/weekly/monthly), user management, activity logs, feedbacks
- **Security**: Role-based access control, hashed passwords, session management

---

## Setup Instructions

### 1. Install Python (3.9+ recommended)
Download from https://python.org

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```

### 4. Open in browser
```
http://localhost:5000
```

---

## Demo Login Credentials
| Role | Email | Password |
|------|-------|----------|
| Admin | admin@bubt.edu | admin123 |
| Staff | staff@bubt.edu | staff123 |
| Student | student@bubt.edu | student123 |

---

## Project Structure
```
bubt_cafe/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── cafe.db                 # SQLite database (auto-created)
└── templates/
    ├── base.html           # Base layout template
    ├── index.html          # Home page
    ├── login.html          # Login page
    ├── register.html       # Registration page
    ├── menu.html           # Menu browsing
    ├── cart.html           # Shopping cart
    ├── order_confirmation.html  # Order + QR code
    ├── my_orders.html      # Student order history
    ├── feedback.html       # Feedback form
    ├── staff_orders.html   # Staff order management
    ├── verify_qr.html      # QR verification
    ├── admin_dashboard.html     # Admin overview
    ├── admin_menu_items.html    # Menu CRUD
    ├── admin_categories.html    # Categories management
    ├── admin_reports.html       # Sales reports
    ├── admin_users.html         # User management
    ├── admin_logs.html          # Activity logs
    └── admin_feedbacks.html     # Customer feedbacks
```

---

## Technology Stack
- **Backend**: Python 3, Flask, Flask-SQLAlchemy, Flask-Login
- **Database**: SQLite (easily upgradeable to MySQL/PostgreSQL)
- **Frontend**: HTML5, Bootstrap 5, Font Awesome
- **QR Code**: qrcode + Pillow library
- **Security**: Werkzeug password hashing, session-based auth

---

*Bangladesh University of Business and Technology — Dept. of CSE*
