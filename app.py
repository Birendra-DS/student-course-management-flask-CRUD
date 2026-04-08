from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)           # this file is the main program, stored in app variable

# Connecting to database
app.config["SQLALCHEMY_DATABASE_URI"] ="sqlite:///student_management.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False        # ⁉️why this code and what if I make spellign msitake
# connect database system to main app
db = SQLAlchemy(app)

# Creating Model
    # Model is a python code that represent database table
    # Model for table student
class Student(db.Model):
    __tablename__ = "student"
    student_id = db.Column(db.Integer,primary_key=True, autoincrement=True)
    roll_number = db.Column(db.String, unique=True, nullable=False)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String)