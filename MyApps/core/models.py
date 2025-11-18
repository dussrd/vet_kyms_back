from django.db import models

STATUS_CHOICES = [
    ("active", "Active"),
    ("inactive", "Inactive"),
]


class Owner(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "owner"
        verbose_name_plural = "owners"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Veterinarian(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    license_id = models.CharField(max_length=50, unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "veterinarian"
        verbose_name_plural = "veterinarians"

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"


class Pet(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name='pets')
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=50)
    breed = models.CharField(max_length=100, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "pet"
        verbose_name_plural = "pets"

    def __str__(self):
        return self.name


class MedicalRecord(models.Model):
    pet = models.OneToOneField(Pet, on_delete=models.CASCADE, related_name='medical_record')
    created_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "medical record"
        verbose_name_plural = "medical records"

    def __str__(self):
        return f"Medical record for {self.pet.name}"
