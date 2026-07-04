from flask import Flask, render_template, request, redirect, url_for, session, flash, make_response, render_template_string, Response
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from xhtml2pdf import pisa
from flask_mail import Mail, Message
from io import StringIO
from io import BytesIO
import csv
import numpy as np
import pandas as pd
import pickle
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rutuja@10",
        database="ai_health"
    )

def is_admin():
    return session.get('username') == 'admin'

#load database===================
sym_des = pd.read_csv("datasets/symtoms_df.csv")
precautions = pd.read_csv("datasets/precautions_df.csv")
workout = pd.read_csv("datasets/workout_df.csv")
description = pd.read_csv("datasets/description.csv")
medications = pd.read_csv('datasets/medications.csv')
diets = pd.read_csv("datasets/diets.csv")
#load model======================
svc = pickle.load(open('models/svc.pkl','rb'))


app = Flask(__name__)
app.secret_key = 'ai_health_2025_key'  # Needed for session handling
users = {} 

def load_medicines():
    medicines = []
    with open('datasets/medicines.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            medicines.append({
                'name': row['name'].strip(),
                'price': float(row['price']),
                'category': row['category'].strip(),
                'description': row['description'].strip()
            })
    return medicines

# ⬇️ Load all medicines into a global variable
all_medicines = load_medicines()


app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'rutujamali9699@gmail.com'
app.config['MAIL_PASSWORD'] = 'dwub tvsa gzgt zyda'
app.config['MAIL_DEFAULT_SENDER'] = 'rutujamali9699@gmail.com'

mail = Mail(app)

# DB connection helper
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rutuja@10",
        database="ai_health"
    )

