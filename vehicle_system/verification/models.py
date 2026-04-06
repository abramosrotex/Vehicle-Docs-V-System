from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
import os

# Create your models here.
def user_directory_path(instance, filename):
    """uploading of documents to a specific user's directory"""
    return f'user_{instance.user.id}/documents/{filename}'

class VehicleDocument(models.Model):
    DOCUMENT_TYPES = [
        ('drivers_license', 'Driver\'s License'),
        ('vehicle_license', 'Vehicle License'),
        ('insurance', 'Insurance Certificate'),
        ('vehicle_registration', 'Vehicle Registration'),
        ('roadworthiness', 'Roadworthiness Certificate'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending Verification'),
        ('verified', 'Document Verified'),
        ('rejected', 'Document Rejected'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='documents')
    document_type = models.CharField(max_length=50, choices=DOCUMENT_TYPES)
    document_file = models.FileField(
        upload_to=user_directory_path, 
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpeg', 'png', 'jpg', 'docx'])])
    vehicle_number = models.CharField(max_length=20, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    verification_notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.document_type} - {self.status}"
    
    def filename(self):
        return os.path.basename(self.document_file.name)
    

