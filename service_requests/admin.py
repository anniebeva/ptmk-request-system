from django.contrib import admin

from .models import ServiceRequest


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "number",
        "status",
        "author",
        "executor",
        "deadline",
        "created_at",
    )

    list_filter = (
        "status",
        "deadline",
    )

    search_fields = (
        "number",
        "description",
    )
