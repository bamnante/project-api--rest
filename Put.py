from flask import request, jsonify
from App import app, db, Student


# Route PUT - Mettre à jour un étudiant par son ID
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    etudiant = Student.query.get(id)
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
        "student": {
            "id": etudiant.id,
            "first_name": etudiant.first_name,
            "last_name": etudiant.last_name,
            "email": etudiant.email,
            "registration_number": etudiant.registration_number
        }
    }), 200


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