def get_user_email(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT email FROM users WHERE id = %s", (user_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result[0] if result else None

#============================================================
# custome and helping functions
#==========================helper funtions================
def helper(dis):
    desc = description[description['Disease'] == dis]['Description']
    desc = " ".join([w for w in desc])

    pre = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
    pre = [col for col in pre.values]

    med = medications[medications['Disease'] == dis]['Medications']
    med = [med for med in med.values]

    die = diets[diets['Disease'] == dis]['Diet']
    die = [die for die in die.values]

    wrkout = workout[workout['disease'] == dis] ['workout']


    return desc,pre,med,die,wrkout
    1111

symptoms_dict = {'itching': 0, 'skin_rash': 1, 'nodal_skin_eruptions': 2, 'continuous_sneezing': 3, 'shivering': 4, 'chills': 5, 'joint_pain': 6, 'stomach_pain': 7, 'acidity': 8, 'ulcers_on_tongue': 9, 'muscle_wasting': 10, 'vomiting': 11, 'burning_micturition': 12, 'spotting_ urination': 13, 'fatigue': 14, 'weight_gain': 15, 'anxiety': 16, 'cold_hands_and_feets': 17, 'mood_swings': 18, 'weight_loss': 19, 'restlessness': 20, 'lethargy': 21, 'patches_in_throat': 22, 'irregular_sugar_level': 23, 'cough': 24, 'high_fever': 25, 'sunken_eyes': 26, 'breathlessness': 27, 'sweating': 28, 'dehydration': 29, 'indigestion': 30, 'headache': 31, 'yellowish_skin': 32, 'dark_urine': 33, 'nausea': 34, 'loss_of_appetite': 35, 'pain_behind_the_eyes': 36, 'back_pain': 37, 'constipation': 38, 'abdominal_pain': 39, 'diarrhoea': 40, 'mild_fever': 41, 'yellow_urine': 42, 'yellowing_of_eyes': 43, 'acute_liver_failure': 44, 'fluid_overload': 45, 'swelling_of_stomach': 46, 'swelled_lymph_nodes': 47, 'malaise': 48, 'blurred_and_distorted_vision': 49, 'phlegm': 50, 'throat_irritation': 51, 'redness_of_eyes': 52, 'sinus_pressure': 53, 'runny_nose': 54, 'congestion': 55, 'chest_pain': 56, 'weakness_in_limbs': 57, 'fast_heart_rate': 58, 'pain_during_bowel_movements': 59, 'pain_in_anal_region': 60, 'bloody_stool': 61, 'irritation_in_anus': 62, 'neck_pain': 63, 'dizziness': 64, 'cramps': 65, 'bruising': 66, 'obesity': 67, 'swollen_legs': 68, 'swollen_blood_vessels': 69, 'puffy_face_and_eyes': 70, 'enlarged_thyroid': 71, 'brittle_nails': 72, 'swollen_extremeties': 73, 'excessive_hunger': 74, 'extra_marital_contacts': 75, 'drying_and_tingling_lips': 76, 'slurred_speech': 77, 'knee_pain': 78, 'hip_joint_pain': 79, 'muscle_weakness': 80, 'stiff_neck': 81, 'swelling_joints': 82, 'movement_stiffness': 83, 'spinning_movements': 84, 'loss_of_balance': 85, 'unsteadiness': 86, 'weakness_of_one_body_side': 87, 'loss_of_smell': 88, 'bladder_discomfort': 89, 'foul_smell_of urine': 90, 'continuous_feel_of_urine': 91, 'passage_of_gases': 92, 'internal_itching': 93, 'toxic_look_(typhos)': 94, 'depression': 95, 'irritability': 96, 'muscle_pain': 97, 'altered_sensorium': 98, 'red_spots_over_body': 99, 'belly_pain': 100, 'abnormal_menstruation': 101, 'dischromic _patches': 102, 'watering_from_eyes': 103, 'increased_appetite': 104, 'polyuria': 105, 'family_history': 106, 'mucoid_sputum': 107, 'rusty_sputum': 108, 'lack_of_concentration': 109, 'visual_disturbances': 110, 'receiving_blood_transfusion': 111, 'receiving_unsterile_injections': 112, 'coma': 113, 'stomach_bleeding': 114, 'distention_of_abdomen': 115, 'history_of_alcohol_consumption': 116, 'fluid_overload.1': 117, 'blood_in_sputum': 118, 'prominent_veins_on_calf': 119, 'palpitations': 120, 'painful_walking': 121, 'pus_filled_pimples': 122, 'blackheads': 123, 'scurring': 124, 'skin_peeling': 125, 'silver_like_dusting': 126, 'small_dents_in_nails': 127, 'inflammatory_nails': 128, 'blister': 129, 'red_sore_around_nose': 130, 'yellow_crust_ooze': 131}
diseases_list = {15: 'Fungal infection', 4: 'Allergy', 16: 'GERD', 9: 'Chronic cholestasis', 14: 'Drug Reaction', 33: 'Peptic ulcer diseae', 1: 'AIDS', 12: 'Diabetes ', 17: 'Gastroenteritis', 6: 'Bronchial Asthma', 23: 'Hypertension ', 30: 'Migraine', 7: 'Cervical spondylosis', 32: 'Paralysis (brain hemorrhage)', 28: 'Jaundice', 29: 'Malaria', 8: 'Chicken pox', 11: 'Dengue', 37: 'Typhoid', 40: 'hepatitis A', 19: 'Hepatitis B', 20: 'Hepatitis C', 21: 'Hepatitis D', 22: 'Hepatitis E', 3: 'Alcoholic hepatitis', 36: 'Tuberculosis', 10: 'Common Cold', 34: 'Pneumonia', 13: 'Dimorphic hemmorhoids(piles)', 18: 'Heart attack', 39: 'Varicose veins', 26: 'Hypothyroidism', 24: 'Hyperthyroidism', 25: 'Hypoglycemia', 31: 'Osteoarthristis', 5: 'Arthritis', 0: '(vertigo) Paroymsal  Positional Vertigo', 2: 'Acne', 38: 'Urinary tract infection', 35: 'Psoriasis', 27: 'Impetigo'}

# Model Prediction function
def get_predicted_value(patient_symptoms):
    input_vector = np.zeros(len(symptoms_dict))
    for item in patient_symptoms:
        input_vector[symptoms_dict[item]] = 1
    return diseases_list[svc.predict([input_vector])[0]]


#creating routes===============
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.', 'error')

    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm = request.form['confirm_password']

        if password != confirm:
            flash('Passwords do not match.', 'error')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)

        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", (username, email, hashed_password))
            conn.commit()
            flash('Account created successfully. Please log in.', 'success')
        except mysql.connector.errors.IntegrityError:
            flash('Username or email already exists.', 'error')
        finally:
            cursor.close()
            conn.close()

        return redirect(url_for('login'))
    return render_template('register.html')
    

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')



