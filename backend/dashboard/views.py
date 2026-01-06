from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from accounts.models import User
from stories.models import Story, Category
from donations.models import Donation


@api_view(['GET'])
@permission_classes([IsAdminUser])
def kpi_overview(request):
    """Vue d'ensemble des KPI"""
    
    # KPI Utilisateurs
    total_users = User.objects.count()
    active_users_30d = User.objects.filter(
        last_login__gte=timezone.now() - timedelta(days=30)
    ).count()
    new_users_30d = User.objects.filter(
        created_at__gte=timezone.now() - timedelta(days=30)
    ).count()
    
    # KPI Histoires
    total_stories = Story.objects.count()
    stories_30d = Story.objects.filter(
        created_at__gte=timezone.now() - timedelta(days=30)
    ).count()
    total_views = Story.objects.aggregate(total=Sum('views_count'))['total'] or 0
    total_likes = Story.objects.aggregate(total=Sum('likes_count'))['total'] or 0
    
    # Histoires les plus générées (par catégorie)
    top_categories = Category.objects.annotate(
        story_count=Count('story')
    ).order_by('-story_count')[:5]
    
    # Langues les plus utilisées
    language_stats = Story.objects.values('language').annotate(
        count=Count('id')
    ).order_by('-count')
    
    # KPI Dons
    total_donations = Donation.objects.filter(status='completed').count()
    total_donation_amount = Donation.objects.filter(
        status='completed'
    ).aggregate(total=Sum('amount'))['total'] or 0
    donations_30d = Donation.objects.filter(
        status='completed',
        created_at__gte=timezone.now() - timedelta(days=30)
    ).count()
    
    # Histoires les plus populaires
    top_stories = Story.objects.order_by('-views_count', '-likes_count')[:10]
    
    return Response({
        'users': {
            'total': total_users,
            'active_30d': active_users_30d,
            'new_30d': new_users_30d,
        },
        'stories': {
            'total': total_stories,
            'created_30d': stories_30d,
            'total_views': total_views,
            'total_likes': total_likes,
        },
        'top_categories': [
            {
                'id': cat.id,
                'name': cat.name,
                'count': cat.story_count
            }
            for cat in top_categories
        ],
        'language_stats': list(language_stats),
        'donations': {
            'total': total_donations,
            'total_amount': float(total_donation_amount),
            'completed_30d': donations_30d,
        },
        'top_stories': [
            {
                'id': story.id,
                'title': story.title,
                'views': story.views_count,
                'likes': story.likes_count,
                'language': story.language,
            }
            for story in top_stories
        ],
    })


@api_view(['GET'])
@permission_classes([IsAdminUser])
def user_analytics(request):
    """Analyses détaillées des utilisateurs"""
    
    # Répartition par rôle
    role_distribution = User.objects.values('role').annotate(
        count=Count('id')
    )
    
    # Répartition par langue préférée
    language_distribution = User.objects.values('preferred_language').annotate(
        count=Count('id')
    )
    
    # Utilisateurs les plus actifs (par nombre d'histoires créées)
    most_active_users = User.objects.annotate(
        story_count=Count('stories')
    ).order_by('-story_count')[:10]
    
    return Response({
        'role_distribution': list(role_distribution),
        'language_distribution': list(language_distribution),
        'most_active_users': [
            {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'story_count': user.story_count,
            }
            for user in most_active_users
        ],
    })


@api_view(['GET'])
@permission_classes([IsAdminUser])
def story_analytics(request):
    """Analyses détaillées des histoires"""
    
    # Répartition par type
    type_distribution = Story.objects.values('story_type').annotate(
        count=Count('id')
    )
    
    # Répartition par langue
    language_distribution = Story.objects.values('language').annotate(
        count=Count('id')
    )
    
    # Histoires publiques vs privées
    visibility_stats = Story.objects.values('is_public').annotate(
        count=Count('id')
    )
    
    # Histoires avec audio
    stories_with_audio = Story.objects.exclude(audio_file='').count()
    
    return Response({
        'type_distribution': list(type_distribution),
        'language_distribution': list(language_distribution),
        'visibility_stats': list(visibility_stats),
        'stories_with_audio': stories_with_audio,
    })




