from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    is_ngo = models.BooleanField(default=False)
    phone_number = models.CharField(max_length=15, unique=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    ngo_id = models.ImageField(upload_to='ngo_ids/', null=True, blank=True)

    def __str__(self):
        return self.username

# User submissions
from django.db import models
from django.contrib.auth import get_user_model

CustomUser = get_user_model()

class UserSubmission(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="submissions/")
    description = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    visit_date = models.DateField(null=True, blank=True) 
    assigned_ngo = models.ForeignKey(
        CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="assigned_visits"
    )
    resolved_image = models.ImageField(upload_to="resolved/", null=True, blank=True)  # Proof after resolution
    is_resolved = models.BooleanField(default=False) 

    def __str__(self):
        status = "Resolved" if self.is_resolved else "Pending"
        return f"{self.description} - {status}"

class NGOResponse(models.Model):
    submission = models.ForeignKey(UserSubmission, on_delete=models.CASCADE)
    ngo = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    visit_date = models.DateField()
    confirmation_image = models.ImageField(upload_to="confirmations/", null=True, blank=True)
    confirmed = models.BooleanField(default=False)
