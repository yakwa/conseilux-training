"""
Script pour créer un compte administrateur
Exécutez ce script pour créer un admin sur votre plateforme
"""
from app import create_app, db
from app.models import User
from flask_bcrypt import Bcrypt

def create_admin():
    """Créer un compte administrateur"""
    app = create_app('development')
    bcrypt = Bcrypt(app)
    
    with app.app_context():
        print("=" * 60)
        print("Création d'un Compte Administrateur")
        print("=" * 60)
        
        # Demander les informations
        print("\nEntrez les informations de l'administrateur:")
        username = input("Nom d'utilisateur: ").strip()
        email = input("Email: ").strip()
        password = input("Mot de passe: ").strip()
        
        if not username or not email or not password:
            print("❌ Erreur: Tous les champs sont requis!")
            return
        
        # Vérifier si l'utilisateur existe déjà
        existing_user = User.query.filter(
            (User.email == email) | (User.username == username)
        ).first()
        
        if existing_user:
            print(f"❌ Erreur: Un utilisateur avec cet email ou nom existe déjà!")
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
            print("\n💡 Vous pouvez maintenant vous connecter sur:")
            print("   http://127.0.0.1:5000/auth/login")
            print("   ou")
            print("   http://127.0.0.1:5000/admin")
            print("=" * 60)
            
        except Exception as e:
            print(f"\n❌ Erreur lors de la création: {e}")
            db.session.rollback()

if __name__ == '__main__':
    create_admin()
