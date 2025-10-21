"""
Script de configuration pour les nouvelles fonctionnalités
Exécutez ce script pour créer les nouvelles tables dans la base de données
"""
from app import create_app, db
from app.models import Document, Quiz, QuizQuestion, QuizOption, QuizAttempt

def setup_database():
    app = create_app('development')
    
    with app.app_context():
        print("=" * 60)
        print("Configuration de la base de données - Nouvelles fonctionnalités")
        print("=" * 60)
        
        try:
            # Créer toutes les tables
            db.create_all()
            print("✓ Tables créées avec succès!")
            print("\nNouvelles tables ajoutées:")
            print("  - documents (Documents téléchargeables)")
            print("  - quizzes (Quiz pour les leçons)")
            print("  - quiz_questions (Questions des quiz)")
            print("  - quiz_options (Options de réponse)")
            print("  - quiz_attempts (Tentatives des étudiants)")
            print("\n" + "=" * 60)
            print("Configuration terminée avec succès!")
            print("=" * 60)
            
        except Exception as e:
            print(f"✗ Erreur lors de la configuration: {e}")
            return False
    
    return True

if __name__ == '__main__':
    success = setup_database()
    if success:
        print("\n🎉 Vous pouvez maintenant:")
        print("  1. Démarrer le serveur: python run.py")
        print("  2. Accéder à /admin pour gérer les cours")
        print("  3. Ajouter des modules, leçons, documents et quiz")
        print("\n📚 Consultez FEATURES_GUIDE.md pour le guide complet")
