from django import forms
from .models import TeacherPortal
from django.core.exceptions import ValidationError

class TeacherPortalSignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    c_password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = TeacherPortal
        fields = ['username', 'password', 'c_password', 'first_name', 'last_name', 'email']

        labels = {
            'username' : 'Username',
            'password' : 'Password',
            'c_password' : 'Confirm Password',
            'first_name' : 'First Name',
            'last_name' : 'Last Name',
            'email' : 'Email'
        }

    '''
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if TeacherPortal.objects.filter(username__iexact = username).exists():
            raise validators.validationError('A user with that username already exists.')
        return username
    '''

    def clean(self):
        all_data = super().clean()
        pass1 = all_data.get('password')
        pass2 = all_data.get('c_password')

        if pass1 != pass2:
            raise ValidationError('password and confirm password should be same')
        return all_data
    
    def save(self, commit = True):
        user = super().save(commit = False)
        raw_password = self.cleaned_data['password']
        user.set_password(raw_password)

        if commit:
            user.save()
        return user



