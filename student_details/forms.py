from django import forms
from .models import StudentDetails

class StudentDetailsModelForm(forms.ModelForm):
    class Meta:
        model = StudentDetails
        fields = [ 'name', 'subject', 'marks']

        label = {
            
            'name' : 'Name :',
            'subject' : 'Subject :',
            'marks' : 'Marks :'
        }

