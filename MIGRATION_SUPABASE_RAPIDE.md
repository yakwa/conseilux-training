# ⚡ Migration Rapide vers Supabase

## 🚀 En 5 Minutes

### Étape 1: Récupérer les Informations Supabase

1. Allez sur [supabase.com](https://supabase.com)
2. Ouvrez votre projet
3. Allez dans **Settings** → **Database**
4. Notez:
   - **Project ID**: `abcdefghijklmnop` (exemple)
   - **Database password**: Votre mot de passe

### Étape 2: Configurer .env

Créez ou modifiez `.env`:

```env
# Remplacez [PASSWORD] et [PROJECT-ID]
DATABASE_URL=postgresql+psycopg2://postgres:[PASSWORD]@db.[PROJECT-ID].supabase.co:5432/postgres?sslmode=require

SECRET_KEY=votre-secret-key
PAYGATE_API_KEY=376cd4f8-7fff-4ba3-ba3a-e73444632857
```

**Exemple concret:**
```env
DATABASE_URL=postgresql+psycopg2://postgres:MonMotDePasse123@db.abcdefghijklmnop.supabase.co:5432/postgres?sslmode=require
```

### Étape 3: Installer PostgreSQL Driver

```bash
.venv\Scripts\activate
pip install psycopg2-binary
```

### Étape 4: Migrer

```bash
python migrate_to_supabase.py
```

Tapez `oui` pour confirmer.

### Étape 5: Tester

```bash
python run.py
```

Visitez `http://127.0.0.1:5000` et vérifiez que tout fonctionne!

---

## ✅ C'est Tout!

Vos données sont maintenant sur Supabase PostgreSQL.

### Vérifier sur Supabase

1. Dashboard → **Table Editor**
2. Vous devriez voir toutes vos tables
3. Cliquez sur une table pour voir les données

---

## 🔧 Si Problème

### Erreur de Connexion

**Vérifiez:**
- Le mot de passe est correct
- Le Project ID est correct
- `?sslmode=require` est à la fin de l'URL

### Mot de Passe Oublié

1. Supabase Dashboard → Settings → Database
2. Cliquez sur **Reset database password**
3. Notez le nouveau mot de passe
4. Mettez à jour `.env`

### Caractères Spéciaux dans le Mot de Passe

Si votre mot de passe contient `@`, `#`, etc.:

```python
# Encodez-le
from urllib.parse import quote_plus
password = quote_plus("MonMotDePasse@123!")
# Utilisez ce password dans DATABASE_URL
```

---

## 📊 Vérification Rapide

```bash
# Dans Python
python

>>> from app import create_app, db
>>> from app.models import User, Course
>>> app = create_app('development')
>>> with app.app_context():
...     print(f"Users: {User.query.count()}")
...     print(f"Courses: {Course.query.count()}")
```

---

## 💡 Conseils

1. **Gardez app.db** comme backup pendant quelques jours
2. **Testez tous les flux** après migration
3. **Vérifiez les paiements** fonctionnent toujours
4. **Configurez les backups** sur Supabase

---

## 📚 Documentation Complète

Pour plus de détails, consultez:
- **SUPABASE_MIGRATION.md** - Guide complet
- **Supabase Docs**: https://supabase.com/docs

---

**Migration terminée! Votre app est maintenant sur Supabase! 🎉**
