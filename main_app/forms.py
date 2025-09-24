from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
class CustomUserForm(UserCreationForm):
    phone_number = forms.CharField(max_length=15, required=True)
    is_ngo = forms.BooleanField(required=False)
    latitude = forms.DecimalField(max_digits=9, decimal_places=6, required=False)
    longitude = forms.DecimalField(max_digits=9, decimal_places=6, required=False)
    ngo_id = forms.ImageField(required=False)

    class Meta:
        model = CustomUser
        fields = ['username', 'phone_number', 'password1', 'password2', 'is_ngo', 'latitude', 'longitude', 'ngo_id']

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            self.add_error('password2', "Passwords do not match.")

        return cleaned_data
