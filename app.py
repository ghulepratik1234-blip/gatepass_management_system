import csv
from io import StringIO
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash, make_response
from models import db, User, Employee, Gatepass, TravelExpense, FuelExpense, FoodExpense, StationaryExpense, HotelExpense, MedicalExpense, Purchase

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///malpani.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# ---------- Helper: login required decorator ----------
def login_required(f):
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

# ---------- Helper: role-based access decorator ----------
def roles_required(*roles):
    def decorator(f):
        def wrapper(*args, **kwargs):
            if 'user_role' not in session:
                flash('Please login first', 'warning')
                return redirect(url_for('login'))
            if session.get('user_role') not in roles:
                flash('You do not have permission to access this page', 'danger')
                return redirect(url_for('home'))
            return f(*args, **kwargs)
        wrapper.__name__ = f.__name__
        return wrapper
    return decorator

# ---------- Index / Login ----------
@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email, password=password).first()
        if user:
            session['user_id'] = user.id
            session['user_email'] = user.email
            session['user_name'] = user.name
            session['user_role'] = user.role if user.role else 'employee'
            return redirect(url_for('home'))
        else:
            flash('Invalid credentials', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        name = request.form['name']
        designation = request.form['designation']
        mobile = request.form.get('mobile', '')
        location = request.form.get('location', '')
        role = request.form['role']
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
        else:
            user = User(
                email=email, 
                password=password, 
                name=name,
                designation=designation,
                mobile=mobile,
                location=location,
                role=role
            )
            db.session.add(user)
            db.session.commit()
            flash('Registration successful, please login', 'success')
            return redirect(url_for('login'))
    # Registration form is now in login.html as a modal
    return redirect(url_for('login'))

# ---------- Home ----------
@app.route('/home')
@login_required
def home():
    # Get statistics
    total_employees = Employee.query.count()
    total_gatepasses = Gatepass.query.count()
    
    # Count pending approvals
    pending_count = 0
    pending_count += TravelExpense.query.filter_by(status='Pending').count()
    pending_count += FuelExpense.query.filter_by(status='Pending').count()
    pending_count += FoodExpense.query.filter_by(status='Pending').count()
    pending_count += StationaryExpense.query.filter_by(status='Pending').count()
    pending_count += HotelExpense.query.filter_by(status='Pending').count()
    pending_count += MedicalExpense.query.filter_by(status='Pending').count()
    pending_count += Purchase.query.filter_by(status='Pending').count()
    
    # Count approved this month
    from datetime import datetime
    first_day_of_month = datetime(datetime.now().year, datetime.now().month, 1)
    approved_count = 0
    approved_count += TravelExpense.query.filter(TravelExpense.status=='Approved', TravelExpense.approved_date >= first_day_of_month).count()
    approved_count += FuelExpense.query.filter(FuelExpense.status=='Approved', FuelExpense.approved_date >= first_day_of_month).count()
    approved_count += FoodExpense.query.filter(FoodExpense.status=='Approved', FoodExpense.approved_date >= first_day_of_month).count()
    approved_count += StationaryExpense.query.filter(StationaryExpense.status=='Approved', StationaryExpense.approved_date >= first_day_of_month).count()
    approved_count += HotelExpense.query.filter(HotelExpense.status=='Approved', HotelExpense.approved_date >= first_day_of_month).count()
    approved_count += MedicalExpense.query.filter(MedicalExpense.status=='Approved', MedicalExpense.approved_date >= first_day_of_month).count()
    approved_count += Purchase.query.filter(Purchase.status=='Approved', Purchase.approved_date >= first_day_of_month).count()
    
    # Get recent gatepasses
    recent_gatepasses = Gatepass.query.order_by(Gatepass.out_time.desc()).limit(5).all()
    
    # Get recent expenses (combine from all expense types)
    recent_expenses = []
    for exp_type, model in [('Travel', TravelExpense), ('Fuel', FuelExpense), 
                             ('Food', FoodExpense), ('Stationary', StationaryExpense),
                             ('Hotel', HotelExpense), ('Medical', MedicalExpense)]:
        latest = model.query.order_by(model.date.desc()).first()
        if latest:
            latest.type = exp_type
            recent_expenses.append(latest)
    recent_expenses = sorted(recent_expenses, key=lambda x: x.date if x.date else datetime.min, reverse=True)[:5]
    
    return render_template('home.html', 
        total_employees=total_employees,
        total_gatepasses=total_gatepasses,
        pending_count=pending_count,
        approved_count=approved_count,
        recent_gatepasses=recent_gatepasses,
        recent_expenses=recent_expenses)

# ---------- Gatepass Modules ----------
@app.route('/gatepass/inout')
@login_required
def gatepass_inout():
    gatepasses = Gatepass.query.all()
    return render_template('gatepass/inout.html', gatepasses=gatepasses)

@app.route('/gatepass/entry', methods=['GET', 'POST'])
@login_required
def gatepass_entry():
    if request.method == 'POST':
        # create new gatepass
        emp_id = request.form['emp_id']
        emp = Employee.query.get(emp_id)
        # generate new GP No (max + 1)
        last_gp = db.session.query(db.func.max(Gatepass.gp_no)).scalar() or 0
        new_gp_no = last_gp + 1
        gp = Gatepass(
            gp_no=new_gp_no,
            emp_id=emp.id,
            emp_name=f"{emp.first_name} {emp.middle_name or ''} {emp.last_name or ''}".strip(),
            type=request.form['type'],
            from_location=request.form['from_location'],
            to_location=request.form['to_location'],
            from_dept=request.form['from_dept'],
            to_dept=request.form['to_dept'],
            reason=request.form['reason'],
            out_time=datetime.strptime(request.form['out_time'], '%Y-%m-%dT%H:%M'),
            posting_status='Pending'
        )
        db.session.add(gp)
        db.session.commit()
        flash('Gatepass entry created', 'success')
        return redirect(url_for('gatepass_inout'))
    employees = Employee.query.all()
    return render_template('gatepass/entry.html', employees=employees)

@app.route('/gatepass/post', methods=['GET', 'POST'])
@login_required
def gatepass_post():
    if request.method == 'POST':
        gp_no = request.form['gp_no']
        gp = Gatepass.query.filter_by(gp_no=gp_no).first()
        if gp:
            gp.type = request.form['type']
            gp.from_location = request.form['from_location']
            gp.to_location = request.form['to_location']
            gp.from_dept = request.form['from_dept']
            gp.to_dept = request.form['to_dept']
            gp.reason = request.form['reason']
            gp.posting_status = 'Posted'  # Post flag
            db.session.commit()
            flash('Gatepass posted', 'success')
        else:
            flash('Gatepass not found', 'danger')
        return redirect(url_for('gatepass_inout'))
    # Get list of pending gatepasses for selection
    pending = Gatepass.query.filter_by(posting_status='Pending').all()
    return render_template('gatepass/post.html', pending=pending)

@app.route('/gatepass/close', methods=['GET', 'POST'])
@login_required
def gatepass_close():
    if request.method == 'POST':
        gp_no = request.form['gp_no']
        gp = Gatepass.query.filter_by(gp_no=gp_no).first()
        if gp:
            # close: set in_time and status (optional)
            gp.in_time = datetime.strptime(request.form['in_time'], '%Y-%m-%dT%H:%M')
            # maybe change status to Closed
            gp.posting_status = 'Closed'  # we can add a new status
            db.session.commit()
            flash('Gatepass closed', 'success')
        else:
            flash('Gatepass not found', 'danger')
        return redirect(url_for('gatepass_inout'))
    open_gps = Gatepass.query.filter(Gatepass.posting_status.in_(['Pending', 'Posted'])).all()
    return render_template('gatepass/close.html', open_gps=open_gps)

@app.route('/gatepass/report', methods=['GET', 'POST'])
@login_required
def gatepass_report():
    results = None
    if request.method == 'POST':
        from_date = datetime.strptime(request.form['from_date'], '%Y-%m-%d')
        to_date = datetime.strptime(request.form['to_date'], '%Y-%m-%d')
        emp_name = request.form.get('emp_name', '')
        gp_type = request.form.get('type', '')
        query = Gatepass.query.filter(Gatepass.out_time >= from_date, Gatepass.out_time <= to_date)
        if emp_name:
            query = query.filter(Gatepass.emp_name.contains(emp_name))
        if gp_type:
            query = query.filter_by(type=gp_type)
        results = query.all()
        if 'export' in request.form:
            # export to CSV
            si = StringIO()
            cw = csv.writer(si)
            cw.writerow(['GP No', 'Employee', 'Type', 'Out Time', 'In Time', 'Location', 'Total Time', 'Status'])
            for gp in results:
                total = ''
                if gp.out_time and gp.in_time:
                    delta = gp.in_time - gp.out_time
                    total = str(delta)
                cw.writerow([gp.gp_no, gp.emp_name, gp.type, gp.out_time, gp.in_time or '', gp.from_location, total, gp.posting_status])
            output = make_response(si.getvalue())
            output.headers["Content-Disposition"] = "attachment; filename=gatepass_report.csv"
            output.headers["Content-type"] = "text/csv"
            return output
    return render_template('gatepass/report.html', results=results)

# ---------- Travel Request ----------
@app.route('/travel/<expense_type>', methods=['GET', 'POST'])
@login_required
def travel_expense(expense_type):
    # Mapping expense types to models and templates
    expense_map = {
        'travel': (TravelExpense, 'travel_expense.html'),
        'fuel': (FuelExpense, 'fuel_expense.html'),
        'food': (FoodExpense, 'food.html'),
        'stationary': (StationaryExpense, 'stationary.html'),
        'hotel': (HotelExpense, 'hotel_expense.html'),
        'medical': (MedicalExpense, 'medical_expense.html')
    }
    if expense_type not in expense_map:
        flash('Invalid expense type', 'danger')
        return redirect(url_for('home'))
    model, template = expense_map[expense_type]
    if request.method == 'POST':
        # generic save – we assume form fields match model attributes
        data = request.form.to_dict()
        # remove CSRF etc
        data.pop('csrf_token', None)
        # handle date
        if 'date' in data and data['date']:
            data['date'] = datetime.strptime(data['date'], '%Y-%m-%dT%H:%M')
        # Set default status as Pending for approval
        data['status'] = 'Pending'
        expense = model(**data)
        db.session.add(expense)
        db.session.commit()
        flash('Expense submitted for HR approval', 'success')
        return redirect(url_for('travel_expense', expense_type=expense_type))
    return render_template(f'travel/{template}')

# ---------- My Expenses (View status) ----------
@app.route('/my_expenses')
@login_required
def my_expenses():
    # Get all expenses (for testing - in production, filter by logged-in user)
    travel_expenses = TravelExpense.query.all()
    fuel_expenses = FuelExpense.query.all()
    food_expenses = FoodExpense.query.all()
    stationary_expenses = StationaryExpense.query.all()
    hotel_expenses = HotelExpense.query.all()
    medical_expenses = MedicalExpense.query.all()
    
    return render_template('my_expenses.html', 
        travel_expenses=travel_expenses,
        fuel_expenses=fuel_expenses,
        food_expenses=food_expenses,
        stationary_expenses=stationary_expenses,
        hotel_expenses=hotel_expenses,
        medical_expenses=medical_expenses)

# ---------- HR Approval Routes ----------
@app.route('/hr/approval')
@login_required
@roles_required('admin', 'hr')
def hr_approval():
    # Get all pending expenses and purchases
    travel_expenses = TravelExpense.query.filter_by(status='Pending').all()
    fuel_expenses = FuelExpense.query.filter_by(status='Pending').all()
    food_expenses = FoodExpense.query.filter_by(status='Pending').all()
    stationary_expenses = StationaryExpense.query.filter_by(status='Pending').all()
    hotel_expenses = HotelExpense.query.filter_by(status='Pending').all()
    medical_expenses = MedicalExpense.query.filter_by(status='Pending').all()
    purchases = Purchase.query.filter_by(status='Pending').all()
    
    return render_template('hr/approval.html',
        travel_expenses=travel_expenses,
        fuel_expenses=fuel_expenses,
        food_expenses=food_expenses,
        stationary_expenses=stationary_expenses,
        hotel_expenses=hotel_expenses,
        medical_expenses=medical_expenses,
        purchases=purchases)

@app.route('/hr/approve_expense/<expense_type>/<int:expense_id>', methods=['POST'])
@login_required
def approve_expense(expense_type, expense_id):
    expense_map = {
        'travel': TravelExpense,
        'fuel': FuelExpense,
        'food': FoodExpense,
        'stationary': StationaryExpense,
        'hotel': HotelExpense,
        'medical': MedicalExpense
    }
    if expense_type not in expense_map:
        flash('Invalid expense type', 'danger')
        return redirect(url_for('hr_approval'))
    
    model = expense_map[expense_type]
    expense = model.query.get(expense_id)
    if expense:
        expense.status = 'Approved'
        expense.approved_by = session.get('user_name', 'HR')
        expense.approved_date = datetime.utcnow()
        expense.remarks = request.form.get('remarks', '')
        db.session.commit()
        flash(f'{expense_type.capitalize()} expense approved', 'success')
    else:
        flash('Expense not found', 'danger')
    return redirect(url_for('hr_approval'))

@app.route('/hr/reject_expense/<expense_type>/<int:expense_id>', methods=['POST'])
@login_required
def reject_expense(expense_type, expense_id):
    expense_map = {
        'travel': TravelExpense,
        'fuel': FuelExpense,
        'food': FoodExpense,
        'stationary': StationaryExpense,
        'hotel': HotelExpense,
        'medical': MedicalExpense
    }
    if expense_type not in expense_map:
        flash('Invalid expense type', 'danger')
        return redirect(url_for('hr_approval'))
    
    model = expense_map[expense_type]
    expense = model.query.get(expense_id)
    if expense:
        expense.status = 'Rejected'
        expense.approved_by = session.get('user_name', 'HR')
        expense.approved_date = datetime.utcnow()
        expense.remarks = request.form.get('remarks', '')
        db.session.commit()
        flash(f'{expense_type.capitalize()} expense rejected', 'success')
    else:
        flash('Expense not found', 'danger')
    return redirect(url_for('hr_approval'))

@app.route('/hr/approve_purchase/<int:purchase_id>', methods=['POST'])
@login_required
def approve_purchase(purchase_id):
    purchase = Purchase.query.get(purchase_id)
    if purchase:
        purchase.status = 'Approved'
        purchase.approved_by = session.get('user_name', 'HR')
        purchase.approved_date = datetime.utcnow()
        purchase.remarks = request.form.get('remarks', '')
        db.session.commit()
        flash('Purchase approved', 'success')
    else:
        flash('Purchase not found', 'danger')
    return redirect(url_for('hr_approval'))

@app.route('/hr/reject_purchase/<int:purchase_id>', methods=['POST'])
@login_required
def reject_purchase(purchase_id):
    purchase = Purchase.query.get(purchase_id)
    if purchase:
        purchase.status = 'Rejected'
        purchase.approved_by = session.get('user_name', 'HR')
        purchase.approved_date = datetime.utcnow()
        purchase.remarks = request.form.get('remarks', '')
        db.session.commit()
        flash('Purchase rejected', 'success')
    else:
        flash('Purchase not found', 'danger')
    return redirect(url_for('hr_approval'))

# ---------- HR: Employee Master ----------
@app.route('/hr/employee_master', methods=['GET', 'POST'])
@login_required
@roles_required('admin', 'hr')
def employee_master():
    if request.method == 'POST':
        # create new employee
        emp = Employee(
            code=request.form['code'],
            first_name=request.form['first_name'],
            middle_name=request.form['middle_name'],
            last_name=request.form['last_name'],
            email=request.form['email'],
            mobile=request.form['mobile'],
            dob=datetime.strptime(request.form['dob'], '%Y-%m-%d'),
            doj=datetime.strptime(request.form['doj'], '%Y-%m-%d'),
            status=request.form['status'],
            gender=request.form['gender'],
            location=request.form['location'],
            department=request.form['department'],
            category=request.form['category'],
            designation=request.form['designation'],
            user_profile=request.form['user_profile'],
            week_off=request.form['week_off'],
            bank_ifsc=request.form['bank_ifsc'],
            bank_account=request.form['bank_account'],
            company=request.form['company'],
            grade=request.form['grade'],
            keka_code=request.form['keka_code'],
            ocode=request.form['ocode']
        )
        db.session.add(emp)
        db.session.commit()
        flash('Employee added', 'success')
        return redirect(url_for('employee_list'))
    return render_template('hr/employee_master.html')

@app.route('/hr/employee_edit/<int:emp_id>', methods=['GET', 'POST'])
@login_required
def employee_edit(emp_id):
    emp = Employee.query.get(emp_id)
    if not emp:
        flash('Employee not found', 'danger')
        return redirect(url_for('employee_list'))
    
    if request.method == 'POST':
        emp.code = request.form['code']
        emp.first_name = request.form['first_name']
        emp.middle_name = request.form['middle_name']
        emp.last_name = request.form['last_name']
        emp.email = request.form['email']
        emp.mobile = request.form['mobile']
        emp.dob = datetime.strptime(request.form['dob'], '%Y-%m-%d') if request.form['dob'] else None
        emp.doj = datetime.strptime(request.form['doj'], '%Y-%m-%d') if request.form['doj'] else None
        emp.status = request.form['status']
        emp.gender = request.form['gender']
        emp.location = request.form['location']
        emp.department = request.form['department']
        emp.category = request.form['category']
        emp.designation = request.form['designation']
        emp.user_profile = request.form['user_profile']
        emp.week_off = request.form['week_off']
        emp.bank_ifsc = request.form['bank_ifsc']
        emp.bank_account = request.form['bank_account']
        emp.company = request.form['company']
        emp.grade = request.form['grade']
        emp.keka_code = request.form['keka_code']
        emp.ocode = request.form['ocode']
        
        db.session.commit()
        flash('Employee updated successfully', 'success')
        return redirect(url_for('employee_list'))
    
    return render_template('hr/employee_master.html', employee=emp)

@app.route('/hr/employee_list')
@login_required
@roles_required('admin', 'hr')
def employee_list():
    employees = Employee.query.all()
    return render_template('hr/employee_list.html', employees=employees)

@app.route('/hr/employee_detail/<int:emp_id>')
@login_required
@roles_required('admin', 'hr')
def employee_detail(emp_id):
    emp = Employee.query.get(emp_id)
    if not emp:
        flash('Employee not found', 'danger')
        return redirect(url_for('employee_list'))
    return render_template('hr/employee_detail.html', employee=emp)

# ---------- Purchase ----------
@app.route('/purchase/<category>', methods=['GET', 'POST'])
@login_required
def purchase(category):
    categories = ['stationary', 'goodwill', 'holidays', 'material', 'other']
    if category not in categories:
        flash('Invalid category', 'danger')
        return redirect(url_for('home'))
    if request.method == 'POST':
        data = request.form.to_dict()
        data['category'] = category
        if 'date' in data and data['date']:
            data['date'] = datetime.strptime(data['date'], '%Y-%m-%dT%H:%M')
        # Set default status as Pending for approval
        data['status'] = 'Pending'
        purchase = Purchase(**data)
        db.session.add(purchase)
        db.session.commit()
        flash('Purchase submitted for HR approval', 'success')
        return redirect(url_for('purchase', category=category))
    return render_template(f'purchase/{category}.html')

# ---------- My Purchases (View status) ----------
@app.route('/my_purchases')
@login_required
def my_purchases():
    # Get all purchases (for testing - in production, filter by logged-in user)
    purchases = Purchase.query.all()
    return render_template('my_purchases.html', purchases=purchases)

# ---------- Export Routes ----------
@app.route('/export_expenses')
@login_required
@roles_required('admin', 'hr')
def export_expenses():
    # Get all expenses
    travel_expenses = TravelExpense.query.all()
    fuel_expenses = FuelExpense.query.all()
    food_expenses = FoodExpense.query.all()
    stationary_expenses = StationaryExpense.query.all()
    hotel_expenses = HotelExpense.query.all()
    medical_expenses = MedicalExpense.query.all()
    
    # Create Excel file manually (simple CSV with .xls extension)
    import io
    output = io.StringIO()
    
    # Write header
    output.write("ID\tType\tEmployee\tDepartment\tDate\tAmount\tStatus\tApproved By\n")
    
    # Travel expenses
    for exp in travel_expenses:
        output.write(f"{exp.id}\tTravel\t{exp.emp_name}\t{exp.department or ''}\t{exp.date.strftime('%d-%m-%Y') if exp.date else ''}\t{exp.amount}\t{exp.status or 'Pending'}\t{exp.approved_by or ''}\n")
    
    # Fuel expenses
    for exp in fuel_expenses:
        output.write(f"{exp.id}\tFuel\t{exp.emp_name}\t{exp.department or ''}\t{exp.date.strftime('%d-%m-%Y') if exp.date else ''}\t{exp.amount}\t{exp.status or 'Pending'}\t{exp.approved_by or ''}\n")
    
    # Food expenses
    for exp in food_expenses:
        output.write(f"{exp.id}\tFood\t{exp.emp_name}\t{exp.department or ''}\t{exp.date.strftime('%d-%m-%Y') if exp.date else ''}\t{exp.amount}\t{exp.status or 'Pending'}\t{exp.approved_by or ''}\n")
    
    # Stationary expenses
    for exp in stationary_expenses:
        output.write(f"{exp.id}\tStationary\t{exp.emp_name}\t{exp.department or ''}\t{exp.date.strftime('%d-%m-%Y') if exp.date else ''}\t{exp.amount}\t{exp.status or 'Pending'}\t{exp.approved_by or ''}\n")
    
    # Hotel expenses
    for exp in hotel_expenses:
        output.write(f"{exp.id}\tHotel\t{exp.emp_name}\t{exp.department or ''}\t{exp.date.strftime('%d-%m-%Y') if exp.date else ''}\t{exp.amount}\t{exp.status or 'Pending'}\t{exp.approved_by or ''}\n")
    
    # Medical expenses
    for exp in medical_expenses:
        output.write(f"{exp.id}\tMedical\t{exp.emp_name}\t{exp.department or ''}\t{exp.date.strftime('%d-%m-%Y') if exp.date else ''}\t{exp.amount}\t{exp.status or 'Pending'}\t{exp.approved_by or ''}\n")
    
    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=expenses.xls"
    response.headers["Content-type"] = "application/vnd.ms-excel"
    return response

@app.route('/export_purchases')
@login_required
@roles_required('admin', 'hr')
def export_purchases():
    purchases = Purchase.query.all()
    
    # Create Excel file
    import io
    output = io.StringIO()
    
    # Write header
    output.write("ID\tCategory\tEmployee\tDepartment\tDate\tShop Name\tAmount\tStatus\tApproved By\n")
    
    for purch in purchases:
        output.write(f"{purch.id}\t{purch.category}\t{purch.emp_name}\t{purch.department or ''}\t{purch.date.strftime('%d-%m-%Y') if purch.date else ''}\t{purch.shop_name or ''}\t{purch.amount}\t{purch.status or 'Pending'}\t{purch.approved_by or ''}\n")
    
    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=purchases.xls"
    response.headers["Content-type"] = "application/vnd.ms-excel"
    return response

# ---------- Dashboard: Profile ----------
@app.route('/dashboard/profile')
@login_required
def profile():
    user = User.query.get(session['user_id'])
    # For demo, we show user data; in real app, you might fetch employee details linked to user.
    return render_template('dashboard/profile.html', user=user)

# ---------- Create tables ----------
with app.app_context():
    db.create_all()
    # Create a default user if not exists (for testing)
    if not User.query.filter_by(email='hr@djmalpani.com').first():
        default_user = User(email='hr@djmalpani.com', password='password', name='HR Manager', role='hr')
        db.session.add(default_user)
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)

