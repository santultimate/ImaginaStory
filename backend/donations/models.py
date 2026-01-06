from django.db import models
from django.conf import settings


class Donation(models.Model):
    """Modèle pour les dons"""
    PAYMENT_METHOD_CHOICES = [
        ('card', 'Carte Visa/Mastercard'),
        ('orange_money', 'Orange Money'),
        ('mtn_money', 'MTN Money'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('completed', 'Complété'),
        ('failed', 'Échoué'),
        ('cancelled', 'Annulé'),
    ]
    
    donor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='donations'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Informations de paiement
    transaction_id = models.CharField(max_length=200, blank=True, null=True)
    payment_intent_id = models.CharField(max_length=200, blank=True, null=True)  # Pour Stripe
    
    # Informations du donateur (si anonyme)
    donor_name = models.CharField(max_length=200, blank=True)
    donor_email = models.EmailField(blank=True)
    donor_message = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Don'
        verbose_name_plural = 'Dons'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Don de {self.amount} {self.payment_method} - {self.status}"




