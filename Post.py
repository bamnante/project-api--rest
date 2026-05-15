from flask import request, jsonify
from App import app, db, Student


# Route POST - Ajouter un nouvel étudiant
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
