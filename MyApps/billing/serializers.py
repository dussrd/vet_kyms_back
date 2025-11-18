from rest_framework import serializers

from MyApps.core.models import Owner
from MyApps.core.serializers import OwnerSerializer
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    # Lectura: propietario anidado
    owner = OwnerSerializer(read_only=True)

    # Escritura: ID del propietario
    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=Owner.objects.all(),
        source='owner',
        write_only=True
    )

    class Meta:
        model = Payment
        fields = [
            'id',
            'owner',      # objeto anidado para GET
            'owner_id',   # id para POST/PUT/PATCH
            'amount',
            'date',
            'description',
            'status',
        ]
        read_only_fields = ['date']