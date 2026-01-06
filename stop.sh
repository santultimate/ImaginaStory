#!/bin/bash

# Script pour arrêter ImaginaStory

echo "🛑 Arrêt d'ImaginaStory..."

# Arrêter Django
if [ -f ".django_pid" ]; then
    PID=$(cat .django_pid)
    if ps -p $PID > /dev/null; then
        echo "Arrêt du serveur Django (PID: $PID)..."
        kill $PID
        rm .django_pid
    fi
fi

# Arrêter les processus Node
pkill -f "vite"
pkill -f "react-scripts"

echo "✅ Serveurs arrêtés"




