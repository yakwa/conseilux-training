"""
Script pour corriger les séquences PostgreSQL après migration
Exécutez ce script après avoir migré depuis SQLite
"""
from app import create_app, db
from sqlalchemy import text

def fix_sequences():
    """Réinitialiser les séquences PostgreSQL pour toutes les tables"""
    app = create_app('development')
    
    with app.app_context():
        print("🔧 Correction des séquences PostgreSQL...")
        print("=" * 60)
        
        # Liste des tables avec des IDs auto-incrémentés
        tables = [
            'users',
            'categories',
            'courses',
            'modules',
            'lessons',
            'documents',
            'quizzes',
            'quiz_questions',
            'quiz_options',
            'quiz_attempts',
            'enrollments',
            'lesson_progress',
            'payments'
        ]
        
        for table in tables:
            try:
                # Obtenir le max ID actuel
                result = db.session.execute(
                    text(f"SELECT MAX(id) FROM {table}")
                ).scalar()
                
                if result is not None:
                    # Mettre à jour la séquence
                    next_id = result + 1
                    db.session.execute(
                        text(f"SELECT setval('{table}_id_seq', {next_id}, false)")
                    )
                    print(f"✅ {table}: séquence mise à jour (prochain ID: {next_id})")
                else:
                    # Table vide, réinitialiser à 1
                    db.session.execute(
                        text(f"SELECT setval('{table}_id_seq', 1, false)")
                    )
                    print(f"✅ {table}: séquence réinitialisée à 1")
                    
            except Exception as e:
                print(f"⚠️  {table}: {str(e)}")
        
        db.session.commit()
        print("=" * 60)
        print("✅ Séquences corrigées avec succès!")
        print("\nVous pouvez maintenant créer de nouveaux enregistrements.")

if __name__ == '__main__':
    fix_sequences()
