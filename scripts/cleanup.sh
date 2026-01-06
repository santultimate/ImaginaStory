#!/bin/bash

# Script de nettoyage pour ImaginaStory
# Supprime les fichiers temporaires de debug

echo "🧹 Nettoyage des fichiers temporaires..."

# Fichiers temporaires de debug dans frontend/src
cd "$(dirname "$0")/../frontend/src" || exit

# Supprimer les fichiers App.add-*.jsx
echo "Suppression des fichiers App.add-*.jsx..."
rm -f App.add-*.jsx

# Supprimer les fichiers App.progressive*.jsx
echo "Suppression des fichiers App.progressive*.jsx..."
rm -f App.progressive*.jsx

# Supprimer les fichiers App.test-*.jsx
echo "Suppression des fichiers App.test-*.jsx..."
rm -f App.test-*.jsx

# Supprimer les fichiers de backup
echo "Suppression des fichiers de backup..."
rm -f *.backup

# Supprimer App.test.jsx si c'est un fichier de test temporaire
if [ -f "App.test.jsx" ]; then
    echo "Suppression de App.test.jsx..."
    rm -f App.test.jsx
fi

echo "✅ Nettoyage terminé!"
