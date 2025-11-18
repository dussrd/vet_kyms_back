from django.contrib import admin
from MyApps.clinical.models import Appointment, Procedure, Laboratory


# ===============================
# Procedure Inline
# ===============================
class ProcedureInline(admin.TabularInline):
    model = Procedure
    extra = 1
    fields = ("name", "description", "status")

    def get_extra(self, request, obj=None, **kwargs):
        return 3 if obj is None else 1


# ===============================
# Laboratory Inline
# ===============================
class LaboratoryInline(admin.TabularInline):
    model = Laboratory
    extra = 1
    fields = ("test_name", "result", "status")

    def get_extra(self, request, obj=None, **kwargs):
        return 2 if obj is None else 1


# ===============================
# Appointment
# ===============================
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "pet", "veterinarian", "date", "status")
    list_filter = ("date", "status")
    search_fields = ("pet__name", "veterinarian__first_name", "veterinarian__last_name")
    list_editable = ("status",)
    ordering = ("-date",)
    date_hierarchy = "date"

    autocomplete_fields = ["pet", "veterinarian"]
    inlines = [ProcedureInline, LaboratoryInline]

    fieldsets = (
        ("Appointment Info", {
            "fields": ("pet", "veterinarian", "reason", "notes", "status")
        }),
        ("Date", {
            "fields": ("date",),
        }),
    )


# ===============================
# Procedure (optional admin)
# ===============================
@admin.register(Procedure)
class ProcedureAdmin(admin.ModelAdmin):
    list_display = ("id", "appointment", "name", "status")
    list_filter = ("status",)
    search_fields = ("appointment__pet__name", "name")
    list_editable = ("status",)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("appointment")


# ===============================
# Laboratory (optional admin)
# ===============================
@admin.register(Laboratory)
class LaboratoryAdmin(admin.ModelAdmin):
    list_display = ("id", "appointment", "test_name", "date", "status")
    search_fields = ("test_name", "appointment__pet__name")
    list_filter = ("status", "date")
    list_editable = ("status",)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("appointment")