@app.route('/predict', methods=['POST'])
def predict():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    symptoms = request.form.get('symptoms')
    if not symptoms:
        flash('Please enter symptoms.', 'error')
        return redirect(url_for('home'))

    user_symptoms = [s.strip() for s in symptoms.split(',')]
    user_symptoms = [symptom.strip("[]' ") for symptom in user_symptoms]

    predicted_disease = get_predicted_value(user_symptoms)
    desc, pre, med, die, wrkout = helper(predicted_disease)

    # Safe parsing to avoid list/array/None issues
    precautions_str = ', '.join(str(item) for item in pre[0]) if pre and len(pre[0]) > 0 else ''
    medications_str = ', '.join(str(item) for item in med) if med else ''
    diets_str = ', '.join(str(item) for item in die) if die else ''
    workouts_str = ', '.join(str(item) for item in wrkout) if wrkout is not None and len(wrkout) > 0 else ''

    # Save prediction to DB
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions (user_id, symptoms, predicted_disease, description, precautions, medications, diets, workouts)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        session['user_id'],
        symptoms,
        predicted_disease,
        desc,
        precautions_str,
        medications_str,
        diets_str,
        workouts_str
    ))
    conn.commit()
    cursor.close()
    conn.close()

    # Prepare email content
    user_email = get_user_email(session['user_id'])  # function you create
    
    if user_email:
        msg = Message(
            subject="Your AI Health Prediction Result",
            recipients=[user_email],
            sender=app.config['MAIL_DEFAULT_SENDER']
        )
    
        msg.body = f"""Hello {session['username']},

    Here is your health prediction result:

    Predicted Disease: {predicted_disease}
    Description: {desc}
    Precautions: {precautions_str}
    Medications: {medications_str}
    Diets: {diets_str}
    Workouts: {workouts_str}

    Stay healthy!
    AI-Based Health Diagnostic System
    """

        msg.html = f"""
        <h3>Hello {session['username']},</h3>
        <p>Here is your health prediction result:</p>
        <ul>
          <li><strong>Predicted Disease:</strong> {predicted_disease}</li>
          <li><strong>Description:</strong> {desc}</li>
          <li><strong>Precautions:</strong> {precautions_str}</li>
          <li><strong>Medications:</strong> {medications_str}</li>
          <li><strong>Diets:</strong> {diets_str}</li>
          <li><strong>Workouts:</strong> {workouts_str}</li>
        </ul>
        <p>Stay healthy!<br><em>— AI-Based Health Diagnostic System</em></p>
        """

        mail.send(msg)

    return render_template("home.html", predicted_disease=predicted_disease, dis_des=desc,
                           dis_pre=pre[0] if pre and isinstance(pre[0], (list, tuple)) else [], dis_med=med, dis_diet=die, dis_wrkout=wrkout)


@app.route('/history', methods=['GET', 'POST'])
def history():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Default query
    query = """
        SELECT * FROM predictions WHERE user_id = %s
    """
    filters = [session['user_id']]

    # Apply search and filters
    if request.method == 'POST':
        search = request.form.get('search', '').strip()
        date_from = request.form.get('date_from')
        date_to = request.form.get('date_to')
        sort_order = request.form.get('sort', 'desc')

        if search:
            query += " AND (symptoms LIKE %s OR predicted_disease LIKE %s)"
            filters += [f"%{search}%", f"%{search}%"]

        if date_from:
            query += " AND created_at >= %s"
            filters.append(date_from)
        if date_to:
            query += " AND created_at <= %s"
            filters.append(date_to)

        query += f" ORDER BY created_at {sort_order.upper()}"
    else:
        query += " ORDER BY created_at DESC"

    cursor.execute(query, filters)
    history = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("history.html", history=history)

