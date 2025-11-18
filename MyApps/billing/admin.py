from django.contrib import admin
from MyApps.billing.models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "owner", "amount", "date", "status")
    list_filter = ("status", "date")
    search_fields = ("owner__first_name", "owner__last_name")
    list_editable = ("status",)

    autocomplete_fields = ["owner"]
    ordering = ("-date",)

    fieldsets = (
        ("Payment Information", {
            "fields": ("owner", "amount", "description", "status")
        }),
        ("Date", {
            "fields": ("date",),
        }),
    )

    readonly_fields = ("date",)
