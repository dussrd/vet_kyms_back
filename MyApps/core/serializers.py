from rest_framework import serializers
from .models import Owner, Veterinarian, Pet, MedicalRecord


class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = [
            "id",
            "first_name",
            "last_name",
            "phone",
            "email",
            "address",
            "status",
        ]


class VeterinarianSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veterinarian
        fields = '__all__'


class PetSerializer(serializers.ModelSerializer):
    # Lectura: objeto completo del propietario
    owner = OwnerSerializer(read_only=True)

    # Escritura: ID del propietario
    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=Owner.objects.all(),
        source="owner",
        write_only=True
    )

    class Meta:
        model = Pet
        fields = [
            "id",
            "name",
            "species",
            "breed",
            "sex",
            "birth_date",
            "status",
            "owner",      # objeto anidado para GET
            "owner_id",   # id para POST/PUT/PATCH
        ]


class MedicalRecordSerializer(serializers.ModelSerializer):
    # Para lectura: objeto completo
    pet = PetSerializer(read_only=True)
    # Para escritura: ID de la mascota
    pet_id = serializers.PrimaryKeyRelatedField(
        queryset=Pet.objects.all(),
        source="pet",
        write_only=True
    )

    class Meta:
        model = MedicalRecord
        fields = [
            "id",
            "pet",      # objeto anidado para GET
            "pet_id",   # ID para POST/PUT/PATCH
            "created_at",
            "notes",
            "status",
        ]
        read_only_fields = ["created_at"]
