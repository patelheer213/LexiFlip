from django import forms
from django.contrib.auth.models import User
from .models import Vocabulary


class RegisterForm(forms.Form):

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter Username"
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter Email"
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter Password"
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm Password"
        })
    )

    def clean_username(self):
        username = self.cleaned_data["username"]

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already exists.")

        return username

    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists.")

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm = cleaned_data.get("confirm_password")

        if password != confirm:
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data


class VocabularyForm(forms.ModelForm):

    class Meta:

        model = Vocabulary

        fields = [
            "word",
            "meaning",
            "example"
        ]

        widgets = {

            "word": forms.TextInput(attrs={
                "placeholder": "Enter Word"
            }),

            "meaning": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Enter Meaning"
            }),

            "example": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Example Sentence"
            })

        }