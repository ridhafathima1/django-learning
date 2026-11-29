from django import forms
from .models import Patient
class Patientform(forms.ModelForm):
    class Meta:
        model=Patient
        fields=['name','age','phone','doctor']