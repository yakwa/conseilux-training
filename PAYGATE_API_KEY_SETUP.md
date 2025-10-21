# 🔑 Configuration PayGate avec Clé API

## ✅ Configuration Simplifiée

Votre plateforme utilise maintenant l'API REST de PayGate avec authentification par clé API, ce qui est plus simple et moderne que l'ancien système ID/Secret.

---

## 🚀 Configuration Rapide

### 1. Fichier .env

Créez ou modifiez votre fichier `.env`:

```env
# PayGate API Key
PAYGATE_API_KEY=376cd4f8-7fff-4ba3-ba3a-e73444632857
PAYGATE_API_URL=https://api.paygate.co.za/v1
PAYGATE_RETURN_URL=http://127.0.0.1:5000/payment/return
PAYGATE_NOTIFY_URL=http://127.0.0.1:5000/payment/notify
```

### 2. Démarrer l'Application

```bash
# Activer l'environnement
.venv\Scripts\activate

# Installer les dépendances
pip install requests

# Créer les tables
python setup_new_features.py

# Démarrer
python run.py
```

---

## 🔧 Comment ça Marche

### Authentification

Toutes les requêtes vers l'API PayGate incluent un header d'authentification:

```python
headers = {
    'Authorization': 'Bearer 376cd4f8-7fff-4ba3-ba3a-e73444632857',
    'Content-Type': 'application/json'
}
```

### Création d'un Paiement

**Endpoint:** `POST https://api.paygate.co.za/v1/payments`

**Payload:**
```json
{
  "reference": "TXN-ABC123",
  "amount": 50.00,
  "currency": "USD",
  "return_url": "http://127.0.0.1:5000/payment/return",
  "notify_url": "http://127.0.0.1:5000/payment/notify",
  "customer": {
    "email": "student@example.com",
    "phone": "+243999999999",
    "first_name": "Jean"
  },
  "payment_method": "mobile_money",
  "metadata": {
    "user_id": 1,
    "course_id": 5,
    "course_title": "Python pour Débutants"
  }
}
```

**Réponse:**
```json
{
  "payment_id": "pay_xyz789",
  "payment_url": "https://pay.paygate.co.za/checkout/pay_xyz789",
  "status": "pending"
}
```

### Vérification du Statut

**Endpoint:** `GET https://api.paygate.co.za/v1/payments/{payment_id}`

**Réponse:**
```json
{
  "payment_id": "pay_xyz789",
  "reference": "TXN-ABC123",
  "amount": 50.00,
  "currency": "USD",
  "status": "completed",
  "payment_method": "mobile_money",
  "completed_at": "2025-10-21T13:15:00Z"
}
```

### Webhook (Notification)

**Endpoint:** `POST http://127.0.0.1:5000/payment/notify`

**Payload reçu:**
```json
{
  "payment_id": "pay_xyz789",
  "reference": "TXN-ABC123",
  "status": "completed",
  "amount": 50.00,
  "currency": "USD",
  "message": "Payment successful"
}
```

---

## 📊 Statuts de Paiement

| Statut | Description |
|--------|-------------|
| `pending` | En attente de confirmation |
| `processing` | En cours de traitement |
| `completed` | Paiement réussi ✅ |
| `success` | Paiement réussi ✅ |
| `approved` | Paiement approuvé ✅ |
| `failed` | Paiement échoué ❌ |
| `declined` | Paiement refusé ❌ |
| `rejected` | Paiement rejeté ❌ |
| `cancelled` | Paiement annulé ⚠️ |

---

## 🧪 Tests

### Données de Test

**Numéros Mobile Money:**
```
Succès: +243 999 999 999
Échec:  +243 888 888 888
```

**Montants de Test:**
```
< 100 USD  : Succès automatique
> 1000 USD : Échec automatique
```

### Tester un Paiement

1. Créez un cours avec prix = 50$
2. Connectez-vous comme étudiant
3. Cliquez "Acheter maintenant"
4. Entrez `+243999999999`
5. Soumettez le formulaire

**Résultat attendu:**
- Redirection vers PayGate
- Confirmation du paiement
- Inscription automatique
- Accès au cours

---

## 🔐 Sécurité

### En Production

1. **HTTPS Obligatoire**
   ```env
   PAYGATE_RETURN_URL=https://conseilux.com/payment/return
   PAYGATE_NOTIFY_URL=https://conseilux.com/payment/notify
   ```

