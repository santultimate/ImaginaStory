# 🚀 Lancer le Site ImaginaStory

## Démarrage Rapide (Sans Docker)

### Étape 1 : Backend Django

Ouvrez un terminal et exécutez :

```bash
cd backend

# Créer l'environnement virtuel Python (si pas déjà fait)
python3 -m venv venv

# Activer l'environnement virtuel
source venv/bin/activate  # Sur macOS/Linux
# OU sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations (utilise SQLite par défaut)
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser
# Suivez les instructions (ex: admin / admin123)

# Créer les catégories par défaut
python scripts/create_categories.py

# Lancer le serveur Django
python manage.py runserver
```

✅ Le backend sera accessible sur **http://localhost:8000**

### Étape 2 : Frontend React

Ouvrez un **nouveau terminal** et exécutez :

```bash
cd frontend

# Installer les dépendances Node.js (si pas déjà fait)
npm install

# Lancer le serveur de développement
npm run dev
```

✅ Le frontend sera accessible sur **http://localhost:3000**

## 🎯 Accès au Site

Une fois les deux serveurs lancés :

- **Site Web** : http://localhost:3000
- **API Backend** : http://localhost:8000/api
- **Admin Django** : http://localhost:8000/admin
  - Utilisateur : celui que vous avez créé (ex: `admin`)
  - Mot de passe : celui que vous avez défini

## 📝 Première Utilisation

1. **Créer un compte** : Allez sur http://localhost:3000/register
2. **Générer une histoire** : Cliquez sur "Générer une histoire"
3. **Voir la bibliothèque** : Consultez vos histoires créées

## ⚙️ Configuration Optionnelle

### Pour utiliser PostgreSQL (au lieu de SQLite)

Dans `backend/.env`, ajoutez :
```env
USE_POSTGRES=True
DB_NAME=imaginastory
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

Puis démarrez PostgreSQL avec Docker :
```bash
docker-compose up -d db
```

### Pour activer la génération IA

Dans `backend/.env`, ajoutez votre clé OpenAI :
```env
OPENAI_API_KEY=votre-clé-openai
```

## 🛑 Arrêter les Serveurs

Dans chaque terminal, appuyez sur **Ctrl+C**

## ✅ Vérification

Si tout fonctionne, vous devriez voir :
- ✅ La page d'accueil avec "Bienvenue sur ImaginaStory"
- ✅ Le menu de navigation fonctionnel
- ✅ Possibilité de créer un compte et se connecter

## 🐛 Problèmes Courants

### Port déjà utilisé
- Django : Changez le port `python manage.py runserver 8001`
- React : Vite changera automatiquement le port

### Erreur de module Python
```bash
pip install -r requirements.txt
```

### Erreur de dépendances Node
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

Bon développement ! 🎉




