from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import datetime

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///user_data.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = None #Fix

db = SQLAlchemy(app)


# Classes

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(30), nullable=True)
    business_name = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(128), nullable=False)
    account_created = db.Column(db.DateTime, default=datetime.now(datetime.UTC))
    
    def hash_password(self, password_input):
        return generate_password_hash(password_input)
    
    def check_password(self, password_input):
        return check_password_hash(password_input)
    
    def __repr__(self):
        return f"User {self.id}: {self.business_name}"


# Routing

@app.route("/")
def home():
    return "<h1>Hello, Flask!</h1>"

if __name__ == "__main__":
    app.run(debug=True)