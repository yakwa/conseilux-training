# Conseilux Training

Plateforme e-learning professionnelle construite avec Flask, SQLAlchemy, TailwindCSS et Flask-Login.

## Fonctionnalités
- Authentification (inscription, connexion, déconnexion, hash Bcrypt)
- Accès restreint aux cours (utilisateurs connectés uniquement)
- Espace étudiant (mes cours, lecteur de cours placeholder)
- Espace admin moderne (dark mode + sidebar) avec tableau de bord, gestion des utilisateurs, cours et catégories
- Téléversement d'images (miniatures de cours) avec redimensionnement
-Une plateforme d'apprentissage en ligne moderne (LMS) construite avec Flask.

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
- **Gestion des utilisateurs**
- **Dashboard administratif**

### 🎨 Design & UX
- **Responsive design** avec TailwindCSS
- **Navigation intuitive**
- **Interface moderne et épurée**
- **Optimisé mobile-first**

## Démarrage rapide
1. Créez un environnement virtuel et installez les dépendances
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Variables d'environnement
- Copiez `.env.example` vers `.env` et adaptez si besoin.

3. Initialisez la base et données de démo
```
python seed.py
```

4. Lancez le serveur
```
python run.py
```

- Accueil: http://127.0.0.1:5000
- Admin: http://127.0.0.1:5000/admin/login

### Compte admin de démo
- Email: `admin@conseilux.com`
- Mot de passe: `admin123`

## Structure du projet
```
app/
  admin/ (routes, formulaires, templates admin)
  auth/ (authentification)
  courses/ (lecteur/logiciel cours)
  main/ (pages publiques et étudiant)
  templates/ (Jinja2)
  static/uploads/ (images)
config.py
run.py
seed.py
requirements.txt
```

## Personnalisation UI
- Les couleurs (bleu/orange) sont configurées via Tailwind CDN dans `templates/base.html` et `templates/admin/base.html`.

## Aller plus loin
- Paiements (Stripe Checkout)
- Quiz par cours (modèles + formulaires + notation)
- Lecteur de cours enrichi (playlist modules/leçons + suivi de progression)
- Envoi d’e-mails réel (Flask-Mail ou provider externe)

## Sécurité
- Mots de passe hashés (Bcrypt)
- Cookies de session signés (SECRET_KEY dans `.env`)
