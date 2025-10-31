from django.forms import ModelForm
from django import forms

from .models import Room,SpecialRate


class AddRoomForm(ModelForm):
    class Meta():
        model=Room
        fields=['room_number','category']

class AddSpecialRateForm(ModelForm):
    class Meta():
        model=SpecialRate
        fields='__all__'

        widgets={
            'start_date':forms.DateInput(attrs={'class':'form-control','placeholder':'enter start date'}),
            'end_date':forms.DateInput(attrs={'class':'form-control','placeholder':'enter end date'})
        }