@app.route('/medicine', methods=['GET', 'POST'])
def medicine():
    all_medicines = load_medicines()

    # Get filters from query params
    search = request.args.get('search', '').lower()
    category = request.args.get('category', 'all')
    sort = request.args.get('sort', '')

    # Apply search
    if search:
        all_medicines = [m for m in all_medicines if search in m['name'].lower()]

    # Apply category filter
    if category != 'all':
        all_medicines = [m for m in all_medicines if m['category'].lower() == category.lower()]

    # Apply price sort
    if sort == 'low':
        all_medicines.sort(key=lambda x: x['price'])
    elif sort == 'high':
        all_medicines.sort(key=lambda x: x['price'], reverse=True)

    # Get unique categories for filter dropdown
    categories = sorted(set(m['category'] for m in load_medicines()))
    
    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        address = request.form['address']
        cart_summary = request.form['cart_summary']

        total_price = 0
        selected_meds = []

        for line in cart_summary.strip().split('\n'):
            parts = line.split('×')
            if len(parts) == 2:
                name = parts[0].strip()
                qty_price = parts[1].split('– ₹')
                qty = int(qty_price[0].strip())
                price = float(qty_price[1].strip())
                total_price += price
                selected_meds.append((name, qty, price))

        # Store to database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO medicine_orders (user_id, full_name, email, address, medicines, total_amount)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (session['user_id'], full_name, email, address, cart_summary, total_price))
        conn.commit()
        cursor.close()
        conn.close()

        # Email the user
        message_body = f"""
Hello {full_name},

Thank you for your order from the AI-Based Health Diagnostic System.

📦 Order Summary:
{cart_summary}

📍 Delivery Address:
{address}

💰 Total: ₹{total_price:.2f}

We’ll process your order shortly.
"""
        msg = Message(subject="Your Medicine Order Confirmation", recipients=[email], body=message_body)
        mail.send(msg)

        flash("Order placed successfully and confirmation email sent!", "success")
        return redirect(url_for('medicine'))

    # GET method logic with filters
    search = request.args.get('search', '').lower()
    category = request.args.get('category', 'all')
    sort = request.args.get('sort', '')
    if search:
        all_medicines = [m for m in all_medicines if search in m['name'].lower()]
    if category != 'all':
        all_medicines = [m for m in all_medicines if m['category'].lower() == category.lower()]
    if sort == 'low':
        all_medicines.sort(key=lambda x: x['price'])
    elif sort == 'high':
        all_medicines.sort(key=lambda x: x['price'], reverse=True)

    categories = sorted(set(m['category'] for m in load_medicines()))
    return render_template('medicine.html', medicines=all_medicines, categories=categories)

@app.route('/doctors', methods=['GET', 'POST'])
def doctors_public():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        phone = request.form['phone']
        preferred_date = request.form['preferred_date']
        symptoms = request.form['symptoms']
        assigned_doctor = request.form['assigned_doctor']
        
        # 🔁 Step: Check for existing appointment
        cursor.execute("""
            SELECT COUNT(*) AS count FROM appointments
            WHERE assigned_doctor = %s AND preferred_date = %s
        """, (assigned_doctor, preferred_date))
        result = cursor.fetchone()

        if result['count'] >= 1:
            flash(f'Dr. {assigned_doctor} is already booked on {preferred_date}. Please choose another date.', 'error')
            return redirect(url_for('doctors_public'))
        
        cursor.execute("""
            INSERT INTO appointments (full_name, email, phone, preferred_date, symptoms, assigned_doctor)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (full_name, email, phone, preferred_date, symptoms, assigned_doctor))
        conn.commit()
    
        msg = Message(
        subject="Appointment Confirmation - AI Health Diagnostic",
        recipients=[email],
        sender=app.config['MAIL_DEFAULT_SENDER']
        )
        msg.body = f"""Hello {full_name},
 Your appointment with Dr. {assigned_doctor} has been confirmed.

 🗓 Date: {preferred_date}
📋 Symptoms: {symptoms}

 We will contact you for any further updates.
 Thank you for choosing our service!

 — AI-Based Health Diagnostic System
 """
        mail.send(msg)
        flash('Appointment booked with Dr. ' + assigned_doctor, 'success')
        return redirect(url_for('doctors_public'))

    cursor.execute("SELECT name, specialization, email, phone FROM doctors ORDER BY id DESC")
    doctors = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('doctors.html', doctors=doctors)


@app.route('/book-appointment', methods=['POST'])
def book_appointment():
    full_name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    preferred_date = request.form['date']
    symptoms = request.form['symptoms']

    # Step 1: Predict disease
    user_symptoms = [s.strip() for s in symptoms.split(',')]
    predicted_disease = get_predicted_value(user_symptoms)

    # Step 2: Map disease to specialization
    disease_to_specialist = {
        "Diabetes": "Endocrinology",
        "Hypertension": "Cardiology",
        "Acne": "Dermatology",
        "Asthma": "Pulmonology",
        "Migraine": "Neurology",
        "Pneumonia": "Pulmonology",
        "Heart attack": "Cardiology",
        "Cervical spondylosis": "Orthopedics",
        "Fungal infection": "Dermatology",
        "Chronic cholestasis": "Gastroenterology"
        # Add more as needed
    }

    specialization = disease_to_specialist.get(predicted_disease, "General Physician")

    # Step 3: Get doctor with that specialization
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT name FROM doctors WHERE LOWER(specialization) = %s LIMIT 1", (specialization.lower(),))
    doctor_row = cursor.fetchone()
    assigned_doctor =  request.form.get('assigned_doctor', 'Unassigned')

    # Step 4: Save appointment
    cursor.execute("""
        INSERT INTO appointments (full_name, email, phone, preferred_date, symptoms, assigned_doctor)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (full_name, email, phone, preferred_date, symptoms, assigned_doctor))
    conn.commit()
    cursor.close()
    conn.close()

    # Step 5: Show confirmation
    flash(f'Appointment booked successfully! Assigned Doctor: {assigned_doctor}', 'success')
    return redirect(url_for('dashboard'))

