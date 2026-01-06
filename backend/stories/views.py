from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, F
from django.db import transaction
from django.conf import settings
from .models import Category, Story, StoryLike
from .serializers import CategorySerializer, StorySerializer, StoryCreateSerializer
from .services import generate_story_with_ai, generate_illustration_with_ai, generate_audio, generate_animation_with_sora
import logging

logger = logging.getLogger(__name__)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour les catégories"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class StoryViewSet(viewsets.ModelViewSet):
    """ViewSet pour les histoires"""
    queryset = Story.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['language', 'story_type', 'category', 'is_public']
    search_fields = ['title', 'content', 'theme', 'characters']
    ordering_fields = ['created_at', 'views_count', 'likes_count']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'create':
            return StoryCreateSerializer
        return StorySerializer
    
    def get_queryset(self):
        queryset = Story.objects.select_related('author', 'category').prefetch_related('likes')
        user = self.request.user
        
        # Si l'utilisateur n'est pas authentifié, seulement les histoires publiques
        if not user.is_authenticated:
            queryset = queryset.filter(is_public=True)
        # Si l'utilisateur est authentifié, ses histoires + les publiques
        elif not user.is_staff:
            queryset = queryset.filter(Q(author=user) | Q(is_public=True))
        
        return queryset
    
    throttle_classes = [UserRateThrottle]
    throttle_scope = 'story_generation'  # Utilise le rate limit spécial pour génération
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        """Création d'une histoire avec génération IA - Override pour meilleure gestion d'erreur"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        
        # Génération de l'histoire avec IA
        try:
            story_data = generate_story_with_ai(
                theme=serializer.validated_data.get('theme', ''),
                characters=serializer.validated_data.get('characters', ''),
                moral=serializer.validated_data.get('moral', ''),
                language=serializer.validated_data.get('language', 'fr'),
                story_type=serializer.validated_data.get('story_type', 'story'),
                age_range=serializer.validated_data.get('age_range', '')
            )
            
            # Création de l'histoire
            story = serializer.save(
                author=user,
                title=story_data['title'],
                content=story_data['content']
            )
            
            # Génération de l'illustration
            try:
                illustration = generate_illustration_with_ai(story.title, story.content)
                story.illustration = illustration
                story.save(update_fields=['illustration'])
            except Exception as e:
                logger.error(f"Erreur génération illustration: {str(e)}", exc_info=True)
                # On continue même si l'illustration échoue
            
            # Génération de l'audio (gratuit pour bambara, premium pour autres langues)
            language = serializer.validated_data.get('language', 'fr')
            if language == 'bm':  # Gratuit pour bambara
                try:
                    audio = generate_audio(story.content, language, story.title)
                    story.audio_file = audio
                    story.save(update_fields=['audio_file'])
                except Exception as e:
                    logger.error(f"Erreur génération audio: {str(e)}", exc_info=True)
                    # On continue même si l'audio échoue
            
            # Sauvegarder une dernière fois pour s'assurer que tout est à jour
            story.save()
            
            headers = self.get_success_headers(serializer.data)
            response_serializer = StorySerializer(story)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED, headers=headers)
            
        except ValueError as e:
            # Erreur de configuration (clé API manquante, etc.)
            logger.error(f"Erreur de configuration lors de la génération: {str(e)}", exc_info=True)
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            # Erreur générique
            error_message = str(e)
            logger.error(f"Erreur génération histoire: {error_message}", exc_info=True)
            
            # En production, ne pas exposer les détails de l'erreur
            if settings.DEBUG:
                # En développement, messages détaillés pour le debugging
                if "OPENAI_API_KEY" in error_message or "clé API" in error_message.lower():
                    user_message = "La clé API OpenAI n'est pas configurée. Veuillez contacter l'administrateur."
                elif "authentication" in error_message.lower() or "401" in error_message or "403" in error_message:
                    user_message = "Erreur d'authentification avec l'API OpenAI. Vérifiez la configuration."
                elif "rate limit" in error_message.lower() or "quota" in error_message.lower():
                    user_message = "Limite de requêtes atteinte. Veuillez réessayer plus tard."
                else:
                    user_message = f"Erreur lors de la génération de l'histoire: {error_message}"
            else:
                # En production, message générique seulement
                user_message = "Une erreur est survenue lors de la génération de l'histoire. Veuillez réessayer plus tard."
            
            return Response(
                {'error': user_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        """Ajouter ou retirer un like"""
        story = self.get_object()
        
        # Utiliser une transaction pour éviter les race conditions
        with transaction.atomic():
            like, created = StoryLike.objects.get_or_create(
                story=story,
                user=request.user
            )
            
            if not created:
                like.delete()
                # Utiliser F() pour une mise à jour atomique
                Story.objects.filter(id=story.id).update(
                    likes_count=F('likes_count') - 1
                )
                message = 'Like retiré'
            else:
                # Utiliser F() pour une mise à jour atomique
                Story.objects.filter(id=story.id).update(
                    likes_count=F('likes_count') + 1
                )
                message = 'Like ajouté'
            
            # Rafraîchir l'objet pour obtenir la valeur mise à jour
            story.refresh_from_db()
        
        return Response({'message': message, 'likes_count': story.likes_count})
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def generate_audio(self, request, pk=None):
        """Générer l'audio pour une histoire (premium)"""
        story = self.get_object()
        
        # Vérifier si l'utilisateur est le propriétaire ou a accès premium
        if story.author != request.user:
            return Response(
                {'error': 'Vous ne pouvez générer l\'audio que pour vos propres histoires.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            audio = generate_audio(story.content, story.language, story.title)
            story.audio_file = audio
            story.save()
            return Response({'message': 'Audio généré avec succès'})
        except Exception as e:
            return Response(
                {'error': f'Erreur lors de la génération de l\'audio: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def generate_animation(self, request, pk=None):
        """Générer une animation vidéo pour une histoire avec Sora"""
        story = self.get_object()
        
        # Vérifier si l'utilisateur est le propriétaire
        if story.author != request.user:
            return Response(
                {'error': 'Vous ne pouvez générer l\'animation que pour vos propres histoires.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        duration = request.data.get('duration', 10)  # Durée par défaut: 10 secondes
        
        try:
            video = generate_animation_with_sora(story.title, story.content, duration)
            story.video_file = video
            story.save()
            serializer = self.get_serializer(story)
            return Response({
                'message': 'Animation générée avec succès',
                'story': serializer.data
            })
        except NotImplementedError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_501_NOT_IMPLEMENTED
            )
        except Exception as e:
            logger.error(f"Erreur génération animation: {str(e)}")
            return Response(
                {'error': f'Erreur lors de la génération de l\'animation: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'])
    def increment_views(self, request, pk=None):
        """Incrémenter le compteur de vues"""
        story = self.get_object()
        # Utiliser F() pour une mise à jour atomique et éviter les race conditions
        Story.objects.filter(id=story.id).update(views_count=F('views_count') + 1)
        story.refresh_from_db()
        return Response({'views_count': story.views_count})
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_stories(self, request):
        """Récupérer les histoires de l'utilisateur connecté"""
        stories = self.get_queryset().filter(author=request.user)
        serializer = self.get_serializer(stories, many=True)
        return Response(serializer.data)

