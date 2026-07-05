from django import forms
from .models import CustomUser


class RegistrationForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput()
    )

    email = forms.EmailField(
        label="User Email"
    )

    class Meta:
        model = CustomUser
        fields = [
            'username',
            'first_name',
            'email',
            'password',
            'phone_number',
            'address'
        ]
        
        
class LoginForm(forms.Form):

    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput()
    )