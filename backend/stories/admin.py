from django.contrib import admin
from .models import Category, Story, StoryLike


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'name_fr', 'name_en', 'name_bm', 'created_at')
    search_fields = ('name', 'name_fr', 'name_en', 'name_bm')


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'language', 'story_type', 'category', 'views_count', 'likes_count', 'created_at')
    list_filter = ('language', 'story_type', 'category', 'is_public', 'created_at')
    search_fields = ('title', 'content', 'theme', 'characters')
    readonly_fields = ('views_count', 'likes_count', 'created_at', 'updated_at')


@admin.register(StoryLike)
class StoryLikeAdmin(admin.ModelAdmin):
    list_display = ('story', 'user', 'created_at')
    list_filter = ('created_at',)




