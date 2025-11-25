from django import forms
from .models import UserProfile, Favorite, Pet

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['tagline', 'phone', 'preferences']  # Added preferences
        widgets = {
            'tagline': forms.TextInput(attrs={'placeholder': 'Enter your tagline'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter your phone number'}),
            'preferences': forms.Textarea(attrs={'placeholder': 'Enter pet preferences, e.g., Dog or Cat, Age: Puppy/Kitten', 'rows': 3}),  # Added textarea for preferences
        }

class AddFavoriteForm(forms.ModelForm):
    class Meta:
        model = Favorite
        fields = ['pet']
        widgets = {
            'pet': forms.Select(attrs={'class': 'form-control'}),
        }