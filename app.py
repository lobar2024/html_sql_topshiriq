from flask import Flask
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']  = 'sqlite:///test.db'

db = SQLAlchemy(app)

class Departments(db.Model):
    __tablename__ = 'departments'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))

class Employees(db.Model):
    __tablename__ = 'employees'
    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(50))
    lastname = db.Column(db.String(50))
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id', ondelete = 'CASCADE'))

class Projects(db.Model):
    __tablename__ = 'projects'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id', ondelete = 'CASCADE'))

class Tasks(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id', ondelete = 'CASCADE'))

class Employestasks(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id', ondelete = 'CASCADE'))
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id', ondelete = 'CASCADE'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
