from rest_framework import serializers

from MyApps.core.serializers import PetSerializer, VeterinarianSerializer
from MyApps.core.models import Pet, Veterinarian
from .models import Appointment, Procedure, Laboratory


class AppointmentSerializer(serializers.ModelSerializer):

    # ============================
    #  Lectura: objetos anidados
    # ============================
    pet = PetSerializer(read_only=True)
    veterinarian = VeterinarianSerializer(read_only=True)

    # ============================
    #  Escritura: IDs
    # ============================
    pet_id = serializers.PrimaryKeyRelatedField(
        queryset=Pet.objects.all(),
        source='pet',
        write_only=True
    )

    veterinarian_id = serializers.PrimaryKeyRelatedField(
        queryset=Veterinarian.objects.all(),
        source='veterinarian',
        write_only=True
    )

    class Meta:
        model = Appointment
        fields = [
            'id',
            'pet',              # GET
            'pet_id',           # POST/PUT/PATCH
            'veterinarian',     # GET
            'veterinarian_id',  # POST/PUT/PATCH
            'date',
            'reason',
            'notes',
            'status',
        ]


class ProcedureSerializer(serializers.ModelSerializer):

    # GET → mostrar appointment con: pet + veterinarian + owner
    appointment = AppointmentSerializer(read_only=True)

    # POST/PUT/PATCH → aceptar appointment_id como entero
    appointment_id = serializers.PrimaryKeyRelatedField(
        queryset=Appointment.objects.all(),
        source='appointment',
        write_only=True
    )

    class Meta:
        model = Procedure
        fields = [
            'id',
            'appointment',      # GET
            'appointment_id',   # POST/PUT/PATCH
            'name',
            'description',
            'status',
        ]


class LaboratorySerializer(serializers.ModelSerializer):

    # GET: devolver el appointment ANIDADO COMPLETO
    appointment = AppointmentSerializer(read_only=True)

    # POST/PUT/PATCH: recibir appointment_id como FK
    appointment_id = serializers.PrimaryKeyRelatedField(
        queryset=Appointment.objects.all(),
        source='appointment',
        write_only=True
    )

    class Meta:
        model = Laboratory
        fields = [
            'id',
            'appointment',       # GET
            'appointment_id',    # POST/PUT/PATCH
            'test_name',
            'result',
            'date',
            'status',
        ]
        read_only_fields = ['date']