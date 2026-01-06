from rest_framework import serializers
from .models import Donation


class DonationSerializer(serializers.ModelSerializer):
    donor_name_display = serializers.SerializerMethodField()
    
    class Meta:
        model = Donation
        fields = (
            'id', 'donor', 'donor_name_display', 'amount', 'payment_method',
            'status', 'transaction_id', 'donor_name', 'donor_email',
            'donor_message', 'created_at'
        )
        read_only_fields = ('donor', 'status', 'transaction_id', 'created_at')
    
    def get_donor_name_display(self, obj):
        if obj.donor:
            return obj.donor.username
        return obj.donor_name or 'Anonyme'


class DonationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donation
        fields = (
            'amount', 'payment_method', 'donor_name', 'donor_email', 'donor_message'
        )
    
    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le montant doit être supérieur à 0.")
        return value




