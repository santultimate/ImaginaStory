"""
Script pour créer les catégories par défaut
"""
import os
import sys
import django

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'imaginastory.settings')
django.setup()

from stories.models import Category

categories_data = [
    {
        'name': 'Respect',
        'name_fr': 'Respect',
        'name_en': 'Respect',
        'name_bm': 'Fanga',
        'description': 'Histoires sur le respect des autres et de soi-même',
        'icon': 'FaHandPeace',
    },
    {
        'name': 'Courage',
        'name_fr': 'Courage',
        'name_en': 'Courage',
        'name_bm': 'Kolon',
        'description': 'Histoires sur le courage et la bravoure',
        'icon': 'FaShieldAlt',
    },
    {
        'name': 'Amitié',
        'name_fr': 'Amitié',
        'name_en': 'Friendship',
        'name_bm': 'Teriya',
        'description': 'Histoires sur l\'amitié et l\'entraide',
        'icon': 'FaUsers',
    },
    {
        'name': 'Générosité',
        'name_fr': 'Générosité',
        'name_en': 'Generosity',
        'name_bm': 'Donya',
        'description': 'Histoires sur la générosité et le partage',
        'icon': 'FaHeart',
    },
    {
        'name': 'Persévérance',
        'name_fr': 'Persévérance',
        'name_en': 'Perseverance',
        'name_bm': 'Kelenya',
        'description': 'Histoires sur la persévérance et la détermination',
        'icon': 'FaTrophy',
    },
]

def create_categories():
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults=cat_data
        )
        if created:
            print(f"✓ Catégorie créée: {category.name}")
        else:
            print(f"- Catégorie existe déjà: {category.name}")

if __name__ == '__main__':
    create_categories()
    print("\nCatégories créées avec succès!")

