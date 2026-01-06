# 🔑 Guide de Configuration de la Clé API OpenAI

Ce guide vous explique étape par étape comment configurer votre clé API OpenAI pour ImaginaStory.

---

## 📋 **PRÉREQUIS**

- Un compte OpenAI (gratuit ou payant)
- Accès au fichier `.env` du backend
- Un éditeur de texte

---

## 🚀 **ÉTAPE 1 : Créer un compte OpenAI**

### 1.1 Aller sur le site OpenAI
1. Ouvrez votre navigateur
2. Allez sur : **https://platform.openai.com/**
3. Cliquez sur **"Sign up"** (S'inscrire) ou **"Log in"** (Se connecter)

### 1.2 Créer votre compte
- Si vous n'avez pas de compte :
  - Cliquez sur **"Sign up"**
  - Entrez votre email
  - Créez un mot de passe
  - Confirmez votre email
- Si vous avez déjà un compte :
  - Cliquez sur **"Log in"**
  - Entrez vos identifiants

---

## 🔑 **ÉTAPE 2 : Obtenir votre clé API**

### 2.1 Accéder à la section API Keys
1. Une fois connecté, cliquez sur votre **profil** (en haut à droite)
2. Cliquez sur **"View API keys"** ou **"API keys"**
   - Ou allez directement sur : **https://platform.openai.com/api-keys**

### 2.2 Créer une nouvelle clé API
1. Cliquez sur le bouton **"+ Create new secret key"** ou **"Create new secret key"**
2. Donnez un nom à votre clé (ex: "ImaginaStory Dev")
3. Cliquez sur **"Create secret key"**
4. ⚠️ **IMPORTANT** : Copiez immédiatement la clé qui s'affiche
   - La clé commence par `sk-`
   - Vous ne pourrez plus la voir après avoir fermé la fenêtre
   - Exemple : `sk-proj-abc123def456ghi789jkl012mno345pqr678stu901vwx234yz`

### 2.3 Sauvegarder votre clé
- Collez la clé dans un fichier texte temporaire
- Ou gardez la fenêtre ouverte jusqu'à la configuration

---

## ⚙️ **ÉTAPE 3 : Configurer la clé dans le projet**

### 3.1 Localiser le fichier .env
1. Ouvrez votre terminal
2. Naviguez vers le dossier backend :
   ```bash
   cd /Users/yac_santara/Documents/mes_applications_flutter/imaginastory/backend
   ```

### 3.2 Ouvrir le fichier .env
1. Vérifiez que le fichier `.env` existe :
   ```bash
   ls -la .env
   ```
   - Si le fichier n'existe pas, créez-le :
     ```bash
     cp .env.example .env
     ```

2. Ouvrez le fichier `.env` avec votre éditeur préféré :
   ```bash
   # Avec nano (éditeur simple)
   nano .env
   
   # Ou avec vim
   vim .env
   
   # Ou avec VS Code
   code .env
   ```

### 3.3 Ajouter votre clé API
1. Dans le fichier `.env`, trouvez la ligne :
   ```
   OPENAI_API_KEY=your-openai-api-key-here
   ```

2. Remplacez `your-openai-api-key-here` par votre vraie clé API :
   ```
   OPENAI_API_KEY=sk-proj-abc123def456ghi789jkl012mno345pqr678stu901vwx234yz
   ```
   ⚠️ **ATTENTION** : 
   - Ne mettez PAS d'espaces autour du `=`
   - Ne mettez PAS de guillemets autour de la clé
   - La clé doit être sur une seule ligne

3. Sauvegardez le fichier :
   - **Nano** : `Ctrl + O` puis `Enter`, puis `Ctrl + X`
   - **Vim** : `:wq` puis `Enter`
   - **VS Code** : `Cmd + S` (Mac) ou `Ctrl + S` (Windows/Linux)

---

## ✅ **ÉTAPE 4 : Vérifier la configuration**

### 4.1 Vérifier que la clé est bien configurée
1. Dans le terminal, activez l'environnement virtuel :
   ```bash
   source venv/bin/activate
   ```

2. Testez la configuration :
   ```bash
   python -c "from decouple import config; key = config('OPENAI_API_KEY', default=''); print('✅ Clé configurée!' if key and key != 'your-openai-api-key-here' else '❌ Clé non configurée')"
   ```

### 4.2 Tester la connexion à l'API (optionnel)
1. Créez un fichier de test temporaire :
   ```bash
   python -c "
   from openai import OpenAI
   from decouple import config
   import os
   
   api_key = config('OPENAI_API_KEY', default='')
   if not api_key or api_key == 'your-openai-api-key-here':
       print('❌ Clé API non configurée')
   else:
       try:
           client = OpenAI(api_key=api_key)
           print('✅ Clé API valide et client OpenAI créé avec succès!')
       except Exception as e:
           print(f'❌ Erreur: {e}')
   "
   ```

---

## 🔄 **ÉTAPE 5 : Redémarrer le serveur Django**

### 5.1 Arrêter le serveur (s'il est en cours d'exécution)
1. Dans le terminal où le serveur Django tourne, appuyez sur :
   ```
   Ctrl + C
   ```

### 5.2 Redémarrer le serveur
1. Assurez-vous d'être dans le dossier backend :
   ```bash
   cd /Users/yac_santara/Documents/mes_applications_flutter/imaginastory/backend
   ```

2. Activez l'environnement virtuel :
   ```bash
   source venv/bin/activate
   ```

3. Démarrez le serveur :
   ```bash
   python manage.py runserver
   ```

4. Vous devriez voir :
   ```
   Starting development server at http://127.0.0.1:8000/
   ```

---

## 🧪 **ÉTAPE 6 : Tester la génération d'histoire**

### 6.1 Accéder à l'application
1. Ouvrez votre navigateur
2. Allez sur : **http://localhost:3001** (ou le port de votre frontend)

### 6.2 Se connecter
1. Cliquez sur **"Connexion"** ou **"Login"**
2. Entrez vos identifiants
3. Si vous n'avez pas de compte, créez-en un

### 6.3 Générer une histoire
1. Cliquez sur **"Générateur d'Histoires"** dans le menu
2. Remplissez le formulaire :
   - **Thème** : Ex: "Aventure dans la forêt"
   - **Personnages** : Ex: "Un petit lapin courageux"
   - **Langue** : Français
   - **Type** : Histoire
3. Cliquez sur **"Générer l'histoire"**
4. Attendez quelques secondes (génération IA)
5. Si tout fonctionne, vous devriez voir votre histoire générée ! 🎉

---

## ⚠️ **PROBLÈMES COURANTS ET SOLUTIONS**

### Problème 1 : "OPENAI_API_KEY n'est pas configurée"
**Solution** :
- Vérifiez que le fichier `.env` existe dans le dossier `backend/`
- Vérifiez que la ligne `OPENAI_API_KEY=...` est présente
- Vérifiez qu'il n'y a pas d'espaces autour du `=`
- Redémarrez le serveur Django

### Problème 2 : "Erreur d'authentification avec l'API OpenAI"
**Solution** :
- Vérifiez que votre clé API est correcte (commence par `sk-`)
- Vérifiez que votre compte OpenAI a des crédits disponibles
- Vérifiez que la clé n'a pas été révoquée sur le site OpenAI

### Problème 3 : "Rate limit exceeded"
**Solution** :
- Vous avez atteint la limite de requêtes
- Attendez quelques minutes avant de réessayer
- Vérifiez votre plan OpenAI (gratuit = limites plus strictes)

### Problème 4 : Le fichier .env n'existe pas
**Solution** :
```bash
cd backend
cp .env.example .env
# Puis éditez .env et ajoutez votre clé API
```

---

## 💰 **INFORMATIONS SUR LES COÛTS**

### Compte Gratuit OpenAI
- Crédits limités pour tester
- Parfait pour le développement
- Limites de requêtes par minute

### Compte Payant OpenAI
- Pay-as-you-go (payez ce que vous utilisez)
- Plus de crédits disponibles
- Meilleur pour la production
- Consultez les tarifs sur : https://openai.com/pricing

### Estimation des coûts
- Génération d'histoire (GPT-4) : ~$0.03-0.06 par histoire
- Génération d'illustration (DALL-E) : ~$0.02-0.04 par image
- **Total par histoire complète** : ~$0.05-0.10

---

## 🔒 **SÉCURITÉ**

### ⚠️ **IMPORTANT : Ne jamais partager votre clé API**
- Ne commitez JAMAIS le fichier `.env` dans Git
- Ne partagez JAMAIS votre clé API publiquement
- Si votre clé est compromise, révoquez-la immédiatement sur OpenAI

### Vérifier que .env est dans .gitignore
1. Vérifiez le fichier `.gitignore` :
   ```bash
   cat .gitignore | grep .env
   ```
2. Si `.env` n'est pas listé, ajoutez-le :
   ```
   .env
   ```

---

## 📝 **RÉCAPITULATIF RAPIDE**

```bash
# 1. Aller dans le dossier backend
cd backend

# 2. Ouvrir le fichier .env
nano .env  # ou votre éditeur préféré

# 3. Modifier la ligne OPENAI_API_KEY
OPENAI_API_KEY=sk-votre-vraie-cle-api-ici

# 4. Sauvegarder et quitter

# 5. Redémarrer le serveur Django
source venv/bin/activate
python manage.py runserver
```

---

## ✅ **CHECKLIST DE CONFIGURATION**

- [ ] Compte OpenAI créé
- [ ] Clé API générée sur platform.openai.com
- [ ] Clé API copiée et sauvegardée
- [ ] Fichier `.env` créé dans `backend/`
- [ ] Clé API ajoutée dans `.env`
- [ ] Configuration vérifiée
- [ ] Serveur Django redémarré
- [ ] Test de génération d'histoire réussi

---

## 🆘 **BESOIN D'AIDE ?**

Si vous rencontrez des problèmes :
1. Vérifiez les logs du serveur Django
2. Vérifiez la console du navigateur (F12)
3. Consultez la documentation OpenAI : https://platform.openai.com/docs
4. Vérifiez que votre compte OpenAI a des crédits

---

**Bon développement ! 🚀**
