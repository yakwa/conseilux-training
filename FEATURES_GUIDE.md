# Guide Complet des Fonctionnalités - Conseilux Training

## 🎯 Vue d'ensemble

Conseilux Training est maintenant une plateforme d'apprentissage complète avec:
- **Vidéos de cours** uploadées directement
- **Documents téléchargeables** (PDF, DOC, PPT, etc.)
- **Quiz interactifs** avec notation automatique
- **Design 100% responsive** (mobile, tablette, desktop)

---

## 📱 Responsivité Totale

Toutes les pages sont optimisées pour:
- **Mobile** (320px+)
- **Tablette** (768px+)
- **Desktop** (1024px+)

### Améliorations responsive:
- Navigation adaptative avec menu hamburger
- Grilles flexibles qui s'empilent sur mobile
- Textes et boutons redimensionnés
- Espacement optimisé pour chaque taille d'écran
- Sidebar qui passe en haut sur mobile

---

## 🎓 Structure des Cours

### Hiérarchie
```
Cours
  └─ Modules
      └─ Leçons
          ├─ Vidéo
          ├─ Contenu/Documentation
          ├─ Documents
          └─ Quiz
```

---

## 👨‍💼 Interface Admin

### Accès: `/admin`

### 1. Gestion des Cours
- Créer/modifier/supprimer des cours
- Ajouter images, prix, catégories
- Publier/dépublier

### 2. Gestion des Modules
- Depuis la liste des cours → **Modules**
- Créer des modules avec titre, description, ordre
- Organiser le contenu du cours

### 3. Gestion des Leçons
- Depuis un module → **Leçons**
- Ajouter titre, contenu, vidéo, durée
- **3 boutons d'action:**
  - **Documents** - Gérer les fichiers téléchargeables
  - **Quiz** - Créer des évaluations
  - **Modifier** - Éditer la leçon

### 4. Gestion des Documents
**Chemin:** Leçon → Documents → Nouveau Document

**Formats supportés:**
- PDF, DOC, DOCX
- PPT, PPTX
- XLS, XLSX
- TXT, ZIP

**Limite:** 50MB par fichier

**Fonctionnalités:**
- Upload de fichiers
- Titre et description
- Ordre d'affichage
- Téléchargement direct pour les étudiants

### 5. Gestion des Quiz
**Chemin:** Leçon → Quiz → Nouveau Quiz

**Configuration:**
- Titre et description
- Score de réussite (%)
- Ordre d'affichage

**Gestion des Questions:**
1. Créer un quiz
2. Ajouter des questions
3. Pour chaque question:
   - Texte de la question
   - Type: Choix multiple ou Vrai/Faux
   - Ordre

4. **Gérer les Options:**
   - Cliquer sur "Options" pour une question
   - Ajouter plusieurs options
   - Cocher la(les) bonne(s) réponse(s)
   - Bouton "+" pour ajouter des options
   - Bouton "✕" pour supprimer

---

## 🎬 Interface Étudiant

### Page de Détail du Cours
**Route:** `/course/<id>`

**Affichage:**
- Vidéo de prévisualisation (première leçon)
- Description complète
- Liste des modules et leçons
- Bouton d'inscription/continuer
- Prix et catégorie
- **100% responsive**

### Lecteur de Cours
**Route:** `/courses/player/<course_id>`

**Composants:**

#### 1. Lecteur Vidéo
- HTML5 player natif
- Contrôles complets
- Plein écran disponible

#### 2. Système d'Onglets
**📝 Aperçu**
- Titre de la leçon
- Contenu/documentation
- Description détaillée

**📄 Documents** (si disponibles)
- Liste des documents
- Informations (type, taille)
- Bouton de téléchargement
- Responsive: empilé sur mobile

**✅ Quiz** (si disponibles)
- Liste des quiz
- Nombre de questions
- Score requis
- Bouton "Commencer"

#### 3. Sidebar de Navigation
- Liste tous les modules
- Affiche toutes les leçons
- Leçon active en surbrillance
- Durée de chaque leçon
- Scrollable si contenu long
- **Passe en haut sur mobile**

### Passage de Quiz
**Route:** `/courses/quiz/<quiz_id>`

**Fonctionnalités:**
- Affichage des questions une par une
- Options à choix unique/multiple
- Validation requise pour toutes les questions
- Bouton "Soumettre"
- **Design responsive**

### Résultats du Quiz
**Route:** `/courses/quiz/result/<attempt_id>`

**Affichage:**
- Score en pourcentage
- Statut: Réussi ✓ ou Échoué ✗
- Comparaison avec score requis
- Bouton "Réessayer" si échoué
- Bouton "Retour au cours"
- **Animations et couleurs:**
  - Vert pour réussite
  - Rouge pour échec

---

## 🗄️ Base de Données

### Nouveaux Modèles

