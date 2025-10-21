# 🚀 Migration vers Supabase PostgreSQL

## 📋 Guide Complet de Migration

Ce guide vous explique comment migrer votre base de données SQLite locale vers Supabase PostgreSQL.

---

## 🎯 Prérequis

### 1. Compte Supabase

1. Créez un compte sur [supabase.com](https://supabase.com)
2. Créez un nouveau projet
3. Notez votre **Project ID** (ex: `abcdefghijklmnop`)

### 2. Informations de Connexion

Dans votre projet Supabase:
1. Allez dans **Settings** → **Database**
2. Trouvez la section **Connection string**
3. Copiez la chaîne de connexion

---

## ⚙️ Configuration

### 1. Créer le fichier .env

Créez ou modifiez votre fichier `.env`:

```env
# Flask secret key
SECRET_KEY=votre-secret-key-production

# Supabase PostgreSQL
DATABASE_URL=postgresql+psycopg2://postgres:[VOTRE-MOT-DE-PASSE]@db.[VOTRE-PROJECT-ID].supabase.co:5432/postgres?sslmode=require

# Ou avec pg8000 (pure Python, pas besoin de psycopg2-binary)
# DATABASE_URL=postgresql+pg8000://postgres:[VOTRE-MOT-DE-PASSE]@db.[VOTRE-PROJECT-ID].supabase.co:5432/postgres?ssl=true

# PayGate
PAYGATE_API_KEY=376cd4f8-7fff-4ba3-ba3a-e73444632857
PAYGATE_API_URL=https://api.paygate.co.za/v1
PAYGATE_RETURN_URL=https://votre-domaine.com/payment/return
PAYGATE_NOTIFY_URL=https://votre-domaine.com/payment/notify

# Mail
MAIL_SERVER=smtp.googlemail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=votre-email@gmail.com
MAIL_PASSWORD=votre-mot-de-passe-app
```

### 2. Remplacer les Valeurs

**Trouvez votre mot de passe:**
- Dans Supabase Dashboard → Settings → Database
- Section "Database password"
- Si vous l'avez oublié, cliquez sur "Reset database password"

**Exemple de DATABASE_URL:**
```
postgresql+psycopg2://postgres:VotreMotDePasse123@db.abcdefghijklmnop.supabase.co:5432/postgres?sslmode=require
```

---

## 🔄 Migration des Données

### Étape 1: Vérifier les Dépendances

```bash
# Activer l'environnement
.venv\Scripts\activate

# Installer psycopg2 pour PostgreSQL
pip install psycopg2-binary

# Ou pg8000 (alternative pure Python)
pip install pg8000
```

### Étape 2: Exécuter la Migration

```bash
python migrate_to_supabase.py
```

**Le script va:**
1. ✅ Se connecter à votre SQLite local
2. ✅ Se connecter à Supabase
3. ✅ Créer toutes les tables sur Supabase
4. ✅ Migrer toutes les données
5. ✅ Vérifier la migration

### Étape 3: Vérifier

Le script affichera:
```
📊 Données sur Supabase:
  ✅ users: 5 ligne(s)
  ✅ categories: 3 ligne(s)
  ✅ courses: 10 ligne(s)
  ✅ modules: 25 ligne(s)
  ✅ lessons: 50 ligne(s)
  ...
```

---

## 🧪 Test de l'Application

### 1. Démarrer avec Supabase

```bash
# Assurez-vous que DATABASE_URL est dans .env
python run.py
```

### 2. Vérifier les Fonctionnalités

- [ ] Connexion utilisateur
- [ ] Liste des cours
- [ ] Détails d'un cours
- [ ] Inscription à un cours
- [ ] Lecteur de cours
- [ ] Quiz
- [ ] Paiements
- [ ] Admin panel

---

## 📊 Vérification sur Supabase

### Via Dashboard

1. Allez sur [app.supabase.com](https://app.supabase.com)
2. Ouvrez votre projet
3. Cliquez sur **Table Editor**
4. Vérifiez que toutes les tables sont présentes:
   - users
   - categories
   - courses
   - modules
   - lessons
   - documents
   - quizzes
   - quiz_questions
   - quiz_options
   - quiz_attempts
   - enrollments
   - lesson_progress
   - payments

### Via SQL Editor

```sql
-- Compter les utilisateurs
SELECT COUNT(*) FROM users;

-- Compter les cours
SELECT COUNT(*) FROM courses;

-- Voir les derniers paiements
SELECT * FROM payments ORDER BY created_at DESC LIMIT 10;

-- Vérifier les inscriptions
SELECT u.username, c.title 
FROM enrollments e
JOIN users u ON e.user_id = u.id
JOIN courses c ON e.course_id = c.id;
```

---

## 🔧 Dépannage

### Erreur: "No module named 'psycopg2'"

```bash
pip install psycopg2-binary
```

### Erreur: "could not connect to server"

**Vérifiez:**
1. Votre DATABASE_URL est correct
2. Le mot de passe ne contient pas de caractères spéciaux non encodés
3. Votre IP est autorisée (Supabase autorise tout par défaut)

**Si le mot de passe contient des caractères spéciaux:**
```python
from urllib.parse import quote_plus
password = quote_plus("VotreMotDePasse@123!")
```

### Erreur: "SSL connection required"

Ajoutez `?sslmode=require` à la fin de votre DATABASE_URL:
```
...postgres?sslmode=require
```

### Erreur: "relation does not exist"

Les tables n'ont pas été créées. Exécutez:
```bash
python setup_new_features.py
```

---

## 💾 Backup

### Avant la Migration

```bash
# Sauvegarder SQLite
copy app.db app.db.backup
```

### Après la Migration

**Exporter depuis Supabase:**
1. Dashboard → Database → Backups
2. Ou utilisez pg_dump:

```bash
pg_dump "postgresql://postgres:[PASSWORD]@db.[PROJECT-ID].supabase.co:5432/postgres" > backup.sql
```

---

## 🚀 Déploiement Production

### 1. Variables d'Environnement

Sur votre serveur de production, configurez:

```env
DATABASE_URL=postgresql+psycopg2://postgres:[PASSWORD]@db.[PROJECT-ID].supabase.co:5432/postgres?sslmode=require
SECRET_KEY=votre-secret-key-production-tres-securise
PAYGATE_API_KEY=votre-cle-api-production
PAYGATE_RETURN_URL=https://votre-domaine.com/payment/return
PAYGATE_NOTIFY_URL=https://votre-domaine.com/payment/notify
```

### 2. Sécurité Supabase

**Row Level Security (RLS):**

Supabase active RLS par défaut. Pour votre application Flask:

```sql
-- Désactiver RLS pour l'accès via l'application
ALTER TABLE users DISABLE ROW LEVEL SECURITY;
ALTER TABLE courses DISABLE ROW LEVEL SECURITY;
-- Répétez pour toutes les tables
```

**Ou créez des politiques:**
```sql
-- Permettre à l'application d'accéder aux données
CREATE POLICY "Allow app access" ON users
FOR ALL
USING (true);
```

### 3. Connection Pooling

Pour la production, utilisez un pool de connexions:

```python
# config.py
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,
    'max_overflow': 20,
    'pool_pre_ping': True,
    'pool_recycle': 3600
}
```

---

## 📈 Performance

### Indexes

Créez des index pour améliorer les performances:

```sql
-- Index sur les foreign keys
CREATE INDEX idx_enrollments_user ON enrollments(user_id);
CREATE INDEX idx_enrollments_course ON enrollments(course_id);
CREATE INDEX idx_lessons_module ON lessons(module_id);
CREATE INDEX idx_payments_user ON payments(user_id);
CREATE INDEX idx_payments_status ON payments(status);

-- Index sur les champs de recherche
CREATE INDEX idx_courses_title ON courses(title);
CREATE INDEX idx_users_email ON users(email);
```

### Monitoring

**Via Supabase Dashboard:**
- Database → Performance
- Voir les requêtes lentes
- Analyser l'utilisation

---

## 🔄 Migration Incrémentale

Si vous voulez migrer progressivement:

### 1. Migrer Seulement Certaines Tables

Modifiez `migrate_to_supabase.py`:

```python
tables_order = [
    'users',
    'categories',
    'courses',
    # Commentez les tables à ne pas migrer
    # 'modules',
    # 'lessons',
]
```

### 2. Synchronisation Continue

Pour garder SQLite et Supabase synchronisés temporairement:

```python
# Après chaque modification
if os.environ.get('SYNC_TO_SUPABASE'):
    # Sauvegarder aussi sur Supabase
    pass
```

---

## ✅ Checklist de Migration

### Avant
- [ ] Backup de app.db créé
- [ ] Compte Supabase créé
- [ ] DATABASE_URL configuré dans .env
- [ ] psycopg2-binary installé

### Pendant
- [ ] Script de migration exécuté
- [ ] Aucune erreur affichée
- [ ] Vérification réussie

### Après
- [ ] Tables visibles sur Supabase Dashboard
- [ ] Données présentes dans les tables
- [ ] Application démarre sans erreur
- [ ] Tests de fonctionnalités OK
- [ ] Backup SQLite conservé

---

## 🆘 Support

### Supabase
- Documentation: https://supabase.com/docs
- Discord: https://discord.supabase.com
- Support: support@supabase.io

### SQLAlchemy
- Documentation: https://docs.sqlalchemy.org

---

## 💡 Conseils

1. **Testez d'abord en local** avec DATABASE_URL
2. **Gardez app.db** comme backup pendant quelques jours
3. **Vérifiez les paiements** après migration
4. **Testez tous les flux** utilisateur
5. **Configurez les backups** automatiques sur Supabase

---

## 🎓 Avantages de Supabase

✅ **Scalabilité** - Supporte des milliers d'utilisateurs
✅ **Backups automatiques** - Restauration à tout moment
✅ **Performance** - PostgreSQL optimisé
✅ **Sécurité** - SSL, RLS, authentification
✅ **Monitoring** - Dashboard complet
✅ **Gratuit** - Jusqu'à 500MB et 2GB de bande passante

---

**Prêt pour la production avec Supabase! 🚀**

**Construit par Daven's**
