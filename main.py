# Point d'entrée principal de l'API REST - Gestion scolaire
# Lance le serveur Flask avec toutes les routes enregistrées

from App import app, db

# Importation de tous les modules de routes
import Get      # Routes GET
import Post     # Routes POST
import Put      # Routes PUT
import Delete   # Routes DELETE

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Crée les tables si elles n'existent pas
    print("=== API REST - Gestion Scolaire ===")
    print("")
    print("  ÉTUDIANTS :")
    print("  GET    /students          -> Liste tous les étudiants")
    print("  GET    /students/<id>     -> Récupère un étudiant par ID")
    print("  POST   /students          -> Crée un nouvel étudiant")
    print("  PUT    /students/<id>     -> Met à jour un étudiant")
    print("  DELETE /students/<id>     -> Supprime un étudiant")
    print("")
    print("  COURS :")
    print("  GET    /courses           -> Liste tous les cours")
    print("  GET    /courses/<id>      -> Récupère un cours par ID")
    print("  POST   /courses           -> Crée un nouveau cours")
    print("  PUT    /courses/<id>      -> Met à jour un cours")
    print("  DELETE /courses/<id>      -> Supprime un cours")
    print("")
    print("  SESSIONS :")
    print("  GET    /sessions          -> Liste toutes les sessions")
    print("  GET    /sessions/<id>     -> Récupère une session par ID")
    print("  POST   /sessions          -> Crée une nouvelle session")
    print("  PUT    /sessions/<id>     -> Met à jour une session")
    print("  DELETE /sessions/<id>     -> Supprime une session")
    print("")
    print("  PRÉSENCES :")
    print("  GET    /attendances       -> Liste toutes les présences")
    print("  GET    /attendances/<id>  -> Récupère une présence par ID")
    print("  POST   /attendances       -> Enregistre une présence")
    print("  PUT    /attendances/<id>  -> Met à jour une présence")
    print("  DELETE /attendances/<id>  -> Supprime une présence")
    print("")
    print("===================================")
    app.run(debug=True)
