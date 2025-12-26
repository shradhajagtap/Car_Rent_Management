from django import forms
from .models import Car, Booking, Payment

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = '__all__'


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'


