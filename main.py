# Point d'entrée principal de l'API REST - Gestion scolaire
# Lance le serveur Flask avec toutes les routes enregistrées

from App import app, db

# Importation de tous les modules de routes
import Get      # Routes GET    : /students, /students/<id>
import Post     # Routes POST   : /students
import Put      # Routes PUT    : /students/<id>
import Delete   # Routes DELETE : /students/<id>

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Crée les tables si elles n'existent pas
    print("=== API REST - Gestion Scolaire ===")
    print("Routes disponibles :")
    print("  GET    /students          -> Liste tous les étudiants")
    print("  GET    /students/<id>     -> Récupère un étudiant par ID")
    print("  POST   /students          -> Crée un nouvel étudiant")
    print("  PUT    /students/<id>     -> Met à jour un étudiant")
    print("  DELETE /students/<id>     -> Supprime un étudiant")
    print("===================================")
    app.run(debug=True)
