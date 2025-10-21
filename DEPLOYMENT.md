# 🚀 Déploiement sur Render

Guide complet pour déployer Conseilux Training sur Render.

## 📋 Prérequis

- Compte GitHub (gratuit)
- Compte Render (gratuit)
- Code source de l'application

## 🔧 Étape 1: Préparer le Code

Tous les fichiers nécessaires sont déjà créés:
- ✅ `render.yaml` - Configuration Render
- ✅ `build.sh` - Script de build
- ✅ `requirements.txt` - Dépendances Python avec gunicorn
- ✅ `.env.example` - Template des variables d'environnement

## 📤 Étape 2: Pousser sur GitHub

### 2.1 Créer un dépôt GitHub

1. Allez sur https://github.com
2. Cliquez sur **"New repository"**
3. Nom: `conseilux-training`
4. Description: `Plateforme d'apprentissage en ligne`
5. Visibilité: **Private** (recommandé) ou Public
6. Cliquez sur **"Create repository"**

### 2.2 Initialiser Git et pousser le code

Ouvrez le terminal dans le dossier du projet:

```bash
# Initialiser Git
git init

# Créer .gitignore
echo "*.pyc
__pycache__/
.venv/
venv/
.env
app.db
*.db
.DS_Store
.vscode/
*.log" > .gitignore

# Ajouter tous les fichiers
git add .

# Premier commit
git commit -m "Initial commit - Conseilux Training Platform"

# Lier au dépôt GitHub (remplacez USERNAME par votre nom d'utilisateur)
git remote add origin https://github.com/USERNAME/conseilux-training.git

# Pousser le code
git branch -M main
git push -u origin main
```

## 🌐 Étape 3: Déployer sur Render

### 3.1 Créer un compte Render

1. Allez sur https://render.com
2. Cliquez sur **"Get Started"**
3. Inscrivez-vous avec GitHub (recommandé)

### 3.2 Créer la base de données PostgreSQL

1. Dans le dashboard Render, cliquez sur **"New +"**
2. Sélectionnez **"PostgreSQL"**
3. Configurez:
   - **Name**: `conseilux-db`
   - **Database**: `conseilux`
   - **User**: `conseilux_user`
   - **Region**: Choisissez le plus proche (ex: Frankfurt)
   - **Plan**: **Free**
4. Cliquez sur **"Create Database"**
5. ⏳ Attendez que la base soit créée (1-2 minutes)
6. 📋 **Copiez l'URL interne** (Internal Database URL)

### 3.3 Créer le Web Service

1. Cliquez sur **"New +"** → **"Web Service"**
2. Connectez votre dépôt GitHub `conseilux-training`
3. Configurez:
   - **Name**: `conseilux-training`
   - **Region**: Même région que la DB
   - **Branch**: `main`
   - **Runtime**: `Python 3`
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn run:app`
   - **Plan**: **Free**

### 3.4 Configurer les Variables d'Environnement

Dans la section **Environment**, ajoutez:

```
SECRET_KEY=votre-secret-key-tres-securise-changez-moi
FLASK_ENV=production
DATABASE_URL=[Collez l'URL de la base PostgreSQL]
PAYGATE_API_KEY=376cd4f8-7fff-4ba3-ba3a-e73444632857
PAYGATE_API_URL=https://api.paygate.co.za/v1
PAYGATE_RETURN_URL=https://conseilux-training.onrender.com/payment/return
PAYGATE_NOTIFY_URL=https://conseilux-training.onrender.com/payment/notify
COURSES_PER_PAGE=8
```

**⚠️ Important:**
- Remplacez `votre-secret-key-tres-securise-changez-moi` par une clé aléatoire
- Remplacez `[Collez l'URL de la base PostgreSQL]` par l'URL copiée
- Remplacez `conseilux-training` dans les URLs par votre nom de service

### 3.5 Déployer

1. Cliquez sur **"Create Web Service"**
2. ⏳ Attendez le déploiement (5-10 minutes)
3. 🎉 Votre site sera disponible sur: `https://conseilux-training.onrender.com`

## 🔐 Étape 4: Créer un Compte Admin

Une fois déployé, créez un admin via la console Render:

1. Dans votre Web Service, allez dans **"Shell"**
2. Exécutez:

```bash
python create_admin_auto.py
```

Ou créez un admin personnalisé:

```bash
python create_admin.py
```

## 📊 Étape 5: Migrer les Données (Optionnel)

Si vous avez des données locales à migrer:

1. Exportez depuis SQLite local
2. Utilisez le script de migration avec l'URL Render

## ✅ Vérification

Testez votre application:

- ✅ Page d'accueil: `https://votre-app.onrender.com`
- ✅ Connexion: `https://votre-app.onrender.com/auth/login`
- ✅ Admin: `https://votre-app.onrender.com/admin`
- ✅ Cours: `https://votre-app.onrender.com/courses`

## 🔄 Mises à Jour

Pour déployer des modifications:

```bash
git add .
git commit -m "Description des changements"
git push
```

Render redéploiera automatiquement! 🚀

## 📝 Notes Importantes

### Plan Gratuit Render
- ✅ 750 heures/mois
- ✅ Base PostgreSQL 90 jours
- ⚠️ L'app s'endort après 15 min d'inactivité
- ⚠️ Premier chargement peut prendre 30-60 secondes

### Domaine Personnalisé (Optionnel)
1. Achetez un domaine (ex: conseilux.com)
2. Dans Render → Settings → Custom Domain
3. Ajoutez votre domaine
4. Configurez les DNS

## 🆘 Dépannage

### Erreur de Build
- Vérifiez `requirements.txt`
- Vérifiez les logs dans Render

### Erreur de Base de Données
- Vérifiez que DATABASE_URL est correct
- Vérifiez que la DB est créée

### Application ne démarre pas
- Vérifiez les logs
- Vérifiez que toutes les variables d'environnement sont définies

## 🎯 Prochaines Étapes

1. ✅ Configurer un domaine personnalisé
2. ✅ Activer HTTPS (automatique sur Render)
3. ✅ Configurer les emails (SMTP)
4. ✅ Ajouter Google Analytics
5. ✅ Configurer les backups de base de données

---

**Construit par Daven's** 🚀
