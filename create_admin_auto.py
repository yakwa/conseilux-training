"""
Script pour créer automatiquement un compte administrateur
"""
from app import create_app, db
from app.models import User
from flask_bcrypt import Bcrypt

def create_admin_auto():
    """Créer un compte administrateur automatiquement"""
    app = create_app('development')
    bcrypt = Bcrypt(app)
    
    with app.app_context():
        print("=" * 60)
        print("Création Automatique d'un Compte Administrateur")
        print("=" * 60)
        
        # Informations par défaut
        username = "admin"
        email = "admin@conseilux.com"
        password = "admin123"
        
        # Vérifier si l'utilisateur existe déjà
        existing_user = User.query.filter(
            (User.email == email) | (User.username == username)
        ).first()
        
        if existing_user:
            print(f"\n⚠️  Un admin existe déjà!")
            print(f"📧 Email: {existing_user.email}")
            print(f"👤 Username: {existing_user.username}")
            print(f"👨‍💼 Admin: {'Oui' if existing_user.is_admin else 'Non'}")
            
            # Proposer de le mettre à jour
            print("\n💡 Mise à jour en admin...")
            existing_user.is_admin = True
            db.session.commit()
            print("✅ Utilisateur mis à jour en admin!")
            return
        
        # Créer l'admin
        try:
            hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
            
            admin = User(
                username=username,
                email=email,
                password_hash=hashed_password,
                is_admin=True,
                active=True
            )
            
            db.session.add(admin)
            db.session.commit()
            
            print("\n" + "=" * 60)
            print("✅ Compte administrateur créé avec succès!")
            print("=" * 60)
            print(f"\n📧 Email: {email}")
            print(f"👤 Username: {username}")
            print(f"🔑 Mot de passe: {password}")
            print(f"👨‍💼 Admin: Oui")
            print("\n💡 Connectez-vous sur:")
            print("   http://127.0.0.1:5000/auth/login")
            print("   ou directement:")
            print("   http://127.0.0.1:5000/admin")
            print("=" * 60)
            print("\n⚠️  IMPORTANT: Changez le mot de passe après la première connexion!")
            
        except Exception as e:
            print(f"\n❌ Erreur lors de la création: {e}")
            db.session.rollback()

if __name__ == '__main__':
    create_admin_auto()