2. **Protéger la Clé API**
   - Ne jamais commiter le fichier `.env`
   - Utiliser des variables d'environnement serveur
   - Restreindre l'accès au fichier

3. **Valider les Webhooks**
   - Vérifier l'origine des requêtes
   - Valider la signature (si fournie par PayGate)
   - Logger toutes les notifications

### Webhook avec ngrok (Développement)

```bash
# Installer ngrok
# https://ngrok.com/download

# Démarrer ngrok
ngrok http 5000

# Mettre à jour .env avec l'URL ngrok
PAYGATE_NOTIFY_URL=https://abc123.ngrok.io/payment/notify
PAYGATE_RETURN_URL=https://abc123.ngrok.io/payment/return
```

---

## 📝 Logs et Débogage

### Activer les Logs

```python
# Dans app/__init__.py
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger('paygate')
```

### Voir les Requêtes

```python
# Dans app/payments/routes.py
print(f"PayGate Request: {paygate_data}")
print(f"PayGate Response: {response.json()}")
```

### Vérifier la Base de Données

```sql
-- Voir tous les paiements
SELECT * FROM payments ORDER BY created_at DESC;

-- Paiements en attente
SELECT * FROM payments WHERE status = 'pending';

-- Revenus du jour
SELECT SUM(amount) FROM payments 
WHERE status = 'completed' 
AND DATE(created_at) = CURRENT_DATE;
```

---

## 🔄 Flux Complet

```
1. Étudiant clique "Acheter"
   ↓
2. POST /payment/initiate/<course_id>
   - Crée Payment (status: pending)
   - Génère transaction_id
   ↓
3. POST https://api.paygate.co.za/v1/payments
   - Headers: Authorization Bearer <API_KEY>
   - Body: JSON avec détails du paiement
   ↓
4. PayGate retourne payment_url
   ↓
5. Redirection vers payment_url
   - Utilisateur confirme sur téléphone
   ↓
6. PayGate traite le paiement
   ↓
7. POST /payment/notify (Webhook)
   - PayGate envoie le statut
   - Mise à jour Payment
   - Création Enrollment
   ↓
8. GET /payment/return
   - Vérification du statut via API
   - Affichage du résultat
   - Redirection vers cours
```

---

## ⚡ Avantages de l'API Key

### vs Ancien Système (ID/Secret + Checksum)

✅ **Plus Simple**
- Pas de génération de checksum MD5
- Pas de tri alphabétique des paramètres
- Authentification standard Bearer token

✅ **Plus Moderne**
- API REST JSON
- Réponses structurées
- Meilleure documentation

✅ **Plus Sécurisé**
- Clé API révocable
- HTTPS obligatoire
- Pas de transmission de secret

✅ **Plus Flexible**
- Métadonnées personnalisées
- Webhooks JSON
- Meilleure gestion d'erreurs

---

## 🛠️ Dépannage

### Erreur: "Unauthorized"
```
Vérifiez que PAYGATE_API_KEY est correct dans .env
```

### Erreur: "Invalid payment_url"
```
L'API PayGate peut retourner un format différent
Vérifiez la réponse: print(response.json())
```

### Webhook non reçu
```
1. Utilisez ngrok pour exposer localhost
2. Vérifiez que NOTIFY_URL est accessible
3. Consultez les logs PayGate
```

### Paiement bloqué en "pending"
```
1. Vérifiez le webhook
2. Appelez manuellement GET /payments/{id}
3. Vérifiez les logs de l'application
```

---

## 📞 Support PayGate

**Documentation API:**
- https://docs.paygate.co.za/api

**Support:**
- Email: support@paygate.co.za
- Téléphone: +27 (0)87 820 2020

**Dashboard:**
- https://dashboard.paygate.co.za

---

## ✅ Checklist de Production

- [ ] Clé API de production obtenue
- [ ] HTTPS activé sur le domaine
- [ ] URLs de retour/notification configurées
- [ ] Webhook testé avec ngrok
- [ ] Logs activés
- [ ] Monitoring en place
- [ ] Tests de bout en bout effectués
- [ ] Documentation à jour

---

**Configuration avec clé API terminée! 🔑**

**Système plus simple et plus sécurisé!** 🚀

**Construit par Daven's**
