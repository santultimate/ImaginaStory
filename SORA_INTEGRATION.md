# Intégration Sora - Génération d'Animations

## 📹 Fonctionnalité

ImaginaStory intègre maintenant le support pour la génération d'animations vidéo avec **Sora** (OpenAI), permettant de créer des animations visuelles à partir des histoires générées.

## 🎯 Fonctionnalités

- ✅ Modèle Story mis à jour avec champ `video_file`
- ✅ Service de génération d'animation avec Sora
- ✅ API endpoint pour générer les animations
- ✅ Interface frontend pour afficher et générer les vidéos
- ✅ Contrôle d'accès (seul l'auteur peut générer l'animation)

## ⚠️ État Actuel

**Sora n'est pas encore disponible publiquement** via l'API OpenAI. La structure est en place et prête à être activée dès que Sora sera accessible.

### Code Prêt

Le code est préparé dans `backend/stories/services.py` :

```python
def generate_animation_with_sora(story_title, story_content, duration_seconds=10):
    """
    Génère une animation vidéo pour l'histoire avec Sora (OpenAI)
    """
    # Structure prête, à activer quand Sora sera disponible
```

### Activation Future

Quand Sora sera disponible, il suffira de :

1. **Décommenter le code** dans `generate_animation_with_sora()`
2. **Utiliser l'API réelle** :
   ```python
   response = client.videos.generate(
       model="sora",
       prompt=prompt,
       duration=duration_seconds,
   )
   ```

## 🚀 Utilisation

### Backend

L'endpoint est déjà disponible :
```
POST /api/stories/{id}/generate_animation/
```

Body:
```json
{
  "duration": 10  // Durée en secondes (optionnel, défaut: 10)
}
```

### Frontend

Sur la page de détail d'une histoire, les auteurs verront un bouton :
- **"Générer l'animation (Sora)"** si l'animation n'existe pas encore
- La vidéo s'affichera automatiquement une fois générée

## 📋 Structure Technique

### Modèle

```python
class Story(models.Model):
    # ...
    video_file = models.FileField(upload_to='videos/', blank=True, null=True)
```

### Serializer

Le `StorySerializer` inclut maintenant `video_url` qui retourne l'URL de la vidéo.

### Vue

Action `generate_animation` dans `StoryViewSet` :
- Vérifie que l'utilisateur est l'auteur
- Génère l'animation avec Sora
- Sauvegarde le fichier vidéo
- Retourne l'histoire mise à jour

## 🔮 Prochaines Étapes

1. **Attendre la disponibilité publique de Sora**
2. **Tester avec l'API réelle**
3. **Optimiser les prompts** pour de meilleures animations
4. **Ajouter des options** (résolution, style, etc.)
5. **Gérer les coûts** (Sora sera probablement payant)

## 💡 Notes

- Les animations seront stockées dans `media/videos/`
- Format de fichier : MP4 (par défaut)
- Durée recommandée : 10-30 secondes pour les histoires courtes
- Les animations peuvent être coûteuses en ressources, envisager un système de cache

## 📚 Ressources

- [Documentation OpenAI Sora](https://openai.com/sora) (quand disponible)
- [API OpenAI Python](https://github.com/openai/openai-python)




