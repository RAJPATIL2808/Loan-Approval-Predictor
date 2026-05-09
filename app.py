from flask import Flask, render_template, request, redirect, url_for
import pickle
import mysql.connector

app = Flask(__name__)

# ================= LOAD ML MODEL =================

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# ================= MYSQL CONNECTION =================

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="loan_db"
)

cursor = db.cursor()

# ================= LOGIN PAGE =================

@app.route('/')
def login():
    return render_template("login.html")

# ================= LOGIN CHECK =================

@app.route('/login', methods=['POST'])
def login_check():

    username = request.form['username']
    password = request.form['password']

    # LOGIN VALIDATION

    if username == "raj" and password == "1234":
        return redirect(url_for('home'))

    else:
        return render_template(
            "login.html",
            error="Invalid Username or Password ❌"
        )

# ================= HOME PAGE =================

@app.route('/home')
def home():
    return render_template(
        "index.html",
        prediction=""
    )

# ================= PREDICTION =================

@app.route('/predict', methods=['POST'])
def predict():

    # FORM DATA

    name = request.form['name']

    Age = int(request.form['age'])
    Annual_Income = int(request.form['income'])
    Spending_Score = int(request.form['score'])
    Credit_Score = int(request.form['credit'])
    Loan_Amount = int(request.form['loan'])

    # ML INPUT

    inputes = [[
        Age,
        Annual_Income,
        Spending_Score,
        Credit_Score,
        Loan_Amount
    ]]

    # PREDICTION

    pre = model.predict(inputes)

    # RESULT

    if pre[0] == 0:
        result = "Loan Not Approved ❌"

    else:
        result = "Loan Approved ✅"

    # STORE IN MYSQL

    sql = """
    INSERT INTO predictions (name, age, result)
    VALUES (%s, %s, %s)
    """

    values = (name, Age, result)

    cursor.execute(sql, values)

    db.commit()

    # RETURN RESULT

    return render_template(
        "index.html",
        prediction=result
    )

# ================= DASHBOARD =================

@app.route('/dashboard')
def dashboard():

    # TOTAL PREDICTIONS

    cursor.execute(
        "SELECT COUNT(*) FROM predictions"
    )

    total = cursor.fetchone()[0]

    # APPROVED LOANS

    cursor.execute(
        "SELECT COUNT(*) FROM predictions WHERE result='Loan Approved ✅'"
    )

    approved = cursor.fetchone()[0]

    # REJECTED LOANS

    cursor.execute(
        "SELECT COUNT(*) FROM predictions WHERE result='Loan Not Approved ❌'"
    )

    rejected = cursor.fetchone()[0]

    # ALL RECORDS

    cursor.execute(
        "SELECT * FROM predictions ORDER BY id DESC"
    )

    data = cursor.fetchall()

    # RENDER DASHBOARD

    return render_template(
        "dashboard.html",
        total=total,
        approved=approved,
        rejected=rejected,
        data=data
    )

# ================= RUN APP =================

if __name__ == "__main__":
    app.run(debug=True)