from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='adoption_profile')
    tagline = models.CharField(max_length=255, blank=True, default="Adopt a pet today!")
    phone = models.CharField(
        max_length=15,
        validators=[RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Enter a valid phone number.")],
        blank=True
    )
    preferences = models.TextField(blank=True, help_text="Comma-separated list, e.g., 'Dog or Cat, Age: Puppy/Kitten'")  # New field for pet preferences

    def __str__(self):
        return f"{self.user.username}'s Profile"

class Pet(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='pets/', blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'pet')

    def __str__(self):
        return f"{self.user.username} favorites {self.pet.name}"

class AdoptionApplication(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} application for {self.pet.name} - {self.status}"