@app.route('/appointments')
def view_appointments():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM appointments ORDER BY preferred_date ASC")
    appointments = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("appointments.html", appointments=appointments)

@app.route('/get-doctor', methods=['POST'])
def get_doctor():
    data = request.get_json()
    symptoms = data.get('symptoms', '')
    user_symptoms = [s.strip() for s in symptoms.split(',')]
    predicted_disease = get_predicted_value(user_symptoms)

    disease_to_specialist = {
        "Diabetes": "Endocrinology",
        "Hypertension": "Cardiology",
        "Acne": "Dermatology",
        "Asthma": "Pulmonology",
        "Migraine": "Neurology",
        "Pneumonia": "Pulmonology",
        "Heart attack": "Cardiology",
        "Cervical spondylosis": "Orthopedics",
        "Fungal infection": "Dermatology",
        "Chronic cholestasis": "Gastroenterology"
    }

    specialization = disease_to_specialist.get(predicted_disease, "General Physician")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT name FROM doctors WHERE LOWER(specialization) = %s LIMIT 1", (specialization.lower(),))
    doctor_row = cursor.fetchone()
    cursor.close()
    conn.close()

    assigned_doctor = doctor_row['name'] if doctor_row else "Unassigned"
    return jsonify({'assigned_doctor': assigned_doctor})

@app.route('/order-history', methods=['GET', 'POST'])
def order_history():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    search_query = request.form.get('search', '')
    filter_date = request.form.get('filter_date', '')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM medicine_orders WHERE user_id = %s"
    params = [session['user_id']]

    if search_query:
        query += " AND medicines LIKE %s"
        params.append(f"%{search_query}%")

    if filter_date:
        query += " AND DATE(order_date) = %s"
        params.append(filter_date)

    query += " ORDER BY order_date DESC"
    cursor.execute(query, params)
    orders = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("order_history.html", orders=orders, search=search_query, filter_date=filter_date)

