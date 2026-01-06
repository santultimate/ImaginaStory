from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
def api_root(request):
    """
    Point d'entrée de l'API ImaginaStory
    """
    return Response({
        'name': 'ImaginaStory API',
        'version': '1.0',
        'description': 'API pour la génération d\'histoires et comptines éducatives pour enfants',
        'endpoints': {
            'auth': {
                'register': '/api/auth/register/',
                'login': '/api/auth/login/',
                'profile': '/api/auth/profile/',
                'update_profile': '/api/auth/profile/update/',
            },
            'stories': {
                'list': '/api/stories/',
                'create': '/api/stories/',
                'detail': '/api/stories/{id}/',
                'categories': '/api/stories/categories/',
                'my_stories': '/api/stories/my_stories/',
                'like': '/api/stories/{id}/like/',
                'generate_audio': '/api/stories/{id}/generate_audio/',
                'generate_animation': '/api/stories/{id}/generate_animation/',
            },
            'donations': {
                'list': '/api/donations/',
                'create': '/api/donations/',
                'stats': '/api/donations/stats/',
            },
            'dashboard': {
                'kpi': '/api/dashboard/kpi/',
                'users': '/api/dashboard/users/',
                'stories': '/api/dashboard/stories/',
            },
        },
        'documentation': 'Consultez le README.md pour plus d\'informations',
    }, status=status.HTTP_200_OK)


