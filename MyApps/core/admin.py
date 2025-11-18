from django.contrib import admin
from MyApps.core.models import Owner, Veterinarian, Pet, MedicalRecord


# ===============================
# Owner
# ===============================
@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "phone", "email", "status")
    list_filter = ("status",)
    search_fields = ("first_name", "last_name", "email", "phone")
    list_editable = ("status",)
    ordering = ("first_name",)

    fieldsets = (
        ("Owner Information", {
            "fields": ("first_name", "last_name", "phone", "email", "address", "status")
        }),
    )


# ===============================
# Veterinarian
# ===============================
@admin.register(Veterinarian)
class VeterinarianAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "license_id", "status")
    list_filter = ("status",)
    search_fields = ("first_name", "last_name", "license_id")
    list_editable = ("status",)
    ordering = ("first_name",)

    fieldsets = (
        ("Veterinarian Information", {
            "fields": ("first_name", "last_name", "license_id", "phone", "email", "status")
        }),
    )


# ===============================
# MedicalRecord Inline (for Pet admin)
# ===============================
class MedicalRecordInline(admin.StackedInline):
    model = MedicalRecord
    extra = 0
    fields = ("notes", "status")
    readonly_fields = ("created_at",)


# ===============================
# Pet
# ===============================
@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "species", "owner", "status")
    list_filter = ("species", "status")
    search_fields = ("name", "species", "owner__first_name", "owner__last_name")
    list_editable = ("status",)
    ordering = ("name",)

    autocomplete_fields = ["owner"]
    inlines = [MedicalRecordInline]

    fieldsets = (
        ("Pet Information", {
            "fields": ("name", "species", "breed", "sex", "birth_date", "status")
        }),
        ("Owner Info", {
            "fields": ("owner",),
        }),
    )


# Registrar MedicalRecord por si se quiere administrar solo
@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "pet", "created_at", "status")
    list_filter = ("status",)
    search_fields = ("pet__name",)
    list_editable = ("status",)

    readonly_fields = ("created_at",)
