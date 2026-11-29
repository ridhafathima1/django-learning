from django import forms
from .models import Patient
class Patientfield(forms.ModelForm):
    class Meta:
        model=Patient
        fields=['name','age','phone','doctor']