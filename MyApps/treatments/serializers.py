from rest_framework import serializers

from MyApps.core.models import Pet
from MyApps.clinical.models import Appointment
from MyApps.core.serializers import PetSerializer
from MyApps.clinical.serializers import AppointmentSerializer
from .models import (
    Vaccine,
    VaccineApplication,
    Medication,
    Prescription,
    PrescriptionMedication,
) # si no existe, créalo sencillo

class VaccineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vaccine
        fields = '__all__'


class VaccineApplicationSerializer(serializers.ModelSerializer):

    # GET → devolver objetos completos
    appointment = AppointmentSerializer(read_only=True)
    vaccine = VaccineSerializer(read_only=True)

    # POST/PUT/PATCH → aceptar solo IDs
    appointment_id = serializers.PrimaryKeyRelatedField(
        queryset=Appointment.objects.all(),
        source="appointment",
        write_only=True
    )

    vaccine_id = serializers.PrimaryKeyRelatedField(
        queryset=Vaccine.objects.all(),
        source="vaccine",
        write_only=True
    )

    class Meta:
        model = VaccineApplication
        fields = [
            "id",
            "appointment",
            "appointment_id",
            "vaccine",
            "vaccine_id",
            "date_applied",
            "status"
        ]
        read_only_fields = ["date_applied"]


class MedicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medication
        fields = ["id", "name", "description", "status"]


class PrescriptionSerializer(serializers.ModelSerializer):
    # ========= LECTURA =========
    pet = PetSerializer(read_only=True)
    appointment = AppointmentSerializer(read_only=True)
    medications = MedicationSerializer(many=True, read_only=True)

    # ========= ESCRITURA =========
    pet_id = serializers.PrimaryKeyRelatedField(
        queryset=Pet.objects.all(),
        source="pet",
        write_only=True,
    )

    appointment_id = serializers.PrimaryKeyRelatedField(
        queryset=Appointment.objects.all(),
        source="appointment",
        write_only=True,
    )

    # 👈 IMPORTANTE: ahora es opcional (required=False)
    medication_ids = serializers.PrimaryKeyRelatedField(
        queryset=Medication.objects.all(),
        many=True,
        write_only=True,
        required=False,
    )

    class Meta:
        model = Prescription
        fields = [
            "id",
            # lectura
            "pet",
            "appointment",
            "medications",
            # escritura
            "pet_id",
            "appointment_id",
            "medication_ids",
            # otros campos
            "date",
            "notes",
            "status",
        ]
        read_only_fields = ["date"]

    def create(self, validated_data):
        # Si no mandan medication_ids → lista vacía
        medication_ids = validated_data.pop("medication_ids", [])

        prescription = super().create(validated_data)

        # Creamos los registros de la tabla intermedia
        for med in medication_ids:
            PrescriptionMedication.objects.create(
                prescription=prescription,
                medication=med
            )

        return prescription

    def update(self, instance, validated_data):
        # Puede venir o no en el UPDATE/PATCH
        medication_ids = validated_data.pop("medication_ids", None)

        prescription = super().update(instance, validated_data)

        # Solo tocamos la relación M2M si el front envió medication_ids
        if medication_ids is not None:
            # Borramos los actuales
            PrescriptionMedication.objects.filter(
                prescription=prescription
            ).delete()

            # Volvemos a crear con los IDs nuevos
            for med in medication_ids:
                PrescriptionMedication.objects.create(
                    prescription=prescription,
                    medication=med
                )

        return prescription


class PrescriptionMedicationSerializer(serializers.ModelSerializer):

    # ======== LECTURA (GET) ==========
    prescription = PrescriptionSerializer(read_only=True)
    medication = MedicationSerializer(read_only=True)

    # ======== ESCRITURA (POST/PUT/PATCH) ==========
    prescription_id = serializers.PrimaryKeyRelatedField(
        queryset=Prescription.objects.all(),
        source="prescription",
        write_only=True
    )

    medication_id = serializers.PrimaryKeyRelatedField(
        queryset=Medication.objects.all(),
        source="medication",
        write_only=True
    )

    class Meta:
        model = PrescriptionMedication
        fields = [
            "id",
            "prescription",
            "prescription_id",
            "medication",
            "medication_id",
            "status"
        ]