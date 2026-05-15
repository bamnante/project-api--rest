from flask import jsonify
from App import app, db, Student


# Route DELETE - Supprimer un étudiant par son ID
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    etudiant = Student.query.get(id)
    if etudiant is None:
        return jsonify({"error": f"Aucun étudiant trouvé avec l'ID {id}"}), 404

    db.session.delete(etudiant)
    db.session.commit()

    return jsonify({
        "message": f"Étudiant '{etudiant.first_name} {etudiant.last_name}' supprimé avec succès"
    }), 200


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
