from django.db import models
from MyApps.core.models import Pet, Veterinarian

STATUS_CHOICES = [
    ("active", "Active"),
    ("inactive", "Inactive"),
]


class Appointment(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='appointments')
    veterinarian = models.ForeignKey(Veterinarian, on_delete=models.SET_NULL, null=True, related_name='appointments')
    date = models.DateTimeField()
    reason = models.CharField(max_length=255, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "appointment"
        verbose_name_plural = "appointments"

    def __str__(self):
        return f"{self.pet.name} on {self.date}"


class Procedure(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='procedures')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "procedure"
        verbose_name_plural = "procedures"

    def __str__(self):
        return self.name


class Laboratory(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='laboratory_tests')
    test_name = models.CharField(max_length=100)
    result = models.TextField(blank=True, null=True)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "laboratory"
        verbose_name_plural = "laboratories"

    def __str__(self):
        return self.test_name
