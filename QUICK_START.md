# 🚀 Guide de Démarrage Rapide - Conseilux Training

## ⚡ Installation et Configuration

### 1. Activer l'environnement virtuel
```bash
.venv\Scripts\activate
```

### 2. Configurer la base de données
```bash
# Si vous avez des données existantes avec video_url
python migrate_video_column.py

# Créer les nouvelles tables
python setup_new_features.py
```

### 3. Démarrer le serveur
```bash
python run.py
```

Le serveur démarre sur: **http://127.0.0.1:5000**

---

## 👨‍💼 Premier Cours - Guide Pas à Pas

### Étape 1: Connexion Admin
1. Allez sur `/admin`
2. Connectez-vous avec un compte admin

### Étape 2: Créer un Cours
1. Cliquez sur **Cours** → **Nouveau cours**
2. Remplissez:
   - Titre: "Introduction à Python"
   - Description: "Apprenez les bases de Python"
   - Prix: 0 (gratuit)
   - Catégorie: Sélectionnez une catégorie
   - Image: Uploadez une image (optionnel)
3. Cochez **Publier**
4. Cliquez **Save**

### Étape 3: Créer un Module
1. Dans la liste des cours, cliquez **Modules**
2. Cliquez **Nouveau Module**
3. Remplissez:
   - Titre: "Les Bases"
   - Description: "Concepts fondamentaux"
   - Ordre: 0
4. Cliquez **Save Module**

### Étape 4: Créer une Leçon
1. Cliquez sur le module créé
2. Cliquez **Nouvelle Leçon**
3. Remplissez:
   - Titre: "Variables et Types"
   - Contenu: "Dans cette leçon, nous allons apprendre..."
   - Vidéo: Uploadez un fichier MP4
   - Durée: 15 (minutes)
   - Ordre: 0
4. Cliquez **Save Lesson**

### Étape 5: Ajouter des Documents
1. Dans la liste des leçons, cliquez **Documents**
2. Cliquez **Nouveau Document**
3. Remplissez:
   - Titre: "Slides du cours"
   - Description: "Présentation PowerPoint"
   - Fichier: Uploadez un PDF/PPT
   - Ordre: 0
4. Cliquez **Enregistrer**

### Étape 6: Créer un Quiz
1. Dans la liste des leçons, cliquez **Quiz**
2. Cliquez **Nouveau Quiz**
3. Remplissez:
   - Titre: "Test de connaissances"
   - Description: "Vérifiez votre compréhension"
   - Score de réussite: 70
   - Ordre: 0
4. Cliquez **Enregistrer**

### Étape 7: Ajouter des Questions
1. Cliquez **Questions** sur le quiz créé
2. Cliquez **Nouvelle Question**
3. Remplissez:
   - Question: "Qu'est-ce qu'une variable ?"
   - Type: Choix multiple
   - Ordre: 0
4. Cliquez **Enregistrer**

### Étape 8: Configurer les Options
1. Vous êtes redirigé vers la page des options
2. Ajoutez les options:
   - Option 1: "Un conteneur pour stocker des données" ✓ (Cochez Correcte)
   - Option 2: "Une fonction Python"
   - Option 3: "Un type de boucle"
   - Option 4: "Un module"
3. Utilisez **+ Ajouter une option** pour plus d'options
4. Cliquez **Enregistrer les options**

---

## 🎓 Tester en tant qu'Étudiant

### 1. Créer un compte étudiant
1. Déconnectez-vous de l'admin
2. Allez sur `/auth/register`
3. Créez un compte

### 2. S'inscrire au cours
1. Allez sur la page d'accueil
2. Cliquez sur le cours créé
3. Cliquez **S'inscrire**

### 3. Suivre le cours
1. Cliquez **Continuer**
2. Vous êtes dans le lecteur de cours
3. Regardez la vidéo
4. Explorez les onglets:
   - **📝 Aperçu**: Contenu de la leçon
   - **📄 Documents**: Téléchargez les fichiers
   - **✅ Quiz**: Passez le test

