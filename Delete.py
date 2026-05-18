from flask import jsonify
from App import app, db, Student, Course, Session, Attendance


# ============================================================
# Routes DELETE - Étudiants
# ============================================================

@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    etudiant = db.session.get(Student, id)
    if etudiant is None:
        return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {id}"}), 404

    db.session.delete(etudiant)
    db.session.commit()

    return jsonify({
        "message": f"Étudiant '{etudiant.first_name} {etudiant.last_name}' supprimé avec succès"
    }), 200


# ============================================================
# Routes DELETE - Cours
# ============================================================

@app.route('/courses/<int:id>', methods=['DELETE'])
def delete_course(id):
    course = db.session.get(Course, id)
    if course is None:
        return jsonify({"error": f"Aucun cours trouvé avec l'ID {id}"}), 404

    db.session.delete(course)
    db.session.commit()

    return jsonify({
        "message": f"Cours '{course.name}' supprimé avec succès"
    }), 200


# ============================================================
# Routes DELETE - Sessions
# ============================================================

@app.route('/sessions/<int:id>', methods=['DELETE'])
def delete_session(id):
    session = db.session.get(Session, id)
    if session is None:
        return jsonify({"error": f"Aucune session trouvée avec l'ID {id}"}), 404

    db.session.delete(session)
    db.session.commit()

    return jsonify({
        "message": f"Session #{session.id} supprimée avec succès"
    }), 200


# ============================================================
# Routes DELETE - Présences (Attendance)
# ============================================================

@app.route('/attendances/<int:id>', methods=['DELETE'])
def delete_attendance(id):
    attendance = db.session.get(Attendance, id)
    if attendance is None:
        return jsonify({"error": f"Aucune présence trouvée avec l'ID {id}"}), 404

    db.session.delete(attendance)
    db.session.commit()

    return jsonify({
        "message": f"Présence #{attendance.id} supprimée avec succès"
    }), 200
