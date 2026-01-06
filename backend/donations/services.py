"""
Services pour les paiements
"""
import stripe
from django.conf import settings
import requests
import logging
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
    retry_if_not_exception_type
)

logger = logging.getLogger(__name__)


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=5),
    retry=retry_if_exception_type((stripe.error.APIConnectionError, stripe.error.APIError)),
    reraise=True
)
def create_stripe_payment_intent(amount, currency='xof'):
    """
    Crée un PaymentIntent Stripe pour les paiements par carte
    """
    if not settings.STRIPE_SECRET_KEY:
        raise ValueError("STRIPE_SECRET_KEY n'est pas configurée")
    
    stripe.api_key = settings.STRIPE_SECRET_KEY
    
    try:
        # Convertir le montant en centimes (Stripe utilise les plus petites unités)
        amount_in_cents = int(float(amount) * 100)
        
        intent = stripe.PaymentIntent.create(
            amount=amount_in_cents,
            currency=currency,
            payment_method_types=['card'],
            timeout=30  # Timeout de 30 secondes
        )
        
        return {
            'client_secret': intent.client_secret,
            'payment_intent_id': intent.id
        }
    except stripe.error.StripeError as e:
        logger.error(f"Erreur Stripe lors de la création du PaymentIntent: {str(e)}", exc_info=True)
        raise
    except Exception as e:
        logger.error(f"Erreur inattendue lors de la création du PaymentIntent: {str(e)}", exc_info=True)
        raise


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=5),
    retry=retry_if_exception_type((stripe.error.APIConnectionError, stripe.error.APIError)),
    reraise=True
)
def confirm_stripe_payment(payment_intent_id):
    """
    Confirme un paiement Stripe
    """
    if not settings.STRIPE_SECRET_KEY:
        logger.error("STRIPE_SECRET_KEY n'est pas configurée")
        return False
    
    stripe.api_key = settings.STRIPE_SECRET_KEY
    
    try:
        intent = stripe.PaymentIntent.retrieve(payment_intent_id, timeout=30)
        return intent.status == 'succeeded'
    except stripe.error.StripeError as e:
        logger.error(f"Erreur Stripe lors de la confirmation du paiement: {str(e)}", exc_info=True)
        return False
    except Exception as e:
        logger.error(f"Erreur inattendue lors de la confirmation du paiement: {str(e)}", exc_info=True)
        return False


def create_orange_money_payment(amount, phone_number, merchant_id=None, api_key=None):
    """
    Crée un paiement Orange Money
    Note: Cette fonction nécessite l'intégration avec l'API Orange Money
    L'implémentation exacte dépend de l'API spécifique utilisée
    """
    merchant_id = merchant_id or settings.ORANGE_MONEY_MERCHANT_ID
    api_key = api_key or settings.ORANGE_MONEY_API_KEY
    
    if not merchant_id or not api_key:
        raise ValueError("Orange Money credentials non configurées")
    
    # Exemple d'implémentation (à adapter selon l'API réelle)
    try:
        # URL de l'API Orange Money (à remplacer par l'URL réelle)
        url = "https://api.orange.com/orange-money-webpay/v1/webpayment"
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "merchant_id": merchant_id,
            "amount": str(amount),
            "phone_number": phone_number,
            "currency": "XOF"
        }
        
        # Note: Cette partie nécessite l'API réelle d'Orange Money
        # response = requests.post(url, json=data, headers=headers)
        # return response.json()
        
        # Pour l'instant, retourner un mock
        return {
            'transaction_id': f'OM_{phone_number}_{amount}',
            'status': 'pending'
        }
    except Exception as e:
        logger.error(f"Erreur création paiement Orange Money: {str(e)}")
        raise


def create_mtn_money_payment(amount, phone_number):
    """
    Crée un paiement MTN Money
    Note: Cette fonction nécessite l'intégration avec l'API MTN Money
    """
    try:
        # URL de l'API MTN Money (à remplacer par l'URL réelle)
        # L'implémentation dépend de l'API spécifique utilisée
        
        # Pour l'instant, retourner un mock
        return {
            'transaction_id': f'MTN_{phone_number}_{amount}',
            'status': 'pending'
        }
    except Exception as e:
        logger.error(f"Erreur création paiement MTN Money: {str(e)}")
        raise




