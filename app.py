#Hello
from flask import Flask, render_template, request, redirect, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import datetime

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///user_data.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "secret_key" #Fix

db = SQLAlchemy(app)


# Classes

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(30), nullable=False)
    business_name = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(128), nullable=False)
    account_created = db.Column(db.DateTime, default=datetime.UTC)
    
    def hash_password(self, password_input):
        return generate_password_hash(password_input)
    
    def check_password(self, password_input):
        return check_password_hash(password_input)
    
    def __repr__(self):
        return f"User {self.id}: {self.business_name}"


# Routing

@app.route("/")
def home():
    session.clear()
    return render_template("index.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        user_email = request.form.get("user_email")
        user_pass = request.form.get("password")
        user = User.query.filter_by(email=user_email).first()
        if user and user.check_password_hash(user_pass):
            session["user_email"] = user.email
            session["user_id"] = user.id
            session["user_first_name"] = user.first_name
            return redirect(url_for("/")) # redirect to dashboard home page
        else:
            return redirect(url_for("/"))
    else:
        return render_template("login.html")
        

@app.route("/register", methods=["POST", "GET"])
def register():
    if request.method == "POST":
        user_email = request.form["email"]
        user_first_name = request.form["first_name"]
        user_last_name = request.form["last_name"]
        user_business_name = request.form["business_name"]
        user_pass = request.form["password"]
        existing_user = User.query.filter_by(email=user_email).first()
        if existing_user:
            return redirect(url_for("register"))
        else:
            new_user = User(
                email=user_email,
                first_name=user_first_name,
                last_name=user_last_name,
                business_name=user_business_name,
                password=user_pass,
            )
            new_user.password = new_user.hash_password(user_pass)
            try:
                db.session.add(new_user)
                db.session.commit()
                session["user_email"] = new_user.email
                session["user_id"] = new_user.id
                session["user_first_name"] = new_user.first_name
                return redirect("/login")
            except Exception as e:
                print(f"ERROR: {e}")
                return f"Error: {e}"
    else:
        return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)