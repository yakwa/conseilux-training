# 💳 Guide de Configuration PayGate

## 📋 Vue d'ensemble

Ce guide vous explique comment configurer les paiements mobiles avec PayGate sur Conseilux Training.

---

## 🎯 Fonctionnalités

### Méthodes de Paiement Supportées
- **Mobile Money** (Airtel Money, M-Pesa, Orange Money)
- **Cartes Bancaires** (Visa, Mastercard)

### Flux de Paiement
1. L'étudiant clique sur "Acheter maintenant"
2. Entre son numéro de téléphone
3. Est redirigé vers PayGate
4. Confirme le paiement sur son téléphone
5. Est automatiquement inscrit au cours

---

## 🔧 Configuration

### 1. Créer un Compte PayGate

1. Visitez [PayGate](https://www.paygate.co.za)
2. Créez un compte marchand
3. Récupérez vos identifiants:
   - **PAYGATE_ID**: Votre identifiant marchand
   - **PAYGATE_SECRET**: Votre clé secrète

### 2. Configurer les Variables d'Environnement

Créez ou modifiez le fichier `.env`:

```env
# PayGate Configuration
PAYGATE_ID=10011072130
PAYGATE_SECRET=secret
PAYGATE_API_URL=https://secure.paygate.co.za/payweb3/process.trans
PAYGATE_RETURN_URL=http://votre-domaine.com/payment/return
PAYGATE_NOTIFY_URL=http://votre-domaine.com/payment/notify
```

### 3. URLs de Retour

**Important**: Configurez ces URLs dans votre compte PayGate:

- **Return URL**: `http://votre-domaine.com/payment/return`
  - Page où l'utilisateur revient après paiement
  
- **Notify URL**: `http://votre-domaine.com/payment/notify`
  - Webhook pour les notifications de paiement

### 4. Installer les Dépendances

```bash
pip install requests
```

### 5. Créer les Tables de Base de Données

```bash
python setup_new_features.py
```

---

## 🚀 Utilisation

### Pour les Étudiants

1. **Parcourir les cours**
   - Allez sur la page d'accueil
   - Cliquez sur un cours payant

2. **Initier le paiement**
   - Cliquez sur "Acheter maintenant"
   - Choisissez Mobile Money ou Carte
   - Entrez votre numéro de téléphone
   - Cliquez sur "Payer"

3. **Confirmer sur le téléphone**
   - Recevez une notification sur votre téléphone
   - Entrez votre PIN Mobile Money
   - Confirmez le paiement

4. **Accéder au cours**
   - Vous êtes automatiquement inscrit
   - Accédez immédiatement au contenu

### Pour les Administrateurs

1. **Définir le prix d'un cours**
   - Allez dans Admin → Cours
   - Créez ou modifiez un cours
   - Définissez le prix (0 = gratuit)

2. **Suivre les paiements**
   - Les paiements sont enregistrés dans la base de données
   - Consultez le modèle `Payment` pour les détails

---

## 📊 Modèle de Données

### Table: payments

```python
id                  # ID unique
amount              # Montant (float)
currency            # Devise (USD, EUR, etc.)
payment_method      # mobile_money, card
phone_number        # Numéro de téléphone
transaction_id      # ID de transaction unique
paygate_reference   # Référence PayGate
status              # pending, completed, failed, cancelled
created_at          # Date de création
completed_at        # Date de complétion
error_message       # Message d'erreur si échec
user_id             # ID de l'utilisateur
course_id           # ID du cours
```

### Statuts de Paiement

- **pending**: En attente de confirmation
- **completed**: Paiement réussi
- **failed**: Paiement échoué
- **cancelled**: Paiement annulé

---

## 🔐 Sécurité

### Checksum

Toutes les requêtes vers PayGate incluent un checksum MD5:

```python
def generate_checksum(data, secret):
    checksum_string = ''.join([str(data.get(key, '')) for key in sorted(data.keys())])
    checksum_string += secret
    return hashlib.md5(checksum_string.encode()).hexdigest()
```

### Vérification des Webhooks

Le webhook `/payment/notify` vérifie le checksum avant de traiter:

```python
received_checksum = data.pop('CHECKSUM', '')
calculated_checksum = generate_checksum(data, PAYGATE_SECRET)

if received_checksum != calculated_checksum:
    return 'Invalid checksum', 400
```

---

## 🧪 Mode Test

### Utiliser l'Environnement de Test PayGate

1. Utilisez les identifiants de test:
   ```env
   PAYGATE_ID=10011072130
   PAYGATE_SECRET=secret
   ```

2. Numéros de test Mobile Money:
   - **Succès**: +243 999 999 999
   - **Échec**: +243 888 888 888

3. Cartes de test:
   - **Visa**: 4000 0000 0000 0002
   - **Mastercard**: 5200 0000 0000 0007

---

## 📱 Interface Utilisateur

### Page de Paiement (`/payment/initiate/<course_id>`)

**Fonctionnalités**:
- Affichage du cours et du prix
- Sélection de la méthode de paiement
- Saisie du numéro de téléphone
- Design 100% responsive
- Validation du formulaire

### Page de Statut (`/payment/status/<payment_id>`)

**Affichage**:
- Statut du paiement (succès/échec/en attente)
- Détails de la transaction
- Actions selon le statut
- Design responsive

### Historique (`/payment/history`)

**Fonctionnalités**:
- Liste de tous les paiements
- Filtrage par statut
- Vue desktop et mobile
- Lien vers les détails

---

## 🔄 Flux de Paiement Détaillé

```
1. Utilisateur clique "Acheter"
   ↓
2. Formulaire de paiement
   ↓
3. Création de Payment (status: pending)
   ↓
4. Requête à PayGate API
   ↓
5. Redirection vers PayGate
   ↓
6. Utilisateur confirme sur téléphone
   ↓
7. PayGate traite le paiement
   ↓
8. Webhook /payment/notify
   ↓
9. Mise à jour Payment (status: completed)
   ↓
10. Création de Enrollment
    ↓
11. Redirection vers /payment/return
    ↓
12. Accès au cours
```

---

## 🛠️ Dépannage

### Erreur: "Invalid checksum"
- Vérifiez que `PAYGATE_SECRET` est correct
- Assurez-vous que les données sont triées alphabétiquement

### Paiement bloqué en "pending"
- Vérifiez que le webhook est accessible
- Consultez les logs PayGate
- Vérifiez la configuration NOTIFY_URL

### Redirection échoue
- Vérifiez RETURN_URL dans .env
- Assurez-vous que l'URL est accessible publiquement
- Utilisez ngrok pour le développement local

### Webhook non reçu
- Vérifiez que NOTIFY_URL est publique
- Utilisez ngrok: `ngrok http 5000`
- Configurez l'URL ngrok dans PayGate

---

## 🌐 Développement Local avec ngrok

Pour tester les webhooks en local:

```bash
# Installer ngrok
# Télécharger depuis https://ngrok.com

# Démarrer ngrok
ngrok http 5000

# Copier l'URL HTTPS (ex: https://abc123.ngrok.io)
# Mettre à jour .env:
PAYGATE_RETURN_URL=https://abc123.ngrok.io/payment/return
PAYGATE_NOTIFY_URL=https://abc123.ngrok.io/payment/notify
```

---

## 📈 Production

### Checklist de Déploiement

- [ ] Obtenir des identifiants PayGate de production
- [ ] Configurer les URLs de production
- [ ] Activer HTTPS (obligatoire)
- [ ] Tester tous les flux de paiement
- [ ] Configurer les webhooks dans PayGate
- [ ] Monitorer les transactions
- [ ] Mettre en place des alertes d'erreur

### URLs de Production

```env
PAYGATE_RETURN_URL=https://conseilux.com/payment/return
PAYGATE_NOTIFY_URL=https://conseilux.com/payment/notify
```

---

## 📞 Support

### PayGate Support
- Email: support@paygate.co.za
- Téléphone: +27 (0)87 820 2020
- Documentation: https://docs.paygate.co.za

### Conseilux Support
- Consultez la documentation dans le code
- Vérifiez les logs de l'application
- Contactez l'équipe de développement

---

## 🎓 Exemples de Code

### Créer un Paiement Manuellement

```python
from app.models import Payment
from app import db

payment = Payment(
    amount=99.99,
    currency='USD',
    payment_method='mobile_money',
    phone_number='+243999999999',
    transaction_id='TXN-ABC123',
    status='pending',
    user_id=1,
    course_id=1
)
db.session.add(payment)
db.session.commit()
```

### Vérifier un Paiement

```python
payment = Payment.query.filter_by(transaction_id='TXN-ABC123').first()
print(f"Status: {payment.status}")
print(f"Amount: {payment.amount} {payment.currency}")
```

### Lister les Paiements d'un Utilisateur

```python
payments = Payment.query.filter_by(user_id=1).all()
for payment in payments:
    print(f"{payment.transaction_id}: {payment.status}")
```

---

## ✅ Tests

### Tester le Flux Complet

1. Créer un cours payant (prix > 0)
2. Se connecter comme étudiant
3. Cliquer sur "Acheter maintenant"
4. Remplir le formulaire
5. Utiliser un numéro de test
6. Vérifier la redirection PayGate
7. Confirmer le paiement
8. Vérifier l'inscription automatique

### Vérifier la Base de Données

```sql
-- Voir tous les paiements
SELECT * FROM payments;

-- Paiements réussis
SELECT * FROM payments WHERE status = 'completed';

-- Paiements en attente
SELECT * FROM payments WHERE status = 'pending';
```

---

**Système de paiement PayGate implémenté avec succès! 💳**

**Construit par Daven's** 🚀
