from flask import request, jsonify
from App import app, db, Student, Course, Session, Attendance
from datetime import datetime


# ============================================================
# Routes PUT - Étudiants
# ============================================================

@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    etudiant = db.session.get(Student, id)
    if etudiant is None:
        return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {id}"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    # Mise à jour des champs si fournis
    if 'first_name' in data and data['first_name']:
        etudiant.first_name = data['first_name']

    if 'last_name' in data and data['last_name']:
        etudiant.last_name = data['last_name']

    if 'email' in data and data['email']:
        # Vérifier que le nouvel email n'est pas déjà utilisé par un autre étudiant
        existing = Student.query.filter_by(email=data['email']).first()
        if existing and existing.id != id:
            return jsonify({"error": "Cet email est déjà utilisé par un autre étudiant"}), 409
        etudiant.email = data['email']

    if 'registration_number' in data and data['registration_number']:
        # Vérifier que le nouveau numéro n'est pas déjà utilisé par un autre étudiant
        existing = Student.query.filter_by(registration_number=data['registration_number']).first()
        if existing and existing.id != id:
            return jsonify({"error": "Ce numéro d'inscription est déjà utilisé par un autre étudiant"}), 409
        etudiant.registration_number = data['registration_number']

    db.session.commit()

    return jsonify({
        "message": "Étudiant mis à jour avec succès",
        "student": etudiant.to_dict()
    }), 200


# ============================================================
# Routes PUT - Cours
# ============================================================

@app.route('/courses/<int:id>', methods=['PUT'])
def update_course(id):
    course = db.session.get(Course, id)
    if course is None:
        return jsonify({"error": f"Aucun cours trouvé avec l'ID {id}"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    if 'name' in data and data['name']:
        course.name = data['name']

    if 'description' in data:
        course.description = data['description']

    db.session.commit()

    return jsonify({
        "message": "Cours mis à jour avec succès",
        "course": course.to_dict()
    }), 200


# ============================================================
# Routes PUT - Sessions
# ============================================================

@app.route('/sessions/<int:id>', methods=['PUT'])
def update_session(id):
    session = db.session.get(Session, id)
    if session is None:
        return jsonify({"error": f"Aucune session trouvée avec l'ID {id}"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    if 'course_id' in data:
        course = db.session.get(Course, data['course_id'])
        if course is None:
            return jsonify({"error": f"Aucun cours trouvé avec l'ID {data['course_id']}"}), 404
        session.course_id = data['course_id']

    if 'start_time' in data and data['start_time']:
        try:
            session.start_time = datetime.fromisoformat(data['start_time'])
        except (ValueError, TypeError):
            return jsonify({"error": "Format de date invalide pour 'start_time'"}), 400

    if 'end_time' in data and data['end_time']:
        try:
            session.end_time = datetime.fromisoformat(data['end_time'])
        except (ValueError, TypeError):
            return jsonify({"error": "Format de date invalide pour 'end_time'"}), 400

    # Vérifier la cohérence des dates après mise à jour
    if session.end_time <= session.start_time:
        return jsonify({"error": "L'heure de fin doit être après l'heure de début"}), 400

    if 'room' in data:
        session.room = data['room']

    db.session.commit()

    return jsonify({
        "message": "Session mise à jour avec succès",
        "session": session.to_dict()
    }), 200


# ============================================================
# Routes PUT - Présences (Attendance)
# ============================================================

@app.route('/attendances/<int:id>', methods=['PUT'])
def update_attendance(id):
    attendance = db.session.get(Attendance, id)
    if attendance is None:
        return jsonify({"error": f"Aucune présence trouvée avec l'ID {id}"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    if 'student_id' in data:
        student = db.session.get(Student, data['student_id'])
        if student is None:
            return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {data['student_id']}"}), 404
        attendance.student_id = data['student_id']

    if 'session_id' in data:
        session = db.session.get(Session, data['session_id'])
        if session is None:
            return jsonify({"error": f"Aucune session trouvée avec l'ID {data['session_id']}"}), 404
        attendance.session_id = data['session_id']

    if 'status' in data:
        attendance.status = bool(data['status'])

    db.session.commit()

    return jsonify({
        "message": "Présence mise à jour avec succès",
        "attendance": attendance.to_dict()
    }), 200
