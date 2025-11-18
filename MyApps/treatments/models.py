from django.db import models
from MyApps.core.models import Pet
from MyApps.clinical.models import Appointment

STATUS_CHOICES = [
    ("active", "Active"),
    ("inactive", "Inactive"),
]


class Vaccine(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "vaccine"
        verbose_name_plural = "vaccines"

    def __str__(self):
        return self.name


class VaccineApplication(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='vaccine_applications')
    vaccine = models.ForeignKey(Vaccine, on_delete=models.CASCADE, related_name='applications')
    date_applied = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "vaccine application"
        verbose_name_plural = "vaccine applications"

    def __str__(self):
        return f"{self.vaccine.name} applied"


class Medication(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "medication"
        verbose_name_plural = "medications"

    def __str__(self):
        return self.name


class Prescription(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='prescriptions')
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='prescriptions')
    date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    medications = models.ManyToManyField(
        Medication,
        through='PrescriptionMedication',
        related_name='prescriptions'
    )

    class Meta:
        verbose_name = "prescription"
        verbose_name_plural = "prescriptions"

    def __str__(self):
        return f"Prescription for {self.pet.name}"


class PrescriptionMedication(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE)
    medication = models.ForeignKey(Medication, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "prescription medication"
        verbose_name_plural = "prescription medications"

    def __str__(self):
        return f"{self.prescription.id} - {self.medication.name}"