**Document**
- title, description
- file_path, file_type, file_size
- order, lesson_id

**Quiz**
- title, description
- passing_score (%)
- order, lesson_id

**QuizQuestion**
- question_text
- question_type (multiple_choice/true_false)
- order, quiz_id

**QuizOption**
- option_text
- is_correct (boolean)
- order, question_id

**QuizAttempt**
- user_id, quiz_id
- score (%)
- answers (JSON)
- completed_at

---

## 📂 Structure des Fichiers

### Uploads
```
app/static/uploads/
  ├── videos/          # Vidéos de cours (500MB max)
  ├── documents/       # Documents (50MB max)
  └── course_images/   # Images des cours
```

### Templates Admin
```
app/templates/admin/
  ├── documents.html           # Liste des documents
  ├── document_form.html       # Formulaire document
  ├── quizzes.html            # Liste des quiz
  ├── quiz_form.html          # Formulaire quiz
  ├── quiz_questions.html     # Liste des questions
  ├── question_form.html      # Formulaire question
  └── question_options.html   # Gestion des options
```

### Templates Cours
```
app/templates/courses/
  ├── player.html         # Lecteur principal (avec onglets)
  ├── take_quiz.html      # Interface de passage de quiz
  └── quiz_result.html    # Résultats du quiz
```

---

## 🎨 Design Responsive

### Breakpoints Tailwind
- **sm:** 640px (mobile landscape, petites tablettes)
- **md:** 768px (tablettes)
- **lg:** 1024px (desktop)
- **xl:** 1280px (grands écrans)

### Classes Utilisées
```html
<!-- Exemple de responsivité -->
<div class="px-4 sm:px-6 lg:px-8">           <!-- Padding adaptatif -->
<h1 class="text-xl sm:text-2xl lg:text-3xl"> <!-- Taille de texte -->
<div class="grid grid-cols-1 lg:grid-cols-3"> <!-- Grille responsive -->
<button class="w-full sm:w-auto">            <!-- Bouton pleine largeur mobile -->
```

---

## 🚀 Workflow Complet

### Pour l'Admin:
1. Créer un cours
2. Ajouter des modules
3. Pour chaque module, ajouter des leçons
4. Pour chaque leçon:
   - Uploader une vidéo
   - Ajouter du contenu
   - Uploader des documents
   - Créer des quiz avec questions

### Pour l'Étudiant:
1. Parcourir les cours
2. S'inscrire à un cours
3. Accéder au lecteur
4. Regarder les vidéos
5. Consulter la documentation (onglet Aperçu)
6. Télécharger les documents (onglet Documents)
7. Passer les quiz (onglet Quiz)
8. Voir ses résultats
9. Progresser dans le cours

---

## 🔧 Configuration

### Formats Autorisés
```python
# config.py
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'webm', 'ogg', 'mov', 'avi'}
ALLOWED_DOCUMENT_EXTENSIONS = {'pdf', 'doc', 'docx', 'ppt', 'pptx', 'xls', 'xlsx', 'txt', 'zip'}
```

### Limites de Taille
```python
MAX_VIDEO_SIZE = 500 * 1024 * 1024  # 500MB
MAX_DOCUMENT_SIZE = 50 * 1024 * 1024  # 50MB
MAX_CONTENT_LENGTH = 500 * 1024 * 1024  # Flask global
```

---

## 📊 Fonctionnalités Clés

### ✅ Vidéos
- Upload direct (pas de YouTube)
- HTML5 player natif
- Contrôles complets
- Responsive

### ✅ Documents
- Multi-formats
- Téléchargement direct
- Affichage des métadonnées
- Organisation par ordre

### ✅ Quiz
- Questions à choix multiples
- Vrai/Faux
- Notation automatique
- Score de passage configurable
- Historique des tentatives
- Possibilité de réessayer

### ✅ Responsive
- Mobile-first
- Tablette optimisée
- Desktop full-featured
- Navigation adaptative
- Grilles flexibles

---

## 🎯 Points d'Attention

### Sécurité
- Vérification des types de fichiers
- Limite de taille
- Noms de fichiers randomisés
- Vérification d'inscription pour les quiz

### Performance
- Vidéos streamées (pas de téléchargement complet)
- Documents en téléchargement direct
- Pagination possible pour grandes listes

### UX
- Feedback visuel clair
- Messages de succès/erreur
- Navigation intuitive
- Design cohérent

---

## 🔄 Migration

Si vous avez des données existantes, exécutez:
```bash
python migrate_video_column.py
```

Puis recréez la base de données pour les nouveaux modèles:
```bash
# Dans Python shell
from app import create_app, db
app = create_app('development')
with app.app_context():
    db.create_all()
```

---

## 📞 Support

Pour toute question sur l'utilisation de la plateforme, consultez ce guide ou contactez l'administrateur système.

**Construit par Daven's** 🚀
