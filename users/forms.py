from django.contrib.auth.forms import (AuthenticationForm,
                                       UserCreationForm, forms)

from .models import User


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "phone_number",
            "avatar",
            "country",
        ]

        def clean_phone_number(self):
            phone_number = self.cleaned_data.get("phone_number")
            if phone_number and not phone_number.isdigit():
                raise forms.ValidationError(
                    "Номер телефона должен содержать только цифры."
                )
            return phone_number


class UserAuthenticationForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "phone_number",
            "avatar",
            "country",
        ]
