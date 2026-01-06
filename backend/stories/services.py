"""
Services pour la génération d'histoires avec IA
"""
from openai import OpenAI
from django.conf import settings
from PIL import Image
import io
import requests
from gtts import gTTS
import os
import logging
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
    retry_if_not_exception_type,
    retry_if_exception
)

logger = logging.getLogger(__name__)


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((
        requests.exceptions.RequestException,
        requests.exceptions.Timeout,
        requests.exceptions.ConnectionError
    )) & retry_if_not_exception_type((ValueError, TypeError)),
    reraise=True
)
def _call_openai_chat(client, messages, max_tokens=1500, temperature=0.8):
    """
    Appel OpenAI avec retry automatique
    """
    return client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
        timeout=60.0  # Timeout de 60 secondes
    )


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((
        requests.exceptions.RequestException,
        requests.exceptions.Timeout,
        requests.exceptions.ConnectionError
    )) & retry_if_not_exception_type((ValueError, TypeError)),
    reraise=True
)
def _call_openai_images(client, prompt, n=1, size="1024x1024"):
    """
    Appel OpenAI DALL-E avec retry automatique
    """
    return client.images.generate(
        prompt=prompt,
        n=n,
        size=size,
        timeout=60.0  # Timeout de 60 secondes
    )


def generate_story_with_ai(theme, characters, moral, language, story_type, age_range):
    """
    Génère une histoire ou comptine avec OpenAI
    """
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY n'est pas configurée")
    
    client = OpenAI(api_key=settings.OPENAI_API_KEY, timeout=60.0)
    
    # Construction du prompt
    language_names = {
        'fr': 'français',
        'en': 'English',
        'bm': 'Bambara'
    }
    
    story_type_names = {
        'story': 'histoire',
        'rhyme': 'comptine'
    }
    
    # Sanitization et validation des entrées pour éviter l'injection dans les prompts
    theme_safe = str(theme or 'général')[:200].strip()
    characters_safe = str(characters or 'à définir')[:200].strip()
    moral_safe = str(moral or 'éducation positive')[:200].strip()
    age_range_safe = str(age_range or '3-8 ans')[:20].strip()
    
    prompt = f"""Écris une {story_type_names.get(story_type, 'histoire')} pour enfants en {language_names.get(language, 'français')}.
    
Thème: {theme_safe}
Personnages: {characters_safe}
Morale/Message: {moral_safe}
Tranche d'âge: {age_range_safe}

L'histoire doit être:
- Adaptée à l'âge spécifié
- Éducative et positive
- Engageante et captivante
- D'une longueur appropriée (environ 500-800 mots pour une histoire, 100-200 mots pour une comptine)

Format de réponse:
TITRE: [titre de l'histoire]
CONTENU: [contenu complet de l'histoire]
"""
    
    try:
        response = _call_openai_chat(
            client,
            [
                {"role": "system", "content": "Tu es un écrivain spécialisé dans les histoires pour enfants. Tu écris des histoires éducatives, positives et adaptées à chaque tranche d'âge."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1500,
            temperature=0.8
        )
        
        content = response.choices[0].message.content
        
        # Extraction du titre et du contenu
        lines = content.split('\n')
        title = ""
        story_content = ""
        in_content = False
        
        for line in lines:
            if line.startswith('TITRE:'):
                title = line.replace('TITRE:', '').strip()
            elif line.startswith('CONTENU:'):
                in_content = True
                story_content = line.replace('CONTENU:', '').strip()
            elif in_content:
                story_content += '\n' + line
        
        if not title:
            title = theme_safe or "Histoire magique"
        
        return {
            'title': title,
            'content': story_content or content
        }
    except Exception as e:
        logger.error(f"Erreur lors de la génération de l'histoire: {str(e)}", exc_info=True)
        
        # Vérifier si c'est un problème de clé API
        if "OPENAI_API_KEY" in str(e) or not settings.OPENAI_API_KEY:
            raise ValueError(
                "La clé API OpenAI n'est pas configurée. "
                "Veuillez configurer OPENAI_API_KEY dans votre fichier .env"
            )
        
        # Vérifier si c'est un problème d'authentification
        if "authentication" in str(e).lower() or "401" in str(e) or "403" in str(e):
            raise ValueError(
                "Erreur d'authentification avec l'API OpenAI. "
                "Vérifiez que votre clé API est valide."
            )
        
        # Erreur générique avec message détaillé
        raise Exception(f"Erreur lors de la génération de l'histoire: {str(e)}")


def generate_illustration_with_ai(story_title, story_content):
    """
    Génère une illustration pour l'histoire avec DALL-E
    """
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY n'est pas configurée")
    
    client = OpenAI(api_key=settings.OPENAI_API_KEY, timeout=60.0)
    
    # Sanitization du titre pour éviter l'injection dans les prompts
    title_safe = str(story_title)[:200].strip().replace("'", "").replace('"', '')
    
    # Création du prompt pour l'image
    prompt = f"Une illustration colorée et joyeuse pour une histoire pour enfants intitulée '{title_safe}'. Style enfantin, doux et éducatif."
    
    try:
        response = _call_openai_images(client, prompt, n=1, size="1024x1024")
        
        image_url = response.data[0].url
        
        # Téléchargement de l'image avec retry
        @retry(
            stop=stop_after_attempt(3),
            wait=wait_exponential(multiplier=1, min=1, max=5),
            retry=retry_if_exception_type((
                requests.exceptions.RequestException,
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError
            )),
            reraise=True
        )
        def download_image(url):
            img_response = requests.get(url, timeout=30)
            img_response.raise_for_status()
            return img_response.content
        
        img_content = download_image(image_url)
        img = Image.open(io.BytesIO(img_content))
        
        # Conversion en format Django File
        img_io = io.BytesIO()
        img.save(img_io, format='PNG')
        img_file = ContentFile(img_io.getvalue(), name=f"{story_title.replace(' ', '_')}_illustration.png")
        
        return img_file
    except Exception as e:
        logger.error(f"Erreur lors de la génération de l'illustration: {str(e)}", exc_info=True)
        raise Exception(f"Erreur lors de la génération de l'illustration: {str(e)}")


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((
        requests.exceptions.RequestException,
        requests.exceptions.Timeout,
        requests.exceptions.ConnectionError
    )) & retry_if_not_exception_type((ValueError, TypeError)),
    reraise=True
)
def generate_audio(story_content, language, story_title):
    """
    Génère un fichier audio à partir du contenu de l'histoire
    """
    try:
        # Mapping des langues pour gTTS
        lang_map = {
            'fr': 'fr',
            'en': 'en',
            'bm': 'fr'  # gTTS ne supporte pas le bambara, on utilise le français par défaut
        }
        
        tts = gTTS(text=story_content, lang=lang_map.get(language, 'fr'), slow=False)
        
        # Création du fichier audio en mémoire
        audio_io = io.BytesIO()
        tts.write_to_fp(audio_io)
        audio_io.seek(0)
        
        audio_file = ContentFile(audio_io.getvalue(), name=f"{story_title.replace(' ', '_')}_audio.mp3")
        
        return audio_file
    except Exception as e:
        logger.error(f"Erreur lors de la génération de l'audio: {str(e)}", exc_info=True)
        raise Exception(f"Erreur lors de la génération de l'audio: {str(e)}")


def generate_animation_with_sora(story_title, story_content, duration_seconds=10):
    """
    Génère une animation vidéo pour l'histoire avec Sora (OpenAI)
    
    Note: Sora est encore en accès limité. Cette fonction sera fonctionnelle
    quand Sora sera disponible publiquement via l'API OpenAI.
    """
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY n'est pas configurée")
    
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    
    # Création du prompt pour l'animation vidéo
    # Sora génère des vidéos à partir de descriptions textuelles
    prompt = f"""Une animation colorée et joyeuse pour une histoire pour enfants intitulée '{story_title}'.
    
Style: Animation douce et éducative, adaptée aux enfants
Scène: Représente les moments clés de l'histoire de manière visuelle et engageante
Ambiance: Lumineuse, positive, magique
Durée: {duration_seconds} secondes environ
"""
    
    try:
        # Note: L'API Sora n'est pas encore publique, cette structure est préparatoire
        # Quand Sora sera disponible, l'appel devrait ressembler à:
        # response = client.videos.generate(
        #     model="sora",
        #     prompt=prompt,
        #     duration=duration_seconds,
        #     resolution="1920x1080"  # ou autre résolution supportée
        # )
        
        # Pour l'instant, on simule la structure
        # TODO: Remplacer par l'appel réel quand Sora sera disponible
        # video_url = response.data[0].url
        
        # Simulation pour le développement
        # En production, décommenter et utiliser l'API réelle:
        """
        response = client.videos.generate(
            model="sora",
            prompt=prompt,
            duration=duration_seconds,
        )
        
        video_url = response.data[0].url
        
        # Téléchargement de la vidéo
        video_response = requests.get(video_url, stream=True)
        video_data = io.BytesIO()
        
        for chunk in video_response.iter_content(chunk_size=8192):
            video_data.write(chunk)
        
        video_data.seek(0)
        video_file = ContentFile(
            video_data.getvalue(),
            name=f"{story_title.replace(' ', '_')}_animation.mp4"
        )
        
        return video_file
        """
        
        # Pour l'instant, on lève une exception indiquant que Sora n'est pas encore disponible
        raise NotImplementedError(
            "Sora n'est pas encore disponible publiquement via l'API OpenAI. "
            "Cette fonctionnalité sera activée dès que Sora sera accessible."
        )
        
    except NotImplementedError:
        raise
    except Exception as e:
        raise Exception(f"Erreur lors de la génération de l'animation: {str(e)}")

