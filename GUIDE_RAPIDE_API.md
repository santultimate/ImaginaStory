# 🚀 Guide Rapide : Configuration Clé API OpenAI

## ⚡ **Méthode Rapide (Script Automatique)**

```bash
# Depuis la racine du projet
./scripts/configure_openai.sh
```

Le script vous guidera étape par étape !

---

## 📝 **Méthode Manuelle (3 étapes)**

### 1️⃣ Obtenir votre clé API
- Allez sur : **https://platform.openai.com/api-keys**
- Cliquez sur **"Create new secret key"**
- Copiez la clé (commence par `sk-`)

### 2️⃣ Ajouter la clé dans .env
```bash
cd backend
nano .env  # ou votre éditeur préféré
```

Modifiez cette ligne :
```
OPENAI_API_KEY=sk-votre-vraie-cle-api-ici
```

### 3️⃣ Redémarrer le serveur
```bash
source venv/bin/activate
python manage.py runserver
```

---

## ✅ **Vérification**

```bash
cd backend
source venv/bin/activate
python -c "from decouple import config; print('✅ OK!' if config('OPENAI_API_KEY', default='') else '❌ Non configuré')"
```

---

## 📖 **Guide Complet**

Pour plus de détails, consultez : **`GUIDE_CONFIGURATION_API.md`**

---

## ⚠️ **Important**

- Ne partagez JAMAIS votre clé API
- Le fichier `.env` ne doit JAMAIS être commité dans Git
- Si votre clé est compromise, révoquez-la sur OpenAI
