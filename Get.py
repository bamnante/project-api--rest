from flask import jsonify
from App import app, db, Student, Course, Session, Attendance


# ============================================================
# Routes GET - Étudiants
# ============================================================

# Récupérer tous les étudiants
@app.route('/students', methods=['GET'])
def get_all_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students]), 200


# Récupérer un étudiant par son ID
@app.route('/students/<int:id>', methods=['GET'])
def get_student_by_id(id):
    etudiant = db.session.get(Student, id)
    if etudiant is None:
        return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {id}"}), 404
    return jsonify(etudiant.to_dict()), 200


# ============================================================
# Routes GET - Cours
# ============================================================

# Récupérer tous les cours
@app.route('/courses', methods=['GET'])
def get_all_courses():
    courses = Course.query.all()
    return jsonify([c.to_dict() for c in courses]), 200


# Récupérer un cours par son ID
@app.route('/courses/<int:id>', methods=['GET'])
def get_course_by_id(id):
    course = db.session.get(Course, id)
    if course is None:
        return jsonify({"error": f"Aucun cours trouvé avec l'ID {id}"}), 404
    return jsonify(course.to_dict()), 200


# ============================================================
# Routes GET - Sessions
# ============================================================

# Récupérer toutes les sessions
@app.route('/sessions', methods=['GET'])
def get_all_sessions():
    sessions = Session.query.all()
    return jsonify([s.to_dict() for s in sessions]), 200


# Récupérer une session par son ID
@app.route('/sessions/<int:id>', methods=['GET'])
def get_session_by_id(id):
    session = db.session.get(Session, id)
    if session is None:
        return jsonify({"error": f"Aucune session trouvée avec l'ID {id}"}), 404
    return jsonify(session.to_dict()), 200


# ============================================================
# Routes GET - Présences (Attendance)
# ============================================================

# Récupérer toutes les présences
@app.route('/attendances', methods=['GET'])
def get_all_attendances():
    attendances = Attendance.query.all()
    return jsonify([a.to_dict() for a in attendances]), 200


# Récupérer une présence par son ID
@app.route('/attendances/<int:id>', methods=['GET'])
def get_attendance_by_id(id):
    attendance = db.session.get(Attendance, id)
    if attendance is None:
        return jsonify({"error": f"Aucune présence trouvée avec l'ID {id}"}), 404
    return jsonify(attendance.to_dict()), 200
