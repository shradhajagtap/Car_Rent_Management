from django.db import models
from django.contrib.auth.models import User


class Car(models.Model):
    FUEL_CHOICES = [('Petrol', 'Petrol'), ('Diesel', 'Diesel'), ('Electric', 'Electric'),]

    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=80)
    model = models.CharField(max_length=100)
    price_per_day = models.IntegerField()
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return f"{self.brand} {self.name}"


class Booking(models.Model):
    STATUS_CHOICES = [('Booked', 'Booked'), ('Cancelled', 'Cancelled'), ('Completed', 'Completed'),]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    total_price = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Booked')

    def __str__(self):
        return f"{self.user.username} - {self.car.name}"


class Payment(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    amount = models.IntegerField()
    payment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Booking {self.booking.id}"