### 4. Passer le quiz
1. Cliquez sur l'onglet **Quiz**
2. Cliquez **Commencer le quiz**
3. Répondez aux questions
4. Cliquez **Soumettre le quiz**
5. Voyez votre résultat!

---

## 📱 Tester la Responsivité

### Ouvrir les DevTools
1. Appuyez sur **F12** dans votre navigateur
2. Cliquez sur l'icône de responsive design (📱)
3. Testez différentes tailles:
   - iPhone SE (375px)
   - iPad (768px)
   - Desktop (1920px)

### Points à vérifier
- ✅ Navigation adaptative
- ✅ Grilles qui s'empilent sur mobile
- ✅ Boutons pleine largeur sur mobile
- ✅ Textes lisibles sur tous les écrans
- ✅ Vidéos responsive
- ✅ Sidebar qui passe en haut sur mobile

---

## 🎨 Personnalisation

### Couleurs (dans base.html)
```javascript
tailwind.config = {
  theme: {
    extend: {
      colors: {
        brand: {
          blue: '#2563EB',    // Bleu principal
          orange: '#F97316'   // Orange accent
        }
      }
    }
  }
}
```

### Footer
Déjà personnalisé avec:
- "Conseilux Training & Development"
- "Construit par Daven's"

---

## 🔧 Dépannage

### Erreur: "No module named 'flask_bcrypt'"
```bash
.venv\Scripts\activate
pip install -r requirements.txt
```

### Erreur: "Table doesn't exist"
```bash
python setup_new_features.py
```

### Vidéo ne se charge pas
- Vérifiez que le fichier est en MP4
- Vérifiez la taille (max 500MB)
- Vérifiez que le dossier `app/static/uploads/videos/` existe

### Document ne se télécharge pas
- Vérifiez le format (PDF, DOC, etc.)
- Vérifiez la taille (max 50MB)
- Vérifiez que le dossier `app/static/uploads/documents/` existe

---

## 📊 Structure Recommandée

```
Cours: "Formation Python Complète"
  │
  ├─ Module 1: "Les Bases"
  │   ├─ Leçon 1: "Introduction"
  │   │   ├─ Vidéo: intro.mp4
  │   │   ├─ Document: slides.pdf
  │   │   └─ Quiz: "Test d'introduction"
  │   │
  │   └─ Leçon 2: "Variables"
  │       ├─ Vidéo: variables.mp4
  │       ├─ Documents: exercices.pdf, correction.pdf
  │       └─ Quiz: "Test sur les variables"
  │
  └─ Module 2: "Structures de Contrôle"
      └─ ...
```

---

## 🎯 Checklist de Lancement

### Avant de publier un cours:
- [ ] Vidéo uploadée et testée
- [ ] Contenu de la leçon rédigé
- [ ] Documents ajoutés (si applicable)
- [ ] Quiz créé avec au moins 5 questions
- [ ] Toutes les questions ont des options
- [ ] Au moins une option correcte par question
- [ ] Score de réussite configuré (70% recommandé)
- [ ] Testé en tant qu'étudiant
- [ ] Vérifié sur mobile

---

## 🚀 Prochaines Étapes

1. **Créez du contenu**
   - Préparez vos vidéos
   - Créez vos documents
   - Rédigez vos quiz

2. **Organisez vos cours**
   - Structurez en modules logiques
   - Ordonnez les leçons
   - Définissez la progression

3. **Testez tout**
   - Parcourez chaque cours
   - Vérifiez tous les liens
   - Testez sur mobile

4. **Lancez!**
   - Publiez vos cours
   - Invitez vos étudiants
   - Collectez les feedbacks

---

## 📞 Ressources

- **Guide complet**: `FEATURES_GUIDE.md`
- **Migration**: `MIGRATION_GUIDE.md`
- **Code source**: Tous les fichiers sont commentés

**Bon enseignement! 🎓**
