"""
Script pour créer un superutilisateur automatiquement
"""
import os
import sys
import django

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'imaginastory.settings')
django.setup()

from accounts.models import User

def create_superuser():
    username = 'admin'
    email = 'admin@imaginastory.com'
    password = 'admin123'
    
    if User.objects.filter(username=username).exists():
        print(f"✓ Le superutilisateur '{username}' existe déjà")
        return
    
    User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )
    print(f"✓ Superutilisateur créé avec succès!")
    print(f"  Nom d'utilisateur: {username}")
    print(f"  Email: {email}")
    print(f"  Mot de passe: {password}")

if __name__ == '__main__':
    create_superuser()




