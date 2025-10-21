"""
Script de migration de SQLite vers Supabase PostgreSQL
Exécutez ce script pour migrer toutes vos données vers Supabase
"""
import os
import sys
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

def migrate_to_supabase():
    """Migrer les données de SQLite vers Supabase"""
    
    print("=" * 70)
    print("Migration SQLite → Supabase PostgreSQL")
    print("=" * 70)
    
    # Vérifier que DATABASE_URL est configuré
    supabase_url = os.environ.get('DATABASE_URL')
    if not supabase_url:
        print("❌ Erreur: DATABASE_URL n'est pas configuré dans .env")
        print("\nConfigurez votre .env avec:")
        print("DATABASE_URL=postgresql+psycopg2://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:5432/postgres?sslmode=require")
        return False
    
    # Vérifier que SQLite existe
    sqlite_path = 'app.db'
    if not os.path.exists(sqlite_path):
        print(f"❌ Erreur: Base de données SQLite '{sqlite_path}' introuvable")
        print("\nAssurez-vous d'avoir des données à migrer")
        return False
    
    try:
        # Connexion à SQLite (source)
        print("\n📂 Connexion à SQLite...")
        sqlite_engine = create_engine(f'sqlite:///{sqlite_path}')
        SQLiteSession = sessionmaker(bind=sqlite_engine)
        sqlite_session = SQLiteSession()
        
        # Connexion à Supabase (destination)
        print("🔗 Connexion à Supabase...")
        supabase_engine = create_engine(supabase_url)
        SupabaseSession = sessionmaker(bind=supabase_engine)
        supabase_session = SupabaseSession()
        
        # Créer les tables sur Supabase
        print("📋 Création des tables sur Supabase...")
        from app import create_app, db
        app = create_app('development')
        
        with app.app_context():
            # Créer toutes les tables
            db.metadata.create_all(bind=supabase_engine)
            print("✅ Tables créées avec succès")
        
        # Récupérer les métadonnées
        sqlite_metadata = MetaData()
        sqlite_metadata.reflect(bind=sqlite_engine)
        
        # Liste des tables dans l'ordre de migration (respecter les foreign keys)
        tables_order = [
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
        
        print("\n📊 Migration des données...")
        total_rows = 0
        
        for table_name in tables_order:
            if table_name not in sqlite_metadata.tables:
                print(f"⚠️  Table '{table_name}' n'existe pas dans SQLite, ignorée")
                continue
            
            table = Table(table_name, sqlite_metadata, autoload_with=sqlite_engine)
            
            # Compter les lignes
            from sqlalchemy import text
            count_query = text(f"SELECT COUNT(*) FROM {table_name}")
            row_count = sqlite_session.execute(count_query).scalar()
            
            if row_count == 0:
                print(f"⏭️  {table_name}: 0 ligne (ignorée)")
                continue
            
            print(f"🔄 {table_name}: {row_count} ligne(s)...", end=" ")
            
            # Lire les données de SQLite
            select_query = table.select()
            rows = sqlite_session.execute(select_query).fetchall()
            
            # Insérer dans Supabase
            if rows:
                # Convertir les lignes en dictionnaires
                columns = [col.name for col in table.columns]
                data_dicts = [dict(zip(columns, row)) for row in rows]
                
                # Insérer par batch
                supabase_session.execute(table.insert(), data_dicts)
                supabase_session.commit()
                
                total_rows += len(rows)
                print(f"✅ Migré")
            else:
                print(f"⏭️  Vide")
        
        print("\n" + "=" * 70)
        print(f"✅ Migration terminée avec succès!")
        print(f"📊 Total: {total_rows} lignes migrées")
        print("=" * 70)
        
        # Fermer les connexions
        sqlite_session.close()
        supabase_session.close()
        
        return True
        
    except Exception as e:
        print(f"\n❌ Erreur lors de la migration: {e}")
        import traceback
        traceback.print_exc()
        return False

def verify_migration():
    """Vérifier que la migration a réussi"""
    print("\n🔍 Vérification de la migration...")
    
    supabase_url = os.environ.get('DATABASE_URL')
    if not supabase_url:
        return
    
    try:
        engine = create_engine(supabase_url)
        Session = sessionmaker(bind=engine)
        session = Session()
        
        # Compter les lignes dans chaque table
        tables = [
            'users', 'categories', 'courses', 'modules', 'lessons',
            'documents', 'quizzes', 'quiz_questions', 'quiz_options',
            'quiz_attempts', 'enrollments', 'lesson_progress', 'payments'
        ]
        
        print("\n📊 Données sur Supabase:")
        for table in tables:
            try:
                count = session.execute(f"SELECT COUNT(*) FROM {table}").scalar()
                if count > 0:
                    print(f"  ✅ {table}: {count} ligne(s)")
            except:
                pass
        
        session.close()
        
    except Exception as e:
        print(f"⚠️  Erreur lors de la vérification: {e}")

if __name__ == '__main__':
    print("\n⚠️  ATTENTION: Ce script va migrer vos données vers Supabase")
    print("Assurez-vous d'avoir configuré DATABASE_URL dans .env\n")
    
    response = input("Continuer? (oui/non): ").lower()
    
    if response in ['oui', 'o', 'yes', 'y']:
        success = migrate_to_supabase()
        if success:
            verify_migration()
            print("\n💡 Prochaines étapes:")
            print("1. Vérifiez les données sur Supabase Dashboard")
            print("2. Testez l'application avec DATABASE_URL configuré")
            print("3. Sauvegardez app.db comme backup")
    else:
        print("❌ Migration annulée")
