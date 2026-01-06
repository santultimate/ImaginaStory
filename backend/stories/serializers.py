from rest_framework import serializers
from .models import Category, Story, StoryLike
from accounts.serializers import UserSerializer


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'name_fr', 'name_en', 'name_bm', 'description', 'icon')


class StorySerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False,
        allow_null=True
    )
    is_liked = serializers.SerializerMethodField()
    illustration_url = serializers.SerializerMethodField()
    audio_url = serializers.SerializerMethodField()
    video_url = serializers.SerializerMethodField()
    pdf_url = serializers.SerializerMethodField()
    epub_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Story
        fields = (
            'id', 'title', 'content', 'language', 'story_type', 'category', 'category_id',
            'author', 'theme', 'characters', 'moral', 'age_range',
            'illustration', 'illustration_url', 'audio_file', 'audio_url',
            'video_file', 'video_url', 'pdf_file', 'pdf_url', 'epub_file', 'epub_url',
            'is_public', 'views_count', 'likes_count', 'is_liked',
            'created_at', 'updated_at'
        )
        read_only_fields = ('author', 'views_count', 'likes_count', 'created_at', 'updated_at')
    
    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return StoryLike.objects.filter(story=obj, user=request.user).exists()
        return False
    
    def get_illustration_url(self, obj):
        if obj.illustration:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.illustration.url)
            return obj.illustration.url
        return None
    
    def get_audio_url(self, obj):
        if obj.audio_file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.audio_file.url)
            return obj.audio_file.url
        return None
    
    def get_pdf_url(self, obj):
        if obj.pdf_file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.pdf_file.url)
            return obj.pdf_file.url
        return None
    
    def get_video_url(self, obj):
        if obj.video_file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.video_file.url)
            return obj.video_file.url
        return None
    
    def get_epub_url(self, obj):
        if obj.epub_file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.epub_file.url)
            return obj.epub_file.url
        return None


class StoryCreateSerializer(serializers.ModelSerializer):
    """Serializer pour la création d'une histoire avec génération IA"""
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        required=False,
        allow_null=True
    )
    
    theme = serializers.CharField(
        max_length=200,
        required=True,
        allow_blank=False,
        trim_whitespace=True,
        help_text="Thème de l'histoire (max 200 caractères)"
    )
    characters = serializers.CharField(
        max_length=200,
        required=True,
        allow_blank=False,
        trim_whitespace=True,
        help_text="Personnages de l'histoire (max 200 caractères)"
    )
    moral = serializers.CharField(
        max_length=200,
        required=False,
        allow_blank=True,
        trim_whitespace=True,
        help_text="Message/morale de l'histoire (max 200 caractères)"
    )
    age_range = serializers.CharField(
        max_length=20,
        required=False,
        allow_blank=True,
        trim_whitespace=True,
        help_text="Tranche d'âge (ex: 3-5, 6-8)"
    )
    
    class Meta:
        model = Story
        fields = (
            'language', 'story_type', 'category_id',
            'theme', 'characters', 'moral', 'age_range'
        )
        # Note: 'title' et 'content' sont générés par l'IA, pas fournis par l'utilisateur
    
    def validate_theme(self, value):
        """Valider et nettoyer le thème"""
        if not value or not value.strip():
            raise serializers.ValidationError("Le thème ne peut pas être vide.")
        # Limiter la longueur
        value = value.strip()[:200]
        # Vérifier qu'il n'y a pas de caractères dangereux (basique)
        if len(value) < 3:
            raise serializers.ValidationError("Le thème doit contenir au moins 3 caractères.")
        return value
    
    def validate_characters(self, value):
        """Valider et nettoyer les personnages"""
        if not value or not value.strip():
            raise serializers.ValidationError("Les personnages ne peuvent pas être vides.")
        # Limiter la longueur
        value = value.strip()[:200]
        # Vérifier qu'il n'y a pas de caractères dangereux (basique)
        if len(value) < 3:
            raise serializers.ValidationError("Les personnages doivent contenir au moins 3 caractères.")
        return value
    
    def validate_moral(self, value):
        """Valider et nettoyer la morale"""
        if value:
            value = value.strip()[:200]
        return value
    
    def validate_age_range(self, value):
        """Valider la tranche d'âge"""
        if value:
            value = value.strip()[:20]
            # Format attendu: "3-5" ou "6-8" etc.
            if value and not value.replace('-', '').replace(' ', '').isdigit():
                raise serializers.ValidationError("Format de tranche d'âge invalide. Utilisez le format: 3-5")
        return value

