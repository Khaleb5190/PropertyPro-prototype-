from flask import Flask, render_template

app = Flask(__name__)

# ------------------------------------------------------------
# ---------------------- DUMMY DATA ---------------------------
# ------------------------------------------------------------

# DASHBOARD SUMMARY CARDS
dashboard_summary = [
    {"label": "Total Properties", "value": 25},
    {"label": "Occupied Units", "value": 18},
    {"label": "Pending Payments", "value": 6},
    {"label": "Total Revenue (This Month)", "value": "sh.12,450"},
]

# REVENUE PERFORMANCE (FOR CHART)
# (Monthly totals — could be used in a line/bar chart)
revenue_performance = [
    {"month": "January", "amount": 12450},
    {"month": "February", "amount": 11200},
    {"month": "March", "amount": 13500},
    {"month": "April", "amount": 12700},
    {"month": "May", "amount": 14000},
]

# EXPENSES OVERVIEW (FOR CHART)
expenses_overview = [
    {"category": "Maintenance", "amount": 3200},
    {"category": "Utilities", "amount": 2500},
    {"category": "Security", "amount": 1800},
    {"category": "Cleaning", "amount": 900},
]

# RECENT PAYMENTS WITH REFERENCES
recent_payments = [
    {
        "tenant": "John Doe",
        "property": "Greenwood Apartments",
        "amount": 600,
        "status": "Paid",
        "reference": "MPESA: AB12345XY"
    },
    {
        "tenant": "Jane Smith",
        "property": "Sunset Villas",
        "amount": 750,
        "status": "Pending",
        "reference": "Pending"
    },
    {
        "tenant": "Alex Kim",
        "property": "Hilltop Residency",
        "amount": 500,
        "status": "Overdue",
        "reference": "MPESA: XY98765AB"
    },
]

# PROPERTIES PAGE DATA
properties_data = [
    {"name": "Greenwood Apartments", "location": "Nairobi West",
        "units": 12, "occupied": 10, "status": "Active"},
    {"name": "Sunset Villas", "location": "Karen",
        "units": 8, "occupied": 7, "status": "Active"},
    {"name": "Hilltop Residency", "location": "Kilimani",
        "units": 15, "occupied": 12, "status": "Maintenance"},
]

# PAYMENT MANAGEMENT PAGE DATA
payments_data = [
    {"tenant": "John Doe", "property": "Greenwood Apartments", "month": "January",
        "amount": 600, "status": "Paid", "date": "2025-11-01", "reference": "AB12345XY"},
    {"tenant": "Mary Atieno", "property": "Sunset Villas", "month": "January",
        "amount": 750, "status": "Pending", "date": "2025-11-05", "reference": "-"},
    {"tenant": "Kevin Oloo", "property": "Hilltop Residency", "month": "January",
        "amount": 500, "status": "Overdue", "date": "2025-10-25", "reference": "XY98765AB"},
]

# MANAGER SETTINGS PAGE
settings_data = {
    "full_name": "Caleb Admin",
    "email": "admin@propertypro.com",
    "phone": "+254 700 000 000",
    "profile_picture": "usericon.png",
    "notifications": {"email": True, "sms": False, "push": False},
    "theme": "Light",
    "language": "English",
    "currency": "KES",
    "two_factor": True
}

# USERS LIST (Manager can view)
users_list = [
    {"name": "John Doe", "email": "john@example.com", "role": "Tenant"},
    {"name": "Sarah Kim", "email": "sarah@example.com", "role": "Owner"},
    {"name": "Mike Lee", "email": "mike@example.com", "role": "Tenant"},
    {"name": "Derrick Oduor", "email": "derrick@example.com", "role": "Manager"},
]


# ------------------------------------------------------------
# ------------------------ ROUTES ----------------------------
# ------------------------------------------------------------

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    return render_template(
        'dashboard.html',
        summary=dashboard_summary,
        revenue=revenue_performance,
        expenses=expenses_overview,
        payments=recent_payments
    )


@app.route('/properties')
def properties():
    return render_template('properties.html', properties=properties_data)


@app.route('/payments')
def payments():
    return render_template('payments.html', payments=payments_data)
    


@app.route('/owner_dashboard')
def owner_dashboard():
    return render_template('owner_dashboard.html')


@app.route('/export-owner-report')
def export_owner_report():
    # TODO: generate CSV/PDF here
    return "Owner report export not implemented yet"


@app.route('/settings')
def settings():
    return render_template(
        'settings.html',
        settings=settings_data,
        users=users_list
    )


@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/signup')
def signup():
    return render_template('signup.html')


# ------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
