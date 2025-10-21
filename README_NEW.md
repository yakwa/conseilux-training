# 🎓 Conseilux Training & Development

Une plateforme d'apprentissage en ligne moderne (LMS) construite avec Flask.

## ✨ Fonctionnalités Principales

### 🎓 Pour les Étudiants
- **Vidéos de cours** uploadées directement (HTML5 player)
- **Documents téléchargeables** (PDF, DOC, PPT, XLS, etc.)
- **Quiz interactifs** avec notation automatique
- **Interface à onglets** (Aperçu, Documents, Quiz)
- **Progression dans les cours**
- **Design 100% responsive** (mobile, tablette, desktop)

### 👨‍💼 Pour les Administrateurs
- **Gestion complète des cours** (création, modification, publication)
- **Organisation en modules et leçons**
- **Upload de vidéos** (jusqu'à 500MB)
- **Upload de documents** (jusqu'à 50MB)
- **Création de quiz** avec questions à choix multiples
- **Gestion des utilisateurs et catégories**
- **Dashboard administratif complet**

### 🎨 Design & UX
- **Responsive design** avec TailwindCSS
- **Navigation intuitive**
- **Interface moderne et épurée**
- **Optimisé mobile-first**

---

## 🚀 Installation Rapide

### 1. Prérequis
- Python 3.8+
- pip

### 2. Installation

```bash
# Activer l'environnement virtuel
.venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Configurer la base de données
python setup_new_features.py

# Lancer l'application
python run.py
```

### 3. Accès
- **Application**: http://127.0.0.1:5000
- **Admin**: http://127.0.0.1:5000/admin

### 4. Compte Admin par Défaut
- Email: `admin@conseilux.com`
- Mot de passe: `admin123`

---

## 📚 Documentation

- **[Guide de Démarrage Rapide](QUICK_START.md)** - Créez votre premier cours en 5 minutes
- **[Guide Complet](FEATURES_GUIDE.md)** - Documentation détaillée de toutes les fonctionnalités
- **[Guide de Migration](MIGRATION_GUIDE.md)** - Migration depuis l'ancienne version

---

## 🏗️ Architecture

```
conseilux/
├── app/
│   ├── admin/          # Interface administrateur
│   ├── auth/           # Authentification
│   ├── courses/        # Lecteur de cours et quiz
│   ├── main/           # Pages principales
│   ├── models.py       # Modèles de données
│   ├── utils.py        # Fonctions utilitaires
│   ├── static/         # Fichiers statiques
│   │   └── uploads/    # Vidéos, documents, images
│   └── templates/      # Templates HTML
├── config.py           # Configuration
├── run.py             # Point d'entrée
└── requirements.txt   # Dépendances
```

---

## 🛠️ Stack Technique

### Backend
- **Flask** - Framework web Python
- **SQLAlchemy** - ORM
- **Flask-Login** - Gestion des sessions
- **Flask-WTF** - Formulaires
- **Flask-Bcrypt** - Hachage des mots de passe

### Frontend
- **TailwindCSS** - Framework CSS
- **HTML5 Video** - Lecteur vidéo natif
- **JavaScript Vanilla** - Interactions

### Base de Données
- **SQLite** - Base de données (développement)
- Compatible PostgreSQL/MySQL (production)

---

## 📊 Modèles de Données

- **User** - Utilisateurs (étudiants et admins)
- **Category** - Catégories de cours
- **Course** - Cours
- **Module** - Modules d'un cours
- **Lesson** - Leçons d'un module
- **Document** - Documents téléchargeables
- **Quiz** - Quiz d'évaluation
- **QuizQuestion** - Questions des quiz
- **QuizOption** - Options de réponse
- **QuizAttempt** - Tentatives des étudiants
- **Enrollment** - Inscriptions aux cours
- **LessonProgress** - Progression des leçons

---

## 🎯 Utilisation Rapide

### Créer un Cours (Admin)
1. Accédez à `/admin`
2. Créez un cours avec titre, description, prix
3. Ajoutez des modules
4. Pour chaque module, ajoutez des leçons
5. Pour chaque leçon:
   - Uploadez une vidéo
   - Ajoutez du contenu
   - Uploadez des documents
   - Créez des quiz

### Suivre un Cours (Étudiant)
1. Parcourez le catalogue
2. Inscrivez-vous à un cours
3. Accédez au lecteur
4. Naviguez entre les leçons
5. Consultez les documents
6. Passez les quiz

---

## 🔧 Configuration

### Variables d'Environnement (.env)
```env
SECRET_KEY=votre-clé-secrète
DATABASE_URL=sqlite:///app.db
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=votre-email
MAIL_PASSWORD=votre-mot-de-passe
```

### Limites de Fichiers
- **Vidéos**: 500MB max (MP4, WebM, OGG, MOV, AVI)
- **Documents**: 50MB max (PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX, TXT, ZIP)
- **Images**: 5MB max (PNG, JPG, JPEG, GIF)

---

## 🚀 Déploiement Production

### Recommandations
1. Utilisez PostgreSQL ou MySQL
2. Configurez un serveur web (Nginx/Apache)
3. Utilisez Gunicorn comme serveur WSGI
4. Activez HTTPS
5. Configurez les variables d'environnement

### Exemple avec Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

---

## 📝 Licence

Ce projet est sous licence MIT.

---

## 👨‍💻 Auteur

**Construit par Daven's** 🚀

---

**© 2025 Conseilux Training & Development. Tous droits réservés.**
