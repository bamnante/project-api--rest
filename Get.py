from flask import Flask, jsonify
from App import app, db, Student


# Route GET - Récupérer tous les étudiants
@app.route('/students', methods=['GET'])
def get_all_students():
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
    return jsonify(result), 200


# Route GET - Récupérer un étudiant par son ID
@app.route('/students/<int:id>', methods=['GET'])
def get_student_by_id(id):
    etudiant = Student.query.get(id)
    if etudiant is None:
        return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {id}"}), 404

    return jsonify({
        "id": etudiant.id,
        "first_name": etudiant.first_name,
        "last_name": etudiant.last_name,
        "email": etudiant.email,
        "registration_number": etudiant.registration_number
    }), 200


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