@app.route('/download-order/<int:order_id>')
def download_order(order_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM medicine_orders WHERE id = %s AND user_id = %s", (order_id, session['user_id']))
    order = cursor.fetchone()
    cursor.close()
    conn.close()

    if not order:
        return "Order not found", 404

    # Render HTML from template
    html = render_template("order_pdf_template.html", order=order)

    # Create PDF
    pdf = BytesIO()
    pisa.CreatePDF(html, dest=pdf)
    pdf.seek(0)

    # Send as downloadable file
    response = make_response(pdf.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'attachment; filename=order_{order_id}.pdf'
    return response

@app.route('/admin')
def admin_panel():
    if not is_admin():
        flash("Unauthorized access", "error")
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Get all orders
    cursor.execute("SELECT * FROM medicine_orders ORDER BY order_date DESC")
    all_orders = cursor.fetchall()

    # Chart data
    cursor.execute("""
        SELECT DATE(order_date) as day, COUNT(*) as count
        FROM medicine_orders
        GROUP BY DATE(order_date)
        ORDER BY day ASC
    """)
    stats = cursor.fetchall()

    chart_data = {
        "labels": [row['day'].strftime('%d %b') for row in stats],
        "values": [row['count'] for row in stats]
    }

    # 🔍 Search / Filter patients
    patient_search = request.args.get('patient_search', '').strip().lower()
    doctor_filter = request.args.get('doctor_filter', '').strip().lower()

    query = "SELECT * FROM patients WHERE 1=1"
    params = []

    if patient_search:
        query += " AND (LOWER(full_name) LIKE %s OR LOWER(email) LIKE %s)"
        params += [f"%{patient_search}%", f"%{patient_search}%"]

    if doctor_filter:
        query += " AND LOWER(assigned_doctor) LIKE %s"
        params.append(f"%{doctor_filter}%")

    query += " ORDER BY created_at DESC"
    cursor.execute(query, params)
    all_patients = cursor.fetchall()
    
    cursor.execute("SELECT * FROM doctors ORDER BY id DESC")
    doctors = cursor.fetchall()
    
    cursor.close()
    conn.close()

    return render_template('admin.html', orders=all_orders, patients=all_patients, chart_data=chart_data, doctors=doctors)

@app.route('/admin/export-patients')
def export_patients():
    if not is_admin():
        flash("Unauthorized", "error")
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT full_name, gender, age, phone, email, address, medical_history, assigned_doctor, created_at FROM patients")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    si = StringIO()
    writer = csv.writer(si)
    writer.writerow(['Full Name', 'Gender', 'Age', 'Phone', 'Email', 'Address', 'Medical History', 'Assigned Doctor', 'Created At'])

    for row in rows:
        writer.writerow(row)

    output = si.getvalue()
    return Response(output,
                    mimetype="text/csv",
                    headers={"Content-Disposition": "attachment;filename=all_patients.csv"})

@app.route('/admin/delete-patient/<int:patient_id>', methods=['POST'])
def delete_patient(patient_id):
    if not is_admin():
        flash("Unauthorized access", "error")
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id = %s", (patient_id,))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Patient record deleted successfully!", "success")
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/edit-patient/<int:patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    if not is_admin():
        flash("Unauthorized access", "error")
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        full_name = request.form['full_name']
        gender = request.form['gender']
        age = request.form['age']
        phone = request.form['phone']
        email = request.form['email']
        address = request.form['address']
        history = request.form['medical_history']
        doctor = request.form['assigned_doctor']

        cursor.execute("""
            UPDATE patients SET full_name=%s, gender=%s, age=%s, phone=%s,
            email=%s, address=%s, medical_history=%s, assigned_doctor=%s
            WHERE id = %s
        """, (full_name, gender, age, phone, email, address, history, doctor, patient_id))
        conn.commit()
        cursor.close()
        conn.close()

        flash("Patient record updated successfully.", "success")
        return redirect(url_for('admin_dashboard'))

    cursor.execute("SELECT * FROM patients WHERE id = %s", (patient_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()

    if not patient:
        return "Patient not found", 404

    return render_template('edit_patient.html', patient=patient)

@app.route('/patients', methods=['GET', 'POST'])
def patients():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        full_name = request.form['full_name']
        gender = request.form['gender']
        age = request.form['age']
        phone = request.form['phone']
        email = request.form['email']
        address = request.form['address']
        history = request.form['medical_history']
        assigned_doctor = request.form['assigned_doctor']

        cursor.execute("SELECT * FROM patients WHERE user_id = %s", (user_id,))
        existing = cursor.fetchone()

        if existing:
            cursor.execute("""
                UPDATE patients SET full_name=%s, gender=%s, age=%s, phone=%s,
                email=%s, address=%s, medical_history=%s, assigned_doctor=%s WHERE user_id=%s
            """, (full_name, gender, age, phone, email, address, history, assigned_doctor, user_id))
            flash("Your patient record has been updated!", "success")
        else:
            cursor.execute("""
                INSERT INTO patients (user_id, full_name, gender, age, phone, email, address, medical_history, assigned_doctor)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (user_id, full_name, gender, age, phone, email, address, history, assigned_doctor))
            flash("Your patient record has been saved!", "success")

        conn.commit()
        return redirect(url_for('patients'))

    cursor.execute("SELECT * FROM patients WHERE user_id = %s", (user_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('patients.html', patient=patient)



# Additional routes (optional)

@app.route('/about')
def about():
    return render_template('about.html')




# python main
if __name__=="__main__":
    app.run(debug=True)