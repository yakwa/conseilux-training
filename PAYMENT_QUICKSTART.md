# 🚀 Démarrage Rapide - Paiements PayGate

## ⚡ Configuration en 5 Minutes

### 1. Installer les Dépendances

```bash
# Activer l'environnement virtuel
.venv\Scripts\activate

# Installer requests
pip install requests
```

### 2. Configurer PayGate

Créez ou modifiez `.env`:

```env
# Mode Test PayGate
PAYGATE_ID=10011072130
PAYGATE_SECRET=secret
PAYGATE_API_URL=https://secure.paygate.co.za/payweb3/process.trans
PAYGATE_RETURN_URL=http://127.0.0.1:5000/payment/return
PAYGATE_NOTIFY_URL=http://127.0.0.1:5000/payment/notify
```

### 3. Créer les Tables

```bash
python setup_new_features.py
```

### 4. Démarrer le Serveur

```bash
python run.py
```

---

## 🎯 Test Rapide

### Créer un Cours Payant

1. Allez sur `/admin`
2. Créez un cours avec **prix > 0** (ex: 50$)
3. Publiez le cours

### Tester le Paiement

1. Déconnectez-vous de l'admin
2. Créez un compte étudiant
3. Cliquez sur le cours payant
4. Cliquez **"Acheter maintenant"**
5. Entrez: `+243999999999` (numéro de test)
6. Cliquez **"Payer"**

### Résultat

✅ Vous serez redirigé vers PayGate  
✅ Le paiement sera traité  
✅ Vous serez automatiquement inscrit  
✅ Accès immédiat au cours  

---

## 📱 Méthodes de Paiement

### Mobile Money
- **Airtel Money**
- **M-Pesa (Vodacom)**
- **Orange Money**

### Cartes Bancaires
- **Visa**
- **Mastercard**

---

## 🔍 Vérifier les Paiements

### Dans l'Application

1. Cliquez sur l'icône 💳 dans la navigation
2. Consultez l'historique des paiements
3. Cliquez sur "Détails" pour voir le statut

### Dans la Base de Données

```bash
# Ouvrir la console Python
python

# Dans la console:
from app import create_app, db
from app.models import Payment

app = create_app('development')
with app.app_context():
    payments = Payment.query.all()
    for p in payments:
        print(f"{p.transaction_id}: {p.status} - {p.amount}$")
```

---

## 🌐 Test avec Webhook (ngrok)

Pour tester les webhooks en local:

```bash
# 1. Télécharger ngrok
# https://ngrok.com/download

# 2. Démarrer ngrok
ngrok http 5000

# 3. Copier l'URL HTTPS (ex: https://abc123.ngrok.io)

# 4. Mettre à jour .env
PAYGATE_RETURN_URL=https://abc123.ngrok.io/payment/return
PAYGATE_NOTIFY_URL=https://abc123.ngrok.io/payment/notify

# 5. Redémarrer le serveur
python run.py
```

---

## 💡 Numéros de Test

### Mobile Money - Succès
```
+243 999 999 999
```

### Mobile Money - Échec
```
+243 888 888 888
```

### Cartes de Test

**Visa (Succès)**
```
Numéro: 4000 0000 0000 0002
CVV: 123
Date: 12/25
```

**Mastercard (Succès)**
```
Numéro: 5200 0000 0000 0007
CVV: 123
Date: 12/25
```

---

## 🎨 Pages Disponibles

### `/payment/initiate/<course_id>`
Page de paiement avec formulaire

### `/payment/return`
Page de retour après paiement

### `/payment/status/<payment_id>`
Détails d'un paiement

### `/payment/history`
Historique des paiements

---

## 🔧 Dépannage Rapide

### Erreur: "Module 'requests' not found"
```bash
pip install requests
```

### Erreur: "Table 'payments' doesn't exist"
```bash
python setup_new_features.py
```

### Paiement bloqué en "pending"
- Vérifiez que le webhook est accessible
- Utilisez ngrok pour le développement local

### Redirection échoue
- Vérifiez RETURN_URL dans .env
- Assurez-vous que le serveur est démarré

---

## ✅ Checklist

- [ ] Dépendances installées
- [ ] .env configuré
- [ ] Tables créées
- [ ] Serveur démarré
- [ ] Cours payant créé
- [ ] Test de paiement effectué
- [ ] Paiement visible dans l'historique

---

## 📚 Documentation Complète

Pour plus de détails, consultez:
- **PAYGATE_SETUP.md** - Configuration complète
- **FEATURES_GUIDE.md** - Guide des fonctionnalités

---

**Paiements mobiles activés! 💳**

**Prêt à accepter des paiements en 5 minutes!** 🚀
