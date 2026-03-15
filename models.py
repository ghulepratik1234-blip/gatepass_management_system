from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100))
    mobile = db.Column(db.String(20))
    designation = db.Column(db.String(100))
    location = db.Column(db.String(100))
    role = db.Column(db.String(20), default='employee')  # admin, hr, manager, employee

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True)
    first_name = db.Column(db.String(100))
    middle_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    mobile = db.Column(db.String(20))
    dob = db.Column(db.Date)
    doj = db.Column(db.Date)
    status = db.Column(db.String(20))  # Active/Inactive
    gender = db.Column(db.String(10))
    location = db.Column(db.String(100))
    department = db.Column(db.String(100))
    category = db.Column(db.String(50))  # STAFF/WORKER
    designation = db.Column(db.String(100))
    user_profile = db.Column(db.String(100))
    week_off = db.Column(db.String(20))  # Sunday etc.
    bank_ifsc = db.Column(db.String(20))
    bank_account = db.Column(db.String(30))
    company = db.Column(db.String(100))
    grade = db.Column(db.String(20))
    keka_code = db.Column(db.String(50))
    ocode = db.Column(db.String(50))

class Gatepass(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    gp_no = db.Column(db.Integer, unique=True, nullable=False)
    emp_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
    emp_name = db.Column(db.String(200))  # denormalized for simplicity
    type = db.Column(db.String(20))  # Official/Private
    from_location = db.Column(db.String(100))
    to_location = db.Column(db.String(100))
    from_dept = db.Column(db.String(100))
    to_dept = db.Column(db.String(100))
    reason = db.Column(db.Text)
    out_time = db.Column(db.DateTime)
    in_time = db.Column(db.DateTime)
    posting_status = db.Column(db.String(20))  # Pending/Posted
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class TravelExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_name = db.Column(db.String(200))
    gender = db.Column(db.String(10))
    date = db.Column(db.DateTime)
    department = db.Column(db.String(100))
    designation = db.Column(db.String(100))
    from_location = db.Column(db.String(100))
    to_location = db.Column(db.String(100))
    travel_mode = db.Column(db.String(50))
    amount = db.Column(db.Float)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

class FuelExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_name = db.Column(db.String(200))
    department = db.Column(db.String(100))
    date = db.Column(db.DateTime)
    vehicle_type = db.Column(db.String(50))  # bike/car
    from_location = db.Column(db.String(100))
    to_location = db.Column(db.String(100))
    km = db.Column(db.Float)
    amount = db.Column(db.Float)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

class FoodExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_name = db.Column(db.String(200))
    department = db.Column(db.String(100))
    location = db.Column(db.String(100))
    date = db.Column(db.DateTime)
    meal_type = db.Column(db.String(50))
    amount = db.Column(db.Float)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

class StationaryExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_name = db.Column(db.String(200))
    department = db.Column(db.String(100))
    date = db.Column(db.DateTime)
    item_category = db.Column(db.String(50))
    items = db.Column(db.Text)  # list of items
    shop_name = db.Column(db.String(200))
    amount = db.Column(db.Float)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

class HotelExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_name = db.Column(db.String(200))
    hotel_name = db.Column(db.String(200))
    location = db.Column(db.String(100))
    date = db.Column(db.DateTime)
    room_type = db.Column(db.String(50))
    amount = db.Column(db.Float)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

class MedicalExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_name = db.Column(db.String(200))
    date = db.Column(db.DateTime)
    location = db.Column(db.String(100))
    expense_type = db.Column(db.String(50))
    amount = db.Column(db.Float)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

class Purchase(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(50))  # Stationary/GoodWill/Holidays/Material/Other
    emp_name = db.Column(db.String(200))
    department = db.Column(db.String(100))
    location = db.Column(db.String(100))
    mobile = db.Column(db.String(20))
    date = db.Column(db.DateTime)
    shop_name = db.Column(db.String(200))
    material_type = db.Column(db.String(50))  # For material
    item_category = db.Column(db.String(50))  # For stationary
    gift_type = db.Column(db.String(50))  # For goodwill
    holiday_type = db.Column(db.String(50))  # For holidays
    purchase_type = db.Column(db.String(50))  # For other
    amount = db.Column(db.Float)
    items = db.Column(db.Text)
    extra = db.Column(db.Text)
    # Approval fields
    status = db.Column(db.String(20), default='Pending')  # Pending/Approved/Rejected
    approved_by = db.Column(db.String(200))
    approved_date = db.Column(db.DateTime)
    remarks = db.Column(db.Text)

