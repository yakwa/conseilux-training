"""
Vérifier et corriger la séquence users
"""
from app import create_app, db
from sqlalchemy import text

def check_and_fix_user_sequence():
    app = create_app('development')
    
    with app.app_context():
        print("🔍 Vérification de la séquence users...")
        
        # Compter les utilisateurs
        result = db.session.execute(text("SELECT COUNT(*) FROM users")).scalar()
        print(f"📊 Nombre d'utilisateurs: {result}")
        
        # Obtenir le max ID
        max_id = db.session.execute(text("SELECT MAX(id) FROM users")).scalar()
        print(f"🔢 Max ID actuel: {max_id}")
        
        if max_id:
            # Mettre à jour la séquence
            next_id = max_id + 1
            db.session.execute(text(f"SELECT setval('users_id_seq', {next_id}, false)"))
            db.session.commit()
            print(f"✅ Séquence mise à jour: prochain ID sera {next_id}")
        else:
            # Aucun utilisateur, réinitialiser à 1
            db.session.execute(text("SELECT setval('users_id_seq', 1, false)"))
            db.session.commit()
            print(f"✅ Séquence réinitialisée à 1")
        
        # Vérifier la valeur actuelle de la séquence
        current_seq = db.session.execute(text("SELECT last_value FROM users_id_seq")).scalar()
        print(f"📍 Valeur actuelle de la séquence: {current_seq}")

if __name__ == '__main__':
    check_and_fix_user_sequence()
