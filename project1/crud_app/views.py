from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .forms import CarForm, BookingForm, PaymentForm
from .models import Car, Booking

def add_car(request):
    template_name = 'crud_app/add_car.html'
    form = CarForm()
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Car added successfully')
            return redirect('car_list')
    return render(request, template_name, {'form': form})


def car_list(request):
    template_name = 'crud_app/car_list.html'
    cars = Car.objects.all()
    return render(request, template_name, {'cars': cars})

def update_car(request, pk):
    car = get_object_or_404(Car, pk=pk)
    form = CarForm(instance=car)
    if request.method == "POST":
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, "Car updated successfully")
            return redirect('car_list')

    return render(request, 'crud_app/update_car.html', {'form': form})

def delete_car(request, pk):
    car = get_object_or_404(Car, pk=pk)
    car.delete()
    messages.success(request, "Car deleted successfully")
    return redirect('car_list')


def book_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    if not car.is_available:
        messages.error(request, "Car is not available")
        return redirect('car_list')

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.car = car

            # calculate total price
            days = (booking.end_date - booking.start_date).days
            if days <= 0:
                messages.error(request, "End date must be after start date")
                return redirect('book_car', car_id=car.id)

            booking.total_price = days * car.price_per_day
            booking.save()

            car.is_available = False
            car.save()

            messages.success(request, "Car booked successfully")
            return redirect('my_bookings')
    else:
        form = BookingForm()

    return render(request, 'crud_app/booking/book_car.html', {'form': form, 'car': car})

def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'crud_app/booking/my_bookings.html', {'bookings': bookings})


def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)

    booking.status = 'Cancelled'
    booking.save()

    booking.car.is_available = True
    booking.car.save()

    messages.success(request, "Booking cancelled successfully")
    return redirect('my_bookings')

def make_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.booking = booking
            payment.amount = booking.total_price
            payment.save()

            messages.success(request, "Payment successful")
            return redirect('my_bookings')
    else:
        form = PaymentForm()

    return render(request, 'crud_app/payment/payment.html', {'form': form, 'booking': booking})
