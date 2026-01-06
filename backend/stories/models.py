from django.db import models
from django.conf import settings


class Category(models.Model):
    """Catégories éducatives pour les histoires"""
    name = models.CharField(max_length=100)
    name_fr = models.CharField(max_length=100, blank=True)
    name_en = models.CharField(max_length=100, blank=True)
    name_bm = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)  # Nom de l'icône
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Story(models.Model):
    """Modèle pour les histoires générées"""
    LANGUAGE_CHOICES = [
        ('fr', 'Français'),
        ('en', 'English'),
        ('bm', 'Bambara'),
    ]
    
    STORY_TYPE_CHOICES = [
        ('story', 'Histoire'),
        ('rhyme', 'Comptine'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, default='fr')
    story_type = models.CharField(max_length=10, choices=STORY_TYPE_CHOICES, default='story')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='stories')
    
    # Paramètres de génération
    theme = models.CharField(max_length=200, blank=True)
    characters = models.CharField(max_length=200, blank=True)
    moral = models.CharField(max_length=200, blank=True)
    age_range = models.CharField(max_length=20, blank=True)  # ex: "3-5", "6-8"
    
    # Fichiers générés
    illustration = models.ImageField(upload_to='illustrations/', blank=True, null=True)
    audio_file = models.FileField(upload_to='audio/', blank=True, null=True)
    video_file = models.FileField(upload_to='videos/', blank=True, null=True)  # Animation Sora
    pdf_file = models.FileField(upload_to='pdfs/', blank=True, null=True)
    epub_file = models.FileField(upload_to='epubs/', blank=True, null=True)
    
    # Métadonnées
    is_public = models.BooleanField(default=False)
    views_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Histoire'
        verbose_name_plural = 'Histoires'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class StoryLike(models.Model):
    """Modèle pour les likes sur les histoires"""
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['story', 'user']
        verbose_name = 'Like'
        verbose_name_plural = 'Likes'
    
    def __str__(self):
        return f"{self.user.username} aime {self.story.title}"

