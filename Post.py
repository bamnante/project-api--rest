from flask import request, jsonify
from App import app, db, Student, Course, Session, Attendance
from datetime import datetime


# ============================================================
# Routes POST - Étudiants
# ============================================================

@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    # Vérifier que les champs requis sont présents
    required = ['first_name', 'last_name', 'email', 'registration_number']
    for field in required:
        if field not in data or not data[field]:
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
        "student": etudiant.to_dict()
    }), 201


# ============================================================
# Routes POST - Cours
# ============================================================

@app.route('/courses', methods=['POST'])
def create_course():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    # Vérifier le champ requis
    if 'name' not in data or not data['name']:
        return jsonify({"error": "Le champ 'name' est requis"}), 400

    course = Course(
        name=data['name'],
        description=data.get('description', '')
    )
    db.session.add(course)
    db.session.commit()

    return jsonify({
        "message": "Cours ajouté avec succès",
        "course": course.to_dict()
    }), 201


# ============================================================
# Routes POST - Sessions
# ============================================================

@app.route('/sessions', methods=['POST'])
def create_session():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    # Vérifier les champs requis
    required = ['course_id', 'start_time', 'end_time']
    for field in required:
        if field not in data or not data[field]:
            return jsonify({"error": f"Le champ '{field}' est requis"}), 400

    # Vérifier que le cours existe
    course = db.session.get(Course, data['course_id'])
    if course is None:
        return jsonify({"error": f"Aucun cours trouvé avec l'ID {data['course_id']}"}), 404

    # Parser les dates (format ISO : 2026-05-18T08:00:00)
    try:
        start_time = datetime.fromisoformat(data['start_time'])
        end_time = datetime.fromisoformat(data['end_time'])
    except (ValueError, TypeError):
        return jsonify({"error": "Format de date invalide. Utilisez le format ISO (ex: 2026-05-18T08:00:00)"}), 400

    if end_time <= start_time:
        return jsonify({"error": "L'heure de fin doit être après l'heure de début"}), 400

    session = Session(
        course_id=data['course_id'],
        start_time=start_time,
        end_time=end_time,
        room=data.get('room', '')
    )
    db.session.add(session)
    db.session.commit()

    return jsonify({
        "message": "Session ajoutée avec succès",
        "session": session.to_dict()
    }), 201


# ============================================================
# Routes POST - Présences (Attendance)
# ============================================================

@app.route('/attendances', methods=['POST'])
def create_attendance():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Aucune donnée JSON fournie"}), 400

    # Vérifier les champs requis
    required = ['student_id', 'session_id']
    for field in required:
        if field not in data:
            return jsonify({"error": f"Le champ '{field}' est requis"}), 400

    # Vérifier que l'étudiant existe
    student = db.session.get(Student, data['student_id'])
    if student is None:
        return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {data['student_id']}"}), 404

    # Vérifier que la session existe
    session = db.session.get(Session, data['session_id'])
    if session is None:
        return jsonify({"error": f"Aucune session trouvée avec l'ID {data['session_id']}"}), 404

    # Vérifier qu'il n'y a pas déjà une présence pour cet étudiant dans cette session
    existing = Attendance.query.filter_by(
        student_id=data['student_id'],
        session_id=data['session_id']
    ).first()
    if existing:
        return jsonify({"error": "Une présence existe déjà pour cet étudiant dans cette session"}), 409

    attendance = Attendance(
        student_id=data['student_id'],
        session_id=data['session_id'],
        status=data.get('status', False)
    )
    db.session.add(attendance)
    db.session.commit()

    return jsonify({
        "message": "Présence enregistrée avec succès",
        "attendance": attendance.to_dict()
    }), 201
