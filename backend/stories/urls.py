from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, StoryViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'', StoryViewSet, basename='story')

urlpatterns = [
    path('', include(router.urls)),
]




