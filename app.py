from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_restful import request

app = Flask(__name__)           # this file is the main program, stored in app variable

# Connecting to database
app.config["SQLALCHEMY_DATABASE_URI"] ="sqlite:///student_management.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False        # do not track every object modification automatically

# connect database system to main app
db = SQLAlchemy(app)

# Creating Model
    # Model is a python class that represents a database table
    # Model for table student
class Student(db.Model):
    # Dunder names: this is a special built-in style name in Python/SQLAlchemy.
    __tablename__ = "student"   
    student_id = db.Column(db.Integer,primary_key=True, autoincrement=True)
    roll_number = db.Column(db.String, unique=True, nullable=False)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String)

    # Model for table course
class Course(db.Model):
    __tablename__ = "course"        # create/use a table named course
    course_id = db.Column(db.Integer, primary_key=True, autoincrement = True)
    course_code = db.Column(db.String, unique=True, nullable=False)
    course_name = db.Column(db.String, nullable=False)
    course_description = db.Column(db.String)

    # Model for table enrollments
class Enrollment(db.Model):
    __tablename__ = "enrollments"
    enrollment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    estudent_id = db.Column(db.Integer,db.ForeignKey("student.student_id"), nullable=False) # ⁉️ why not use class Student here?
    ecourse_id = db.Column(db.Integer, db.ForeignKey("course.course_id"), nullable=False)

from flask import render_template
# Add home route
@app.route("/")
def home():
    return render_template("index.html")
    #return "Welcome to student course management"

@app.route("/student/create", methods=["GET","POST"])
def create_student():
    if request.method == "POST":
        # take input from user
            #Form field names and DB column names are independent, 
            # but keeping them same reduces confusion.
        # request.form
            # data sent from HTML form(POST request)
        roll = request.form["roll_number"]  # gives value entered in roll_number inputs
        fname = request.form["first_name"]  # gives value entered in first_name input
        lname = request.form["last_name"]   # gives value entered in last_name input

        s = Student(roll_number=roll,
                    first_name = fname,
                    last_name = lname)
    
        db.session.add(s)
        db.session.commit()
        return "Student added successfully"
    return render_template("create_student.html")



if __name__ == "__main__":      # what is this "__main__"
    app.run(debug=True)

