#!/bin/bash

# Script interactif pour configurer la clé API OpenAI

echo "🔑 Configuration de la Clé API OpenAI pour ImaginaStory"
echo "=================================================="
echo ""

# Vérifier si on est dans le bon répertoire
if [ ! -d "backend" ]; then
    echo "❌ Erreur: Ce script doit être exécuté depuis la racine du projet"
    exit 1
fi

# Aller dans le dossier backend
cd backend || exit

# Vérifier si .env existe
if [ ! -f ".env" ]; then
    echo "📝 Le fichier .env n'existe pas. Création à partir de .env.example..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✅ Fichier .env créé"
    else
        echo "❌ Erreur: .env.example n'existe pas"
        exit 1
    fi
fi

echo ""
echo "📋 Instructions:"
echo "1. Allez sur https://platform.openai.com/api-keys"
echo "2. Créez une nouvelle clé API (ou utilisez une existante)"
echo "3. Copiez la clé (elle commence par 'sk-')"
echo ""
read -p "Appuyez sur Entrée quand vous avez votre clé API... "

echo ""
echo "🔑 Entrez votre clé API OpenAI:"
read -p "Clé API (sk-...): " api_key

# Vérifier que la clé n'est pas vide
if [ -z "$api_key" ]; then
    echo "❌ Erreur: La clé API ne peut pas être vide"
    exit 1
fi

# Vérifier que la clé commence par sk-
if [[ ! "$api_key" =~ ^sk- ]]; then
    echo "⚠️  Attention: La clé API devrait commencer par 'sk-'"
    read -p "Continuer quand même? (o/n): " confirm
    if [ "$confirm" != "o" ] && [ "$confirm" != "O" ]; then
        echo "❌ Configuration annulée"
        exit 1
    fi
fi

# Sauvegarder l'ancienne valeur si elle existe
if grep -q "OPENAI_API_KEY=" .env; then
    # Remplacer la ligne existante
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        sed -i '' "s|OPENAI_API_KEY=.*|OPENAI_API_KEY=$api_key|" .env
    else
        # Linux
        sed -i "s|OPENAI_API_KEY=.*|OPENAI_API_KEY=$api_key|" .env
    fi
    echo "✅ Clé API mise à jour dans .env"
else
    # Ajouter la ligne si elle n'existe pas
    echo "" >> .env
    echo "OPENAI_API_KEY=$api_key" >> .env
    echo "✅ Clé API ajoutée dans .env"
fi

echo ""
echo "🧪 Vérification de la configuration..."

# Vérifier que la clé est bien dans le fichier
if grep -q "OPENAI_API_KEY=$api_key" .env; then
    echo "✅ Clé API trouvée dans .env"
else
    echo "⚠️  Attention: La clé API n'a pas été trouvée dans .env"
    echo "Veuillez vérifier manuellement le fichier backend/.env"
fi

echo ""
echo "📝 Résumé:"
echo "   Fichier: backend/.env"
echo "   Clé API: ${api_key:0:20}... (masquée)"
echo ""
echo "✅ Configuration terminée!"
echo ""
echo "🔄 Prochaines étapes:"
echo "1. Redémarrez le serveur Django si il est en cours d'exécution"
echo "2. Testez la génération d'une histoire dans l'application"
echo ""
echo "💡 Pour tester la configuration:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python -c \"from decouple import config; print('✅ Clé configurée!' if config('OPENAI_API_KEY', default='') else '❌ Clé non configurée')\""
echo ""
