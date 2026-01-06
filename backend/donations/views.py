from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.conf import settings
from .models import Donation
from .serializers import DonationSerializer, DonationCreateSerializer
from .services import (
    create_stripe_payment_intent,
    confirm_stripe_payment,
    create_orange_money_payment,
    create_mtn_money_payment
)
import logging

logger = logging.getLogger(__name__)


class DonationViewSet(viewsets.ModelViewSet):
    """ViewSet pour les dons"""
    queryset = Donation.objects.all()
    permission_classes = [AllowAny]  # Permettre les dons anonymes
    
    def get_serializer_class(self):
        if self.action == 'create':
            return DonationCreateSerializer
        return DonationSerializer
    
    def get_queryset(self):
        # Les utilisateurs authentifiés voient leurs propres dons
        if self.request.user.is_authenticated:
            return Donation.objects.filter(donor=self.request.user)
        # Les utilisateurs non authentifiés ne voient rien (ou seulement les dons publics)
        return Donation.objects.none()
    
    def perform_create(self, serializer):
        """Créer un don et initialiser le paiement"""
        donation = serializer.save()
        
        # Si l'utilisateur est authentifié, l'associer au don
        if self.request.user.is_authenticated:
            donation.donor = self.request.user
            donation.save()
        
        # Initialiser le paiement selon la méthode choisie
        payment_method = donation.payment_method
        
        try:
            if payment_method == 'card':
                # Créer un PaymentIntent Stripe
                payment_data = create_stripe_payment_intent(donation.amount)
                donation.payment_intent_id = payment_data['payment_intent_id']
                donation.save()
                return Response({
                    'donation': DonationSerializer(donation).data,
                    'client_secret': payment_data['client_secret']
                }, status=status.HTTP_201_CREATED)
            
            elif payment_method == 'orange_money':
                # Créer un paiement Orange Money
                phone_number = self.request.data.get('phone_number')
                if not phone_number:
                    return Response(
                        {'error': 'Le numéro de téléphone est requis pour Orange Money'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                payment_data = create_orange_money_payment(donation.amount, phone_number)
                donation.transaction_id = payment_data.get('transaction_id')
                donation.status = 'pending'
                donation.save()
                return Response(DonationSerializer(donation).data, status=status.HTTP_201_CREATED)
            
            elif payment_method == 'mtn_money':
                # Créer un paiement MTN Money
                phone_number = self.request.data.get('phone_number')
                if not phone_number:
                    return Response(
                        {'error': 'Le numéro de téléphone est requis pour MTN Money'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                payment_data = create_mtn_money_payment(donation.amount, phone_number)
                donation.transaction_id = payment_data.get('transaction_id')
                donation.status = 'pending'
                donation.save()
                return Response(DonationSerializer(donation).data, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            logger.error(f"Erreur lors de la création du paiement: {str(e)}")
            donation.status = 'failed'
            donation.save()
            return Response(
                {'error': f'Erreur lors de la création du paiement: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'], permission_classes=[AllowAny])
    def confirm_payment(self, request, pk=None):
        """Confirmer un paiement"""
        donation = self.get_object()
        payment_method = donation.payment_method
        
        try:
            if payment_method == 'card':
                payment_intent_id = request.data.get('payment_intent_id')
                if payment_intent_id and confirm_stripe_payment(payment_intent_id):
                    donation.status = 'completed'
                    donation.save()
                    return Response({'message': 'Paiement confirmé avec succès'})
                else:
                    donation.status = 'failed'
                    donation.save()
                    return Response(
                        {'error': 'Échec de la confirmation du paiement'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
            
            # Pour Orange Money et MTN Money, la confirmation se fait généralement via webhook
            # ou vérification manuelle
            
            return Response({'message': 'Confirmation en cours de traitement'})
        
        except Exception as e:
            logger.error(f"Erreur lors de la confirmation du paiement: {str(e)}")
            return Response(
                {'error': f'Erreur lors de la confirmation: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'], permission_classes=[AllowAny])
    def stats(self, request):
        """Statistiques publiques sur les dons"""
        total_donations = Donation.objects.filter(status='completed').count()
        total_amount = sum(
            donation.amount for donation in Donation.objects.filter(status='completed')
        )
        
        return Response({
            'total_donations': total_donations,
            'total_amount': float(total_amount)
        })




