from django.contrib import admin
from MyApps.treatments.models import (
    Vaccine,
    VaccineApplication,
    Medication,
    Prescription,
    PrescriptionMedication
)


# ===============================
# PrescriptionMedication Inline
# ===============================
class PrescriptionMedicationInline(admin.TabularInline):
    model = PrescriptionMedication
    extra = 1
    fields = ("medication", "status")
    autocomplete_fields = ["medication"]

    def get_extra(self, request, obj=None, **kwargs):
        return 2 if obj is None else 1


# ===============================
# Prescription
# ===============================
@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "pet", "appointment", "date", "status")
    list_filter = ("date", "status")
    search_fields = ("pet__name", "appointment__pet__name")
    list_editable = ("status",)
    ordering = ("-date",)
    autocomplete_fields = ["pet", "appointment"]

    fieldsets = (
        ("Prescription Info", {
            "fields": ("pet", "appointment", "notes", "status")
        }),
        ("Date", {
            "fields": ("date",),
        }),
    )

    readonly_fields = ("date",)
    inlines = [PrescriptionMedicationInline]


# Optional admin for PrescriptionMedication
@admin.register(PrescriptionMedication)
class PrescriptionMedicationAdmin(admin.ModelAdmin):
    list_display = ("id", "prescription", "medication", "status")
    search_fields = ("prescription__id", "medication__name")
    list_filter = ("status",)
    list_editable = ("status",)

    autocomplete_fields = ["prescription", "medication"]


# ===============================
# Vaccine
# ===============================
@admin.register(Vaccine)
class VaccineAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "status")
    list_filter = ("status",)
    search_fields = ("name",)
    list_editable = ("status",)


# ===============================
# VaccineApplication
# ===============================
@admin.register(VaccineApplication)
class VaccineApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "vaccine", "appointment", "date_applied", "status")
    list_filter = ("status", "date_applied")
    search_fields = ("vaccine__name", "appointment__pet__name")
    autocomplete_fields = ["vaccine", "appointment"]
    list_editable = ("status",)

    readonly_fields = ("date_applied",)


# ===============================
# Medication
# ===============================
@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "status")
    search_fields = ("name",)
    list_filter = ("status",)
    list_editable = ("status",)
