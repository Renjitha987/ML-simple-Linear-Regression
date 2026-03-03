from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import numpy as np

app = Flask(__name__)
app.secret_key = "supersecretkey"

model = pickle.load(open("model.pkl", "rb"))

# Fake user database (temporary)
users = {}

@app.route('/')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template("home.html")

@app.route('/predict', methods=['POST'])
def predict():
    if 'user' not in session:
        return redirect(url_for('login'))

    value = float(request.form['input_value'])
    prediction = model.predict(np.array([[value]]))
    result = prediction[0][0]

    return render_template(
        "home.html",
        prediction_text=f"Predicted Calories: {result:.2f}"
    )

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and users[username]['password'] == password:
            session['user'] = username
            return redirect(url_for('home'))
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        phone = request.form['phone']
        age = request.form['age']
        gender = request.form['gender']
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            return render_template("register.html", error="Passwords do not match!")

        users[username] = {
            "fullname": fullname,
            "email": email,
            "phone": phone,
            "age": age,
            "gender": gender,
            "password": password
        }

        return redirect(url_for('login'))

    return render_template("register.html")

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)