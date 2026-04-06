from django.contrib import admin
from .models import VehicleDocument

# Register your models here.
@admin.register(VehicleDocument)
class VehicleDocumentAdmin(admin.ModelAdmin):
    list_display = ['user', 'document_type', 'vehicle_number', 'status', 'uploaded_at']
    list_filter = ['status', 'document_type', 'uploaded_at']
    search_fields = ['user__username', 'vehicle_number']
    readonly_fields = ['uploaded_at']

    fieldsets = (
        ('Document Information', {
            'fields': ('user', 'document_type', 'document_file', 'vehicle_number')
        }),
        ('Verification', {
            'fields': ('status', 'verification_notes')
        }),
        ('Meta', {
            'fields': ('uploaded_at',)
        })
    )
