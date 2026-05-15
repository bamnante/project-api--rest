# pip install flask Flask-SQLAlchemy

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Configuration de la base de données SQLite locale
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    registration_number = db.Column(db.String(20), unique=True, nullable=False)

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)

class Session(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    room = db.Column(db.String(50))

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    session_id = db.Column(db.Integer, db.ForeignKey('session.id'), nullable=False)
    status = db.Column(db.Boolean, default=False) 


# Route d'accueil - liste tous les étudiants
@app.route('/')
def get_students():
    students = Student.query.all()
    result = []
    for s in students:
        result.append({
            "id": s.id,
            "first_name": s.first_name,
            "last_name": s.last_name,
            "email": s.email,
            "registration_number": s.registration_number
        })
    return jsonify(result)


# Route pour ajouter un étudiant
@app.route('/add', methods=['POST'])
def add_student():
    data = request.get_json()

    # Vérifier que les champs requis sont présents
    required = ['first_name', 'last_name', 'email', 'registration_number']
    for field in required:
        if field not in data:
            return jsonify({"error": f"Le champ '{field}' est requis"}), 400

    # Vérifier les doublons
    if Student.query.filter_by(email=data['email']).first():
        return jsonify({"error": "Cet email existe déjà"}), 409
    if Student.query.filter_by(registration_number=data['registration_number']).first():
        return jsonify({"error": "Ce numéro d'inscription existe déjà"}), 409

    etudiant = Student(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email'],
        registration_number=data['registration_number']
    )
    db.session.add(etudiant)
    db.session.commit()

    return jsonify({
        "message": "Étudiant ajouté avec succès",
        "student": {
            "id": etudiant.id,
            "first_name": etudiant.first_name,
            "last_name": etudiant.last_name,
            "email": etudiant.email,
            "registration_number": etudiant.registration_number
        }
    }), 201



if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)