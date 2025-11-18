from django.db import models
from MyApps.core.models import Owner

STATUS_CHOICES = [
    ("active", "Active"),
    ("inactive", "Inactive"),
]


class Payment(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "payment"
        verbose_name_plural = "payments"

    def __str__(self):
        return f"Payment from {self.owner} - {self.amount}"
