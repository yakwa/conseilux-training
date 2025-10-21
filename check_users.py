"""
Vérifier les utilisateurs dans la base de données
"""
from app import create_app, db
from app.models import User

def check_users():
    app = create_app('development')
    
    with app.app_context():
        print("=" * 60)
        print("Vérification des Utilisateurs")
        print("=" * 60)
        
        users = User.query.all()
        
        if not users:
            print("\n❌ Aucun utilisateur trouvé dans la base de données!")
            print("\n💡 Créez un compte admin:")
            print("   python create_admin_auto.py")
        else:
            print(f"\n✅ {len(users)} utilisateur(s) trouvé(s):\n")
            for user in users:
                print(f"  👤 {user.username}")
                print(f"     📧 Email: {user.email}")
                print(f"     👨‍💼 Admin: {'Oui' if user.is_admin else 'Non'}")
                print(f"     ✅ Actif: {'Oui' if user.active else 'Non'}")
                print()

if __name__ == '__main__':
    check_users()
