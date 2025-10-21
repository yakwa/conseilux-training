# 🚀 Déploiement Rapide sur Render

## Étapes Simples

### 1️⃣ Pousser sur GitHub (5 min)

```bash
# Dans le dossier conseilux
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/VOTRE-USERNAME/conseilux-training.git
git push -u origin main
```

### 2️⃣ Créer la Base de Données sur Render (2 min)

1. Allez sur https://render.com
2. Cliquez **"New +"** → **"PostgreSQL"**
3. Name: `conseilux-db`
4. Plan: **Free**
5. Cliquez **"Create Database"**
6. 📋 **Copiez l'Internal Database URL**

### 3️⃣ Créer le Web Service (3 min)

1. Cliquez **"New +"** → **"Web Service"**
2. Connectez votre repo GitHub
3. Configurez:
   - Name: `conseilux-training`
   - Build Command: `./build.sh`
   - Start Command: `gunicorn run:app`
   - Plan: **Free**

### 4️⃣ Variables d'Environnement

Ajoutez dans **Environment**:

```
SECRET_KEY=changez-moi-par-une-cle-aleatoire-securisee
FLASK_ENV=production
DATABASE_URL=[URL de votre base PostgreSQL]
PAYGATE_API_KEY=376cd4f8-7fff-4ba3-ba3a-e73444632857
PAYGATE_API_URL=https://api.paygate.co.za/v1
PAYGATE_RETURN_URL=https://VOTRE-APP.onrender.com/payment/return
PAYGATE_NOTIFY_URL=https://VOTRE-APP.onrender.com/payment/notify
COURSES_PER_PAGE=8
```

### 5️⃣ Déployer

Cliquez **"Create Web Service"** et attendez 5-10 minutes.

### 6️⃣ Créer un Admin

Dans le Shell Render:

```bash
python create_admin_auto.py
```

## ✅ C'est Prêt!

Votre site: `https://votre-app.onrender.com`

---

**Besoin d'aide?** Consultez `DEPLOYMENT.md` pour le guide complet.